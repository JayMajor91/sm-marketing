#!/usr/bin/env python3
"""
BeginnerAI — Video Creator
Assembles videos from TTS audio + generated visuals using FFmpeg/moviepy.
"""

import json
import os
import subprocess
import textwrap
import datetime
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(ASSETS_DIR, exist_ok=True)

# FFmpeg path (via imageio_ffmpeg)
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"

# Video settings
WIDTH = 1920
HEIGHT = 1080
FPS = 24
BG_COLOR = (15, 15, 25)  # Dark blue-black
ACCENT_COLOR = (0, 180, 255)  # Bright blue
TEXT_COLOR = (255, 255, 255)
SUBTITLE_BG = (0, 0, 0, 180)

# Shorts settings
SHORTS_WIDTH = 1080
SHORTS_HEIGHT = 1920


def create_title_card(title, output_path, width=WIDTH, height=HEIGHT):
    """Create a title card image."""
    img = Image.new("RGB", (width, height), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Try to load a nice font, fall back to default
    font_size = width // 20
    small_font_size = width // 35
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", small_font_size)
    except (IOError, OSError):
        font = ImageFont.load_default()
        small_font = font

    # Draw accent line at top
    draw.rectangle([(0, 0), (width, 8)], fill=ACCENT_COLOR)

    # Draw title (wrapped) — conservative chars per line to avoid overflow
    max_chars = max(15, (width - 120) // (font_size * 6 // 10))
    lines = textwrap.wrap(title, width=max_chars)
    total_text_height = len(lines) * (font_size + 10)
    y_start = (height - total_text_height) // 2 - 40

    for i, line in enumerate(lines):
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]
        x = (width - text_width) // 2
        y = y_start + i * (font_size + 10)
        # Shadow
        draw.text((x + 3, y + 3), line, font=font, fill=(0, 0, 0))
        draw.text((x, y), line, font=font, fill=TEXT_COLOR)

    # Draw "BeginnerAI" branding
    brand = "BeginnerAI"
    bbox = draw.textbbox((0, 0), brand, font=small_font)
    bw = bbox[2] - bbox[0]
    draw.text(((width - bw) // 2, height - 100), brand, font=small_font, fill=ACCENT_COLOR)

    img.save(output_path)
    return output_path


def create_section_card(text, section_num, output_path, width=WIDTH, height=HEIGHT):
    """Create a content section visual."""
    img = Image.new("RGB", (width, height), BG_COLOR)
    draw = ImageDraw.Draw(img)

    font_size = width // 28
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", font_size)
        num_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", width // 8)
    except (IOError, OSError):
        font = ImageFont.load_default()
        num_font = font

    # Draw large section number
    num_text = str(section_num)
    bbox = draw.textbbox((0, 0), num_text, font=num_font)
    nw = bbox[2] - bbox[0]
    draw.text(((width - nw) // 2, 60), num_text, font=num_font, fill=(*ACCENT_COLOR, 60))

    # Draw content text (wrapped)
    max_chars = width // (font_size // 2) - 4
    lines = textwrap.wrap(text[:200], width=max_chars)  # First 200 chars as key point
    y = height // 3
    for line in lines[:6]:
        bbox = draw.textbbox((0, 0), line, font=font)
        tw = bbox[2] - bbox[0]
        x = (width - tw) // 2
        draw.text((x, y), line, font=font, fill=TEXT_COLOR)
        y += font_size + 8

    # Bottom accent
    draw.rectangle([(0, height - 8), (width, height)], fill=ACCENT_COLOR)

    img.save(output_path)
    return output_path


def create_cta_card(output_path, width=WIDTH, height=HEIGHT):
    """Create the end-screen CTA card."""
    img = Image.new("RGB", (width, height), BG_COLOR)
    draw = ImageDraw.Draw(img)

    try:
        big_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", width // 16)
        med_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", width // 30)
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", width // 40)
    except (IOError, OSError):
        big_font = med_font = small_font = ImageFont.load_default()

    # Subscribe text
    sub_text = "SUBSCRIBE"
    bbox = draw.textbbox((0, 0), sub_text, font=big_font)
    sw = bbox[2] - bbox[0]
    draw.text(((width - sw) // 2, height // 4), sub_text, font=big_font, fill=ACCENT_COLOR)

    # Newsletter CTA
    cta1 = "📧 Join the FREE BeginnerAI Newsletter"
    bbox = draw.textbbox((0, 0), cta1, font=med_font)
    cw = bbox[2] - bbox[0]
    draw.text(((width - cw) // 2, height // 2), cta1, font=med_font, fill=TEXT_COLOR)

    cta2 = "Link in the description 👇"
    bbox = draw.textbbox((0, 0), cta2, font=small_font)
    cw2 = bbox[2] - bbox[0]
    draw.text(((width - cw2) // 2, height // 2 + 80), cta2, font=small_font, fill=(200, 200, 200))

    # Accent bars
    draw.rectangle([(0, 0), (width, 8)], fill=ACCENT_COLOR)
    draw.rectangle([(0, height - 8), (width, height)], fill=ACCENT_COLOR)

    img.save(output_path)
    return output_path


def create_thumbnail(title, output_path):
    """Create a YouTube thumbnail (1280x720)."""
    w, h = 1280, 720
    img = Image.new("RGB", (w, h), (20, 20, 40))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 56)
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 32)
    except (IOError, OSError):
        font = small_font = ImageFont.load_default()

    # Gradient-ish background
    for y_pos in range(h):
        r = int(15 + (y_pos / h) * 30)
        g = int(15 + (y_pos / h) * 10)
        b = int(40 + (y_pos / h) * 40)
        draw.line([(0, y_pos), (w, y_pos)], fill=(r, g, b))

    # Accent rectangle on left
    draw.rectangle([(0, 0), (12, h)], fill=ACCENT_COLOR)

    # Title text
    lines = textwrap.wrap(title, width=22)
    y_start = (h - len(lines) * 70) // 2
    for i, line in enumerate(lines[:3]):
        y = y_start + i * 70
        # Shadow
        draw.text((52, y + 3), line, font=font, fill=(0, 0, 0))
        draw.text((50, y), line, font=font, fill=(255, 255, 255))

    # BeginnerAI badge
    badge_text = "BeginnerAI"
    draw.rounded_rectangle([(w - 250, h - 65), (w - 20, h - 20)], radius=10, fill=ACCENT_COLOR)
    bbox = draw.textbbox((0, 0), badge_text, font=small_font)
    bw = bbox[2] - bbox[0]
    draw.text((w - 135 - bw // 2, h - 58), badge_text, font=small_font, fill=(255, 255, 255))

    img.save(output_path, quality=95)
    return output_path


def generate_tts_audio(text, output_path):
    """Generate TTS audio using gTTS (Google Text-to-Speech — free, no API key)."""
    try:
        from gtts import gTTS

        # gTTS outputs mp3 directly
        tts = gTTS(text=text[:5000], lang='en', slow=False)
        tts.save(output_path)

        if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
            print(f"   🔊 TTS generated: {os.path.getsize(output_path) // 1024}KB")
            return output_path
    except Exception as e:
        print(f"   ⚠️ gTTS failed: {e}")

    # Fallback: use espeak if available
    try:
        wav_path = output_path.replace(".mp3", ".wav")
        result = subprocess.run(
            ["espeak", "-w", wav_path, "-s", "160", "-p", "50", text[:5000]],
            capture_output=True, text=True, timeout=60
        )
        if result.returncode == 0 and os.path.exists(wav_path):
            subprocess.run(
                [FFMPEG, "-i", wav_path, "-y", output_path],
                capture_output=True, timeout=60
            )
            if os.path.exists(output_path):
                os.remove(wav_path)
                return output_path
            return wav_path
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass

    # Last resort: generate silence of appropriate length
    word_count = len(text.split())
    duration = max(5, word_count / 2.5)  # ~150 wpm
    subprocess.run(
        [FFMPEG, "-f", "lavfi", "-i", f"anullsrc=r=44100:cl=mono",
         "-t", str(duration), "-y", output_path],
        capture_output=True, timeout=30
    )
    return output_path


def assemble_video(script_path, output_path=None):
    """Assemble a complete video from a script file."""
    with open(script_path) as f:
        script_data = json.load(f)

    title = script_data["title"]
    sections = script_data["script"]
    vid_type = script_data.get("type", "video")
    is_short = vid_type == "short"

    w = SHORTS_WIDTH if is_short else WIDTH
    h = SHORTS_HEIGHT if is_short else HEIGHT

    date_str = datetime.datetime.utcnow().strftime("%Y-%m-%d_%H%M")
    safe_title = "".join(c if c.isalnum() or c in " -_" else "" for c in title)[:50].strip().replace(" ", "-")

    if not output_path:
        output_path = os.path.join(OUTPUT_DIR, f"{date_str}_{safe_title}.mp4")

    temp_dir = os.path.join(OUTPUT_DIR, "temp")
    os.makedirs(temp_dir, exist_ok=True)

    segment_files = []

    for i, section in enumerate(sections):
        section_type = section.get("type", f"section_{i}")
        text = section["text"]
        duration = section.get("duration", 30)

        # Create visual
        img_path = os.path.join(temp_dir, f"section_{i}.png")
        if section_type == "hook" or section_type == "intro":
            create_title_card(title, img_path, w, h)
        elif section_type == "cta":
            create_cta_card(img_path, w, h)
        else:
            point_num = i
            create_section_card(text[:150], point_num, img_path, w, h)

        # Create audio for this section
        audio_path = os.path.join(temp_dir, f"section_{i}.mp3")
        generate_tts_audio(text, audio_path)

        # Get actual audio duration
        try:
            probe = subprocess.run(
                [FFMPEG, "-i", audio_path, "-f", "null", "-"],
                capture_output=True, text=True, timeout=10
            )
            # Parse duration from ffmpeg output
            for line in probe.stderr.split("\n"):
                if "Duration:" in line:
                    parts = line.split("Duration:")[1].split(",")[0].strip()
                    h_m_s = parts.split(":")
                    actual_dur = float(h_m_s[0]) * 3600 + float(h_m_s[1]) * 60 + float(h_m_s[2])
                    duration = max(duration, actual_dur + 1)  # Add 1s padding
                    break
        except Exception:
            pass

        # Create video segment: static image + audio
        segment_path = os.path.join(temp_dir, f"segment_{i}.mp4")
        subprocess.run([
            FFMPEG,
            "-loop", "1", "-i", img_path,
            "-i", audio_path,
            "-c:v", "libx264", "-tune", "stillimage",
            "-c:a", "aac", "-b:a", "128k",
            "-pix_fmt", "yuv420p",
            "-t", str(int(duration)),
            "-shortest",
            "-y", segment_path
        ], capture_output=True, timeout=120)

        if os.path.exists(segment_path):
            segment_files.append(segment_path)

    if not segment_files:
        print("❌ No segments created")
        return None

    # Concatenate all segments
    concat_file = os.path.join(temp_dir, "concat.txt")
    with open(concat_file, "w") as f:
        for seg in segment_files:
            f.write(f"file '{seg}'\n")

    subprocess.run([
        FFMPEG,
        "-f", "concat", "-safe", "0",
        "-i", concat_file,
        "-c", "copy",
        "-y", output_path
    ], capture_output=True, timeout=300)

    # Create thumbnail
    thumb_path = output_path.replace(".mp4", "_thumb.jpg")
    create_thumbnail(title, thumb_path)

    # Cleanup temp
    for f_path in os.listdir(temp_dir):
        try:
            os.remove(os.path.join(temp_dir, f_path))
        except OSError:
            pass

    if os.path.exists(output_path):
        size_mb = os.path.getsize(output_path) / (1024 * 1024)
        print(f"✅ Video created: {output_path} ({size_mb:.1f} MB)")
        print(f"✅ Thumbnail: {thumb_path}")
        return output_path
    else:
        print("❌ Video assembly failed")
        return None


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        result = assemble_video(sys.argv[1])
    else:
        print("Usage: python3 create_video.py <script.json>")
