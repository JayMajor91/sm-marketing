#!/usr/bin/env python3
"""
Faceless Content Generator
Automated pipeline for creating viral-style vertical videos without faces.
"""

import os
import sys
import json
import argparse
import subprocess
import tempfile
import shutil
import requests
from pathlib import Path
import time
import re
import textwrap
from datetime import datetime
import openai

class FacelessContentGenerator:
    def __init__(self):
        self.workspace = Path("/home/clawd/.openclaw/workspace/faceless-content")
        self.tts_bin = "/home/clawd/.openclaw/tools/sherpa-onnx-tts/runtime/bin/sherpa-onnx-offline-tts"
        self.tts_model = "/home/clawd/.openclaw/tools/sherpa-onnx-tts/models/vits-piper-en_US-lessac-high/en_US-lessac-high.onnx"
        self.tts_tokens = "/home/clawd/.openclaw/tools/sherpa-onnx-tts/models/vits-piper-en_US-lessac-high/tokens.txt"
        self.tts_data = "/home/clawd/.openclaw/tools/sherpa-onnx-tts/models/vits-piper-en_US-lessac-high/espeak-ng-data"
        self.ffmpeg = "/home/clawd/bin/ffmpeg"
        self.openai_key = os.getenv('OPENAI_API_KEY')
        self.pexels_key = os.getenv('PEXELS_API_KEY', None)
        
        # Create workspace if it doesn't exist
        self.workspace.mkdir(parents=True, exist_ok=True)
        
        # Setup OpenAI client
        if self.openai_key:
            self.client = openai.OpenAI(api_key=self.openai_key)
        else:
            print("Warning: OPENAI_API_KEY not found. Script generation will be skipped.")
            self.client = None

    def generate_script(self, topic, duration=45):
        """Generate compelling script from topic using OpenAI"""
        if not self.client:
            # Return a default script if no OpenAI key
            return f"Amazing {topic} that will blow your mind! Here's what you need to know. This content is incredible and will change everything. Don't forget to like and subscribe!"
            
        try:
            prompt = f"""
            Create a {duration}-second viral TikTok script about: {topic}

            Structure:
            - Hook (first 3 seconds): Grab attention immediately 
            - Value (middle 80%): Deliver the core information
            - CTA (last 10%): Call to action (like, follow, comment)

            Rules:
            - Write in short, punchy sentences
            - Use numbers, lists, secrets, or "you won't believe" style hooks
            - Include emotional words (incredible, mind-blowing, secret, instant)
            - End with strong CTA
            - Target {duration} seconds when read aloud
            - No hashtags or emojis in the script

            Script:
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=300,
                temperature=0.7
            )
            
            script = response.choices[0].message.content.strip()
            return script
            
        except Exception as e:
            print(f"Error generating script: {e}")
            # Fallback script
            return f"Amazing {topic} that will blow your mind! Here's what you need to know. This content is incredible and will change everything. Don't forget to like and subscribe!"

    def extract_keywords(self, script):
        """Extract keywords for video search"""
        # Simple keyword extraction - remove common words
        stop_words = {
            'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by',
            'this', 'that', 'these', 'those', 'a', 'an', 'is', 'are', 'was', 'were', 'be',
            'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should',
            'you', 'your', 'we', 'our', 'they', 'them', 'it', 'its'
        }
        
        words = re.findall(r'\b[a-zA-Z]{3,}\b', script.lower())
        keywords = [word for word in words if word not in stop_words]
        
        # Return top 5 most relevant keywords
        return list(set(keywords))[:5]

    def generate_tts(self, script, output_path):
        """Generate voiceover using sherpa-onnx"""
        try:
            cmd = [
                self.tts_bin,
                f"--vits-model={self.tts_model}",
                f"--vits-tokens={self.tts_tokens}",
                f"--vits-data-dir={self.tts_data}",
                f"--output-filename={output_path}",
                "--vits-length-scale=1.0",  # Normal speed
                "--vits-noise-scale=0.667",
                script
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"TTS generation failed: {e}")
            print(f"stderr: {e.stderr}")
            return False

    def download_stock_videos(self, keywords, num_videos=4):
        """Download stock videos from Pexels"""
        video_files = []
        
        if not self.pexels_key:
            print("No Pexels API key found. Creating placeholder videos...")
            return self.create_placeholder_videos(num_videos)
        
        headers = {
            'Authorization': self.pexels_key
        }
        
        for i, keyword in enumerate(keywords[:num_videos]):
            try:
                # Search for videos
                url = f"https://api.pexels.com/videos/search"
                params = {
                    'query': keyword,
                    'per_page': 5,
                    'orientation': 'portrait'  # For vertical videos
                }
                
                response = requests.get(url, headers=headers, params=params)
                
                if response.status_code != 200:
                    print(f"Pexels API error for '{keyword}': {response.status_code}")
                    continue
                    
                data = response.json()
                videos = data.get('videos', [])
                
                if not videos:
                    print(f"No videos found for keyword: {keyword}")
                    continue
                
                # Get the first suitable video
                for video in videos:
                    video_files_list = video.get('video_files', [])
                    # Look for HD quality
                    suitable_file = None
                    for vf in video_files_list:
                        if vf.get('quality') == 'hd':
                            suitable_file = vf
                            break
                    
                    if not suitable_file and video_files_list:
                        suitable_file = video_files_list[0]  # Fallback to first available
                    
                    if suitable_file:
                        video_url = suitable_file['link']
                        
                        # Download video
                        video_response = requests.get(video_url)
                        if video_response.status_code == 200:
                            filename = self.workspace / f"stock_video_{i+1}.mp4"
                            with open(filename, 'wb') as f:
                                f.write(video_response.content)
                            video_files.append(str(filename))
                            print(f"Downloaded video for '{keyword}': {filename}")
                            break
                        
            except Exception as e:
                print(f"Error downloading video for '{keyword}': {e}")
                
        # Fill remaining slots with placeholder videos if needed
        while len(video_files) < num_videos:
            placeholder = self.create_placeholder_video(len(video_files) + 1)
            if placeholder:
                video_files.append(placeholder)
        
        return video_files

    def create_placeholder_videos(self, num_videos):
        """Create colored background videos as placeholders"""
        video_files = []
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
        
        for i in range(num_videos):
            color = colors[i % len(colors)]
            filename = self.workspace / f"placeholder_{i+1}.mp4"
            
            # Create 5-second colored background video
            cmd = [
                self.ffmpeg, '-y',
                '-f', 'lavfi',
                '-i', f'color={color}:size=1080x1920:duration=5',
                '-c:v', 'libx264',
                '-pix_fmt', 'yuv420p',
                str(filename)
            ]
            
            try:
                subprocess.run(cmd, capture_output=True, check=True)
                video_files.append(str(filename))
                print(f"Created placeholder video: {filename}")
            except subprocess.CalledProcessError as e:
                print(f"Failed to create placeholder video: {e}")
                
        return video_files

    def create_placeholder_video(self, index):
        """Create single placeholder video"""
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
        color = colors[(index - 1) % len(colors)]
        filename = self.workspace / f"placeholder_{index}.mp4"
        
        cmd = [
            self.ffmpeg, '-y',
            '-f', 'lavfi',
            '-i', f'color={color}:size=1080x1920:duration=5',
            '-c:v', 'libx264',
            '-pix_fmt', 'yuv420p',
            str(filename)
        ]
        
        try:
            subprocess.run(cmd, capture_output=True, check=True)
            print(f"Created placeholder video: {filename}")
            return str(filename)
        except subprocess.CalledProcessError as e:
            print(f"Failed to create placeholder video: {e}")
            return None

    def create_subtitle_file(self, script, audio_duration):
        """Create ASS subtitle file with viral-style formatting"""
        
        # Split script into words for word-by-word timing
        words = script.split()
        time_per_word = audio_duration / len(words) if words else 1
        
        # ASS file header with viral TikTok styling
        ass_content = """[Script Info]
Title: Faceless Content Subtitles
ScriptType: v4.00+

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Arial Black,80,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,3,0,2,30,30,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

        # Generate subtitle events
        current_time = 0
        for i, word in enumerate(words):
            start_time = current_time
            end_time = current_time + time_per_word
            
            # Format time for ASS (h:mm:ss.cc)
            start_ass = self.seconds_to_ass_time(start_time)
            end_ass = self.seconds_to_ass_time(end_time)
            
            # Add styling for emphasis on certain words
            if word.upper() in ['AMAZING', 'INCREDIBLE', 'SECRET', 'NOW', 'FREE', 'INSTANT']:
                styled_word = f"{{\\c&H00FFFF&}}{{\\fs100}}{word.upper()}{{\\r}}"
            else:
                styled_word = word.upper()
            
            ass_content += f"Dialogue: 0,{start_ass},{end_ass},Default,,0,0,0,,{styled_word}\\N\n"
            current_time = end_time
        
        # Write subtitle file
        subtitle_path = self.workspace / "subtitles.ass"
        with open(subtitle_path, 'w', encoding='utf-8') as f:
            f.write(ass_content)
            
        return str(subtitle_path)

    def seconds_to_ass_time(self, seconds):
        """Convert seconds to ASS time format (h:mm:ss.cc)"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = seconds % 60
        return f"{hours}:{minutes:02d}:{secs:05.2f}"

    def get_audio_duration(self, audio_path):
        """Get duration of audio file using ffmpeg"""
        cmd = [
            self.ffmpeg, '-i', audio_path, '-f', 'null', '-'
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            # Parse duration from stderr
            for line in result.stderr.split('\n'):
                if 'Duration:' in line:
                    duration_str = line.split('Duration:')[1].split(',')[0].strip()
                    h, m, s = duration_str.split(':')
                    return float(h) * 3600 + float(m) * 60 + float(s)
        except Exception as e:
            print(f"Error getting audio duration: {e}")
            
        return 30  # Default fallback

    def assemble_video(self, video_files, audio_path, subtitle_path, output_path, target_duration):
        """Assemble final video with FFmpeg"""
        
        # Create video list for concatenation
        video_list_path = self.workspace / "video_list.txt"
        
        # Calculate how long each video clip should be
        clip_duration = target_duration / len(video_files)
        
        with open(video_list_path, 'w') as f:
            for video in video_files:
                f.write(f"file '{video}'\n")
        
        # Step 1: Concatenate and resize videos to vertical format
        temp_concat = self.workspace / "temp_concat.mp4"
        
        concat_cmd = [
            self.ffmpeg, '-y',
            '-f', 'concat',
            '-safe', '0',
            '-i', str(video_list_path),
            '-vf', f'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setpts=PTS/{target_duration/5}',
            '-c:v', 'libx264',
            '-preset', 'medium',
            '-crf', '23',
            '-t', str(target_duration),
            str(temp_concat)
        ]
        
        try:
            subprocess.run(concat_cmd, capture_output=True, check=True)
            print("Video concatenation completed")
        except subprocess.CalledProcessError as e:
            print(f"Video concatenation failed: {e}")
            return False
        
        # Step 2: Add audio and subtitles
        final_cmd = [
            self.ffmpeg, '-y',
            '-i', str(temp_concat),
            '-i', audio_path,
            '-vf', f'ass={subtitle_path}',
            '-c:v', 'libx264',
            '-c:a', 'aac',
            '-preset', 'medium',
            '-crf', '23',
            '-shortest',  # End when shortest stream ends
            output_path
        ]
        
        try:
            subprocess.run(final_cmd, capture_output=True, check=True)
            print(f"Final video created: {output_path}")
            
            # Clean up temp files
            temp_concat.unlink(missing_ok=True)
            video_list_path.unlink(missing_ok=True)
            
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"Final video assembly failed: {e}")
            return False

    def create_slug(self, text):
        """Create URL-friendly slug from text"""
        text = re.sub(r'[^\w\s-]', '', text.lower())
        text = re.sub(r'[-\s]+', '-', text)
        return text.strip('-')[:50]  # Limit length

    def generate_video(self, input_text, duration=45, output_dir=None):
        """Main pipeline to generate faceless content video"""
        print("🎬 Starting Faceless Content Generation...")
        
        # Determine if input is topic or script
        if len(input_text.split()) > 20:
            script = input_text
            topic_for_filename = input_text[:50]
        else:
            topic_for_filename = input_text
            print(f"📝 Generating script for topic: {input_text}")
            script = self.generate_script(input_text, duration)
            print(f"Generated script:\n{script}\n")
        
        # Extract keywords for video search
        keywords = self.extract_keywords(script)
        print(f"🔍 Keywords for video search: {keywords}")
        
        # Generate voiceover
        print("🎤 Generating voiceover...")
        audio_path = self.workspace / "voiceover.wav"
        if not self.generate_tts(script, str(audio_path)):
            print("❌ Failed to generate TTS")
            return None
            
        # Get actual audio duration
        audio_duration = self.get_audio_duration(str(audio_path))
        print(f"🎵 Audio duration: {audio_duration:.2f} seconds")
        
        # Download/create video clips
        print("🎥 Acquiring video footage...")
        video_files = self.download_stock_videos(keywords)
        
        if not video_files:
            print("❌ No video files available")
            return None
            
        print(f"📹 Using {len(video_files)} video clips")
        
        # Create subtitles
        print("📝 Creating animated subtitles...")
        subtitle_path = self.create_subtitle_file(script, audio_duration)
        
        # Generate output filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        slug = self.create_slug(topic_for_filename)
        output_filename = f"{slug}_{timestamp}.mp4"
        
        if output_dir:
            output_path = Path(output_dir) / output_filename
        else:
            output_path = self.workspace / output_filename
            
        # Assemble final video
        print("🎬 Assembling final video...")
        if self.assemble_video(video_files, str(audio_path), subtitle_path, str(output_path), audio_duration):
            # Get file size
            file_size = output_path.stat().st_size
            file_size_mb = file_size / (1024 * 1024)
            
            print(f"\n✅ Video generation complete!")
            print(f"📁 Output file: {output_path}")
            print(f"📊 File size: {file_size_mb:.2f} MB")
            print(f"⏱️  Duration: {audio_duration:.2f} seconds")
            
            # Clean up temp files
            audio_path.unlink(missing_ok=True)
            Path(subtitle_path).unlink(missing_ok=True)
            for video_file in video_files:
                Path(video_file).unlink(missing_ok=True)
            
            return str(output_path)
        else:
            print("❌ Video assembly failed")
            return None

def main():
    parser = argparse.ArgumentParser(description='Faceless Content Generator')
    parser.add_argument('input', help='Topic or script text')
    parser.add_argument('--duration', type=int, choices=[30, 45, 60], default=45,
                       help='Target video duration in seconds')
    parser.add_argument('--output-dir', help='Output directory (default: workspace)')
    
    args = parser.parse_args()
    
    generator = FacelessContentGenerator()
    
    try:
        output_file = generator.generate_video(
            args.input, 
            duration=args.duration,
            output_dir=args.output_dir
        )
        
        if output_file:
            sys.exit(0)
        else:
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n⛔ Generation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()