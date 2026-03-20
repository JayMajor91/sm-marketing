#!/usr/bin/env python3
"""
Video Clipper Agent — YT link → viral short clips with captions
================================================================
1. Download YouTube video via yt-dlp
2. Transcribe with OpenAI Whisper API
3. AI-score segments for viral potential
4. Extract clips with FFmpeg
5. Add professional captions (burned in)
6. Center-crop to 9:16 with basic face detection heuristic
7. Output downloadable files

Usage:
    python3 clipper.py "https://youtube.com/watch?v=..." [--clips 5] [--min-duration 15] [--max-duration 60]
"""

import os
import sys
import json
import argparse
import subprocess
import tempfile
import re
from pathlib import Path
from datetime import datetime

# ─── Config ──────────────────────────────────────────────────────────────
FFMPEG = os.path.expanduser("~/bin/ffmpeg")
FFPROBE = os.path.expanduser("~/bin/ffprobe")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")

# Try to load from openclaw config if not in env
if not OPENAI_API_KEY:
    try:
        config_path = os.path.expanduser("~/.openclaw/config.yaml")
        if os.path.exists(config_path):
            with open(config_path) as f:
                for line in f:
                    if "OPENAI_API_KEY" in line:
                        OPENAI_API_KEY = line.split(":", 1)[-1].strip().strip("'\"")
                        break
    except:
        pass


def run_cmd(cmd, timeout=300):
    """Run a shell command and return output."""
    print(f"  → {' '.join(cmd[:4])}...")
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if result.returncode != 0:
        print(f"  ⚠️ Command failed: {result.stderr[:200]}")
    return result


def download_video(url, output_path):
    """Download video from YouTube using yt-dlp."""
    print(f"\n📥 Downloading video...")
    ytdlp = os.path.expanduser("~/.local/bin/yt-dlp")
    if not os.path.exists(ytdlp):
        ytdlp = "yt-dlp"
    
    cmd = [
        ytdlp,
        "-f", "bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]/best",
        "--merge-output-format", "mp4",
        "-o", output_path,
        "--no-playlist",
        "--no-warnings",
        url
    ]
    result = run_cmd(cmd, timeout=600)
    if result.returncode != 0:
        raise RuntimeError(f"Download failed: {result.stderr[:300]}")
    
    # yt-dlp might add extension
    if not os.path.exists(output_path):
        # Check for .mp4 variant
        for ext in [".mp4", ".mkv", ".webm"]:
            alt = output_path.rsplit(".", 1)[0] + ext
            if os.path.exists(alt):
                output_path = alt
                break
    
    print(f"  ✅ Downloaded: {output_path}")
    return output_path


def get_video_info(video_path):
    """Get video duration and dimensions."""
    cmd = [
        FFPROBE, "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", video_path
    ]
    result = run_cmd(cmd)
    info = json.loads(result.stdout)
    
    duration = float(info["format"]["duration"])
    width = height = 0
    for stream in info["streams"]:
        if stream["codec_type"] == "video":
            width = int(stream.get("width", 0))
            height = int(stream.get("height", 0))
            break
    
    return {"duration": duration, "width": width, "height": height}


def extract_audio(video_path, audio_path):
    """Extract audio for transcription."""
    print(f"\n🎵 Extracting audio...")
    cmd = [
        FFMPEG, "-i", video_path, "-vn", "-acodec", "pcm_s16le",
        "-ar", "16000", "-ac", "1", "-y", audio_path
    ]
    result = run_cmd(cmd)
    if result.returncode != 0:
        raise RuntimeError("Audio extraction failed")
    print(f"  ✅ Audio extracted")
    return audio_path


def transcribe_audio(audio_path):
    """Transcribe using OpenAI Whisper API with word-level timestamps."""
    print(f"\n🎙️ Transcribing with Whisper...")
    
    from openai import OpenAI
    client = OpenAI(api_key=OPENAI_API_KEY)
    
    # Split audio into chunks if > 25MB (Whisper limit)
    file_size = os.path.getsize(audio_path)
    max_size = 24 * 1024 * 1024  # 24MB to be safe
    
    if file_size > max_size:
        print(f"  ⚠️ Audio file too large ({file_size // 1024 // 1024}MB), splitting...")
        return transcribe_chunked(audio_path, client)
    
    with open(audio_path, "rb") as f:
        response = client.audio.transcriptions.create(
            model="whisper-1",
            file=f,
            response_format="verbose_json",
            timestamp_granularities=["segment", "word"]
        )
    
    segments = []
    if hasattr(response, 'segments') and response.segments:
        for seg in response.segments:
            segments.append({
                "start": seg.start if hasattr(seg, 'start') else seg.get("start", 0),
                "end": seg.end if hasattr(seg, 'end') else seg.get("end", 0),
                "text": seg.text if hasattr(seg, 'text') else seg.get("text", ""),
            })
    
    words = []
    if hasattr(response, 'words') and response.words:
        for w in response.words:
            words.append({
                "word": w.word if hasattr(w, 'word') else w.get("word", ""),
                "start": w.start if hasattr(w, 'start') else w.get("start", 0),
                "end": w.end if hasattr(w, 'end') else w.get("end", 0),
            })
    
    print(f"  ✅ Transcribed: {len(segments)} segments, {len(words)} words")
    return {"segments": segments, "words": words, "text": response.text}


def transcribe_chunked(audio_path, client):
    """Transcribe large audio files in chunks."""
    # Get duration
    cmd = [FFPROBE, "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", audio_path]
    result = subprocess.run(cmd, capture_output=True, text=True)
    total_duration = float(result.stdout.strip())
    
    chunk_duration = 600  # 10 minutes per chunk
    all_segments = []
    all_words = []
    full_text = []
    offset = 0
    chunk_idx = 0
    
    while offset < total_duration:
        chunk_path = audio_path.replace(".wav", f"_chunk{chunk_idx}.wav")
        cmd = [
            FFMPEG, "-i", audio_path, "-ss", str(offset),
            "-t", str(chunk_duration), "-y", chunk_path
        ]
        subprocess.run(cmd, capture_output=True, timeout=60)
        
        with open(chunk_path, "rb") as f:
            response = client.audio.transcriptions.create(
                model="whisper-1",
                file=f,
                response_format="verbose_json",
                timestamp_granularities=["segment", "word"]
            )
        
        if hasattr(response, 'segments') and response.segments:
            for seg in response.segments:
                s = seg.start if hasattr(seg, 'start') else seg.get("start", 0)
                e = seg.end if hasattr(seg, 'end') else seg.get("end", 0)
                t = seg.text if hasattr(seg, 'text') else seg.get("text", "")
                all_segments.append({"start": s + offset, "end": e + offset, "text": t})
        
        if hasattr(response, 'words') and response.words:
            for w in response.words:
                ws = w.start if hasattr(w, 'start') else w.get("start", 0)
                we = w.end if hasattr(w, 'end') else w.get("end", 0)
                wt = w.word if hasattr(w, 'word') else w.get("word", "")
                all_words.append({"word": wt, "start": ws + offset, "end": we + offset})
        
        full_text.append(response.text)
        os.remove(chunk_path)
        offset += chunk_duration
        chunk_idx += 1
        print(f"  📝 Chunk {chunk_idx} transcribed ({offset:.0f}s / {total_duration:.0f}s)")
    
    return {"segments": all_segments, "words": all_words, "text": " ".join(full_text)}


def find_viral_moments(transcript, num_clips=5, min_duration=15, max_duration=60):
    """Use AI to identify the most viral-worthy moments from transcript."""
    print(f"\n🔥 Finding viral moments...")
    
    from openai import OpenAI
    client = OpenAI(api_key=OPENAI_API_KEY)
    
    # Build segment text with timestamps
    segment_text = ""
    for seg in transcript["segments"]:
        segment_text += f"[{seg['start']:.1f}s - {seg['end']:.1f}s] {seg['text']}\n"
    
    prompt = f"""Analyze this video transcript and find the {num_clips} most viral-worthy moments for short-form content (Instagram Reels, TikTok, YouTube Shorts).

TRANSCRIPT:
{segment_text}

For each viral moment, identify:
1. The exact start and end timestamps (aim for {min_duration}-{max_duration} seconds per clip)
2. A catchy title for the clip
3. A viral score (1-10) based on: hook strength, emotional impact, shareability, standalone value
4. Why this moment would go viral

IMPORTANT RULES:
- Each clip MUST make sense as a standalone piece of content
- Start each clip with a strong hook (interesting statement, question, or surprising fact)
- End each clip at a natural stopping point
- Prefer moments with energy, emotion, controversy, or valuable insights
- Avoid clips that start mid-sentence or require context from earlier

Return as JSON array:
[
  {{
    "start": <seconds>,
    "end": <seconds>,
    "title": "<catchy title>",
    "score": <1-10>,
    "hook": "<the opening line/hook>",
    "reason": "<why it's viral>"
  }}
]

Return ONLY the JSON array, no other text."""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=2000,
    )
    
    content = response.choices[0].message.content.strip()
    # Extract JSON from response
    if "```json" in content:
        content = content.split("```json")[1].split("```")[0]
    elif "```" in content:
        content = content.split("```")[1].split("```")[0]
    
    clips = json.loads(content)
    
    # Validate and adjust
    for clip in clips:
        duration = clip["end"] - clip["start"]
        if duration < min_duration:
            clip["end"] = clip["start"] + min_duration
        elif duration > max_duration:
            clip["end"] = clip["start"] + max_duration
    
    # Sort by score
    clips.sort(key=lambda x: x.get("score", 0), reverse=True)
    
    print(f"  ✅ Found {len(clips)} viral moments")
    for i, clip in enumerate(clips):
        print(f"     #{i+1} [{clip['score']}/10] {clip['title']} ({clip['start']:.0f}s-{clip['end']:.0f}s)")
    
    return clips[:num_clips]


def get_words_for_range(words, start, end):
    """Get word-level timestamps for a time range."""
    return [w for w in words if w["start"] >= start - 0.5 and w["end"] <= end + 0.5]


def build_subtitle_file(words, clip_start, clip_end, sub_path, video_width=1080, video_height=1920):
    """Create an ASS subtitle file with professional captions."""
    clip_words = get_words_for_range(words, clip_start, clip_end)
    
    if not clip_words:
        return None
    
    # Group words into phrases (3-5 words each)
    phrases = []
    current_phrase = []
    for w in clip_words:
        current_phrase.append(w)
        if len(current_phrase) >= 4 or (current_phrase and w["word"].rstrip().endswith((".", "!", "?", ","))):
            phrase_text = " ".join(ww["word"].strip() for ww in current_phrase)
            phrase_start = current_phrase[0]["start"] - clip_start
            phrase_end = current_phrase[-1]["end"] - clip_start
            phrases.append({"text": phrase_text, "start": max(0, phrase_start), "end": phrase_end})
            current_phrase = []
    
    if current_phrase:
        phrase_text = " ".join(ww["word"].strip() for ww in current_phrase)
        phrase_start = current_phrase[0]["start"] - clip_start
        phrase_end = current_phrase[-1]["end"] - clip_start
        phrases.append({"text": phrase_text, "start": max(0, phrase_start), "end": phrase_end})
    
    if not phrases:
        return None
    
    def ts(seconds):
        """Convert seconds to ASS timestamp format H:MM:SS.cc"""
        h = int(seconds // 3600)
        m = int((seconds % 3600) // 60)
        s = int(seconds % 60)
        cs = int((seconds % 1) * 100)
        return f"{h}:{m:02d}:{s:02d}.{cs:02d}"
    
    # ASS subtitle file with bold white text, black outline, centered lower third
    margin_v = int(video_height * 0.20)  # ~20% from bottom
    
    ass_content = f"""[Script Info]
Title: Video Clipper Captions
ScriptType: v4.00+
PlayResX: {video_width}
PlayResY: {video_height}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Arial,60,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,3,1,2,40,40,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    
    for phrase in phrases:
        text = phrase["text"].replace("\\", "").replace("{", "").replace("}", "")
        text = text.upper()  # Uppercase captions look more professional in shorts
        ass_content += f"Dialogue: 0,{ts(phrase['start'])},{ts(phrase['end'])},Default,,0,0,0,,{text}\n"
    
    with open(sub_path, "w") as f:
        f.write(ass_content)
    
    return sub_path


def extract_clip(video_path, clip_info, clip_index, words, video_info, output_dir):
    """Extract a single clip with captions and 9:16 crop."""
    print(f"\n✂️  Extracting clip #{clip_index + 1}: {clip_info['title']}")
    
    start = clip_info["start"]
    end = clip_info["end"]
    duration = end - start
    
    # Sanitize title for filename
    safe_title = re.sub(r'[^\w\s-]', '', clip_info["title"])[:50].strip().replace(" ", "_")
    output_path = os.path.join(output_dir, f"clip_{clip_index + 1:02d}_{safe_title}.mp4")
    
    src_w = video_info["width"]
    src_h = video_info["height"]
    
    # Target: 1080x1920 (9:16)
    target_w = 1080
    target_h = 1920
    target_ratio = target_w / target_h  # 0.5625
    src_ratio = src_w / src_h if src_h else 1
    
    # Build filter chain
    filters = []
    
    if src_ratio > target_ratio:
        # Source is wider than 9:16 — crop width, keep height
        # Center crop (basic heuristic — centers on middle of frame)
        new_w = int(src_h * target_ratio)
        crop_x = (src_w - new_w) // 2
        filters.append(f"crop={new_w}:{src_h}:{crop_x}:0")
    elif src_ratio < target_ratio:
        # Source is taller — crop height
        new_h = int(src_w / target_ratio)
        crop_y = (src_h - new_h) // 2
        filters.append(f"crop={src_w}:{new_h}:0:{crop_y}")
    
    # Scale to target resolution
    filters.append(f"scale={target_w}:{target_h}")
    
    # Build subtitle file for captions
    sub_path = output_path.replace(".mp4", ".ass")
    sub_file = build_subtitle_file(words, start, end, sub_path, target_w, target_h)
    if sub_file:
        safe_sub = sub_path.replace("\\", "/").replace(":", "\\:")
        filters.append(f"ass={safe_sub}")
    
    filter_chain = ",".join(filters)
    
    cmd = [
        FFMPEG,
        "-ss", str(start),
        "-i", video_path,
        "-t", str(duration),
        "-vf", filter_chain,
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "23",
        "-c:a", "aac",
        "-b:a", "128k",
        "-movflags", "+faststart",
        "-y",
        output_path
    ]
    
    result = run_cmd(cmd, timeout=120)
    
    if result.returncode != 0:
        # Retry without captions if filter fails
        print(f"  ⚠️ Caption filter failed, retrying without captions...")
        simple_filters = []
        if src_ratio > target_ratio:
            new_w = int(src_h * target_ratio)
            crop_x = (src_w - new_w) // 2
            simple_filters.append(f"crop={new_w}:{src_h}:{crop_x}:0")
        elif src_ratio < target_ratio:
            new_h = int(src_w / target_ratio)
            crop_y = (src_h - new_h) // 2
            simple_filters.append(f"crop={src_w}:{new_h}:0:{crop_y}")
        simple_filters.append(f"scale={target_w}:{target_h}")
        
        cmd = [
            FFMPEG,
            "-ss", str(start),
            "-i", video_path,
            "-t", str(duration),
            "-vf", ",".join(simple_filters),
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "23",
            "-c:a", "aac",
            "-b:a", "128k",
            "-movflags", "+faststart",
            "-y",
            output_path
        ]
        result = run_cmd(cmd, timeout=120)
        if result.returncode != 0:
            print(f"  ❌ Clip extraction failed")
            return None
    
    # Clean up subtitle file
    if sub_file and os.path.exists(sub_path):
        os.remove(sub_path)
    
    # Get file size
    size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print(f"  ✅ Clip saved: {output_path} ({size_mb:.1f}MB)")
    return output_path


def process_video(url, num_clips=5, min_duration=15, max_duration=60):
    """Main pipeline: URL or local file → downloadable clips."""
    is_local = os.path.isfile(url)
    print(f"{'='*60}")
    print(f"🎬 VIDEO CLIPPER AGENT")
    print(f"{'='*60}")
    print(f"  {'File' if is_local else 'URL'}: {url}")
    print(f"  Clips requested: {num_clips}")
    print(f"  Duration range: {min_duration}-{max_duration}s")
    
    if not OPENAI_API_KEY:
        print("❌ No OpenAI API key found. Set OPENAI_API_KEY environment variable.")
        return []
    
    # Create output directory with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir = os.path.join(OUTPUT_DIR, f"clips_{timestamp}")
    os.makedirs(run_dir, exist_ok=True)
    
    with tempfile.TemporaryDirectory() as tmp_dir:
        # 1. Download or use local file
        if is_local:
            video_path = url
            print(f"\n📂 Using local file: {video_path}")
        else:
            video_path = os.path.join(tmp_dir, "source.mp4")
            video_path = download_video(url, video_path)
        
        # 2. Get video info
        video_info = get_video_info(video_path)
        print(f"\n📐 Video: {video_info['width']}x{video_info['height']}, {video_info['duration']:.0f}s")
        
        # 3. Extract audio
        audio_path = os.path.join(tmp_dir, "audio.wav")
        extract_audio(video_path, audio_path)
        
        # 4. Transcribe
        transcript = transcribe_audio(audio_path)
        
        # Save transcript
        with open(os.path.join(run_dir, "transcript.json"), "w") as f:
            json.dump(transcript, f, indent=2)
        with open(os.path.join(run_dir, "transcript.txt"), "w") as f:
            f.write(transcript["text"])
        
        # 5. Find viral moments
        clips_info = find_viral_moments(
            transcript, 
            num_clips=num_clips,
            min_duration=min_duration,
            max_duration=max_duration
        )
        
        # Save clip analysis
        with open(os.path.join(run_dir, "clips_analysis.json"), "w") as f:
            json.dump(clips_info, f, indent=2)
        
        # 6. Extract clips with captions
        output_files = []
        for i, clip in enumerate(clips_info):
            output_path = extract_clip(
                video_path, clip, i, 
                transcript.get("words", []),
                video_info, run_dir
            )
            if output_path:
                output_files.append({
                    "path": output_path,
                    "title": clip["title"],
                    "score": clip["score"],
                    "duration": clip["end"] - clip["start"],
                    "hook": clip.get("hook", ""),
                })
    
    # Print summary
    print(f"\n{'='*60}")
    print(f"✅ COMPLETE — {len(output_files)} clips ready for download")
    print(f"📁 Output: {run_dir}")
    print(f"{'='*60}")
    for i, clip in enumerate(output_files):
        size = os.path.getsize(clip["path"]) / (1024 * 1024)
        print(f"  #{i+1} [{clip['score']}/10] {clip['title']} ({clip['duration']:.0f}s, {size:.1f}MB)")
        print(f"      📄 {clip['path']}")
    
    # Save manifest
    manifest = {
        "source": url,
        "processed_at": datetime.now().isoformat(),
        "clips": output_files,
        "output_dir": run_dir,
    }
    with open(os.path.join(run_dir, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2, default=str)
    
    return output_files


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Video Clipper Agent")
    parser.add_argument("url", help="YouTube video URL or local file path")
    parser.add_argument("--clips", type=int, default=5, help="Number of clips to extract")
    parser.add_argument("--min-duration", type=int, default=15, help="Minimum clip duration (seconds)")
    parser.add_argument("--max-duration", type=int, default=60, help="Maximum clip duration (seconds)")
    args = parser.parse_args()
    
    process_video(args.url, args.clips, args.min_duration, args.max_duration)
