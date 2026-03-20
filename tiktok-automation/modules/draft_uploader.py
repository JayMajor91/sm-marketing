#!/usr/bin/env python3
"""
TikTok Draft Uploader — Phase 2
Converts slideshow images into TikTok-ready videos and packages them for upload.

Two modes:
1. LOCAL: Generates MP4 videos from slideshows + caption files → Jay uploads manually from phone
2. API: (Future) Direct upload via TikTok Content Posting API as SELF_ONLY (private)

The key insight: TikTok suppresses API-posted content in the algorithm.
So we post as DRAFTS/private → Jay adds trending sound from phone → publishes manually.
"""

import json
import os
import subprocess
import sys
import glob
from datetime import datetime
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent.parent
OUTPUT_DIR = BASE_DIR / "output"
SLIDESHOWS_DIR = OUTPUT_DIR / "slideshows"
VIDEOS_DIR = OUTPUT_DIR / "videos"
READY_DIR = OUTPUT_DIR / "ready_to_post"
CONFIG_PATH = BASE_DIR / "config.json"

# Video settings
VIDEO_WIDTH = 1080
VIDEO_HEIGHT = 1920
SLIDE_DURATION = 3.5  # seconds per slide
TRANSITION_DURATION = 0.5  # crossfade between slides
FPS = 30
VIDEO_CODEC = "libx264"
VIDEO_PRESET = "medium"
VIDEO_CRF = 23  # Quality (lower = better, 18-28 range)


def load_config():
    """Load configuration."""
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)


def get_slideshow_dirs():
    """Get all slideshow directories with their metadata."""
    slideshows = []
    for meta_path in sorted(SLIDESHOWS_DIR.glob("*/metadata.json")):
        with open(meta_path, "r") as f:
            metadata = json.load(f)
        slideshow_dir = meta_path.parent
        slides = sorted(slideshow_dir.glob("slide_*.png"))
        if slides:
            slideshows.append({
                "dir": slideshow_dir,
                "metadata": metadata,
                "slides": slides,
                "id": slideshow_dir.name
            })
    return slideshows


def generate_caption(metadata, config):
    """Generate TikTok caption with hashtags from slideshow metadata."""
    hook = metadata.get("hook", "")
    topic = metadata.get("topic", "")
    
    # Core hashtags for AI marketing niche
    core_hashtags = [
        "#aimarketing", "#artificialintelligence", "#marketingtips",
        "#aitools", "#digitalmarketing", "#marketingautomation"
    ]
    
    # Rotating viral hashtags
    viral_hashtags = [
        "#fyp", "#foryou", "#viral", "#trending",
        "#learnontiktok", "#techtok", "#aitok"
    ]
    
    # Topic-specific hashtags
    topic_lower = topic.lower()
    topic_hashtags = []
    if "chatgpt" in topic_lower or "prompt" in topic_lower:
        topic_hashtags = ["#chatgpt", "#promptengineering", "#gpt"]
    elif "automat" in topic_lower or "email" in topic_lower:
        topic_hashtags = ["#automation", "#workflow", "#n8n"]
    elif "tool" in topic_lower or "stack" in topic_lower:
        topic_hashtags = ["#aitools", "#techstack", "#saas"]
    elif "mistake" in topic_lower or "avoid" in topic_lower:
        topic_hashtags = ["#marketingmistakes", "#protips"]
    elif "content" in topic_lower:
        topic_hashtags = ["#contentcreation", "#contentmarketing"]
    elif "lead" in topic_lower:
        topic_hashtags = ["#leadgeneration", "#salesfunnel"]
    
    # Build caption: hook + CTA + hashtags
    # TikTok caption limit is 2200 chars
    cta = "🔗 Link in bio → AI Enabled Marketer community"
    
    # Select hashtags (mix of core + viral + topic, max ~10)
    selected_hashtags = core_hashtags[:3] + viral_hashtags[:3] + topic_hashtags[:2]
    hashtag_str = " ".join(selected_hashtags)
    
    caption = f"{hook}\n\n{cta}\n\n{hashtag_str}"
    
    return caption


def create_video_from_slides(slideshow, output_path):
    """
    Convert slideshow images to a TikTok-ready MP4 video using FFmpeg.
    
    Uses crossfade transitions between slides with a subtle zoom effect.
    """
    slides = slideshow["slides"]
    num_slides = len(slides)
    
    if num_slides == 0:
        print(f"  ⚠️  No slides found, skipping")
        return False
    
    # Calculate total duration
    total_duration = (SLIDE_DURATION * num_slides) - (TRANSITION_DURATION * (num_slides - 1))
    
    # Build FFmpeg filter complex for crossfade transitions
    # First, scale all images to exact dimensions and set duration
    inputs = []
    filter_parts = []
    
    for i, slide in enumerate(slides):
        inputs.extend(["-loop", "1", "-t", str(SLIDE_DURATION), "-i", str(slide)])
    
    if num_slides == 1:
        # Single slide — just scale and output
        filter_complex = (
            f"[0:v]scale={VIDEO_WIDTH}:{VIDEO_HEIGHT}:force_original_aspect_ratio=decrease,"
            f"pad={VIDEO_WIDTH}:{VIDEO_HEIGHT}:(ow-iw)/2:(oh-ih)/2:black,"
            f"setsar=1,fps={FPS},format=yuv420p[out]"
        )
    else:
        # Multiple slides — build crossfade chain
        # Scale each input
        for i in range(num_slides):
            filter_parts.append(
                f"[{i}:v]scale={VIDEO_WIDTH}:{VIDEO_HEIGHT}:force_original_aspect_ratio=decrease,"
                f"pad={VIDEO_WIDTH}:{VIDEO_HEIGHT}:(ow-iw)/2:(oh-ih)/2:black,"
                f"setsar=1,fps={FPS}[s{i}]"
            )
        
        # Chain crossfades
        # First crossfade: [s0][s1] -> [cf0]
        # Second: [cf0][s2] -> [cf1]
        # etc.
        prev = "s0"
        for i in range(1, num_slides):
            offset = SLIDE_DURATION * i - TRANSITION_DURATION * i
            out_label = f"cf{i-1}" if i < num_slides - 1 else "cfout"
            filter_parts.append(
                f"[{prev}][s{i}]xfade=transition=fade:duration={TRANSITION_DURATION}:offset={offset:.2f}[{out_label}]"
            )
            prev = out_label
        
        # Final format conversion
        filter_parts.append(f"[{prev}]format=yuv420p[out]")
        filter_complex = ";\n".join(filter_parts)
    
    # Build FFmpeg command
    cmd = ["ffmpeg", "-y"]
    cmd.extend(inputs)
    cmd.extend([
        "-filter_complex", filter_complex,
        "-map", "[out]",
        "-c:v", VIDEO_CODEC,
        "-preset", VIDEO_PRESET,
        "-crf", str(VIDEO_CRF),
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",  # Web-optimized
        str(output_path)
    ])
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=120
        )
        if result.returncode != 0:
            print(f"  ❌ FFmpeg error: {result.stderr[-500:]}")
            return False
        return True
    except subprocess.TimeoutExpired:
        print(f"  ❌ FFmpeg timed out after 120s")
        return False
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False


def package_for_upload(slideshow, video_path, caption, config):
    """
    Create a 'ready to post' package with video + caption + metadata.
    """
    slideshow_id = slideshow["id"]
    package_dir = READY_DIR / slideshow_id
    package_dir.mkdir(parents=True, exist_ok=True)
    
    # Copy/link video
    video_dest = package_dir / "video.mp4"
    if video_dest.exists():
        video_dest.unlink()
    os.symlink(video_path, video_dest)
    
    # Write caption file
    caption_path = package_dir / "caption.txt"
    with open(caption_path, "w") as f:
        f.write(caption)
    
    # Write posting instructions
    instructions_path = package_dir / "POST_INSTRUCTIONS.md"
    with open(instructions_path, "w") as f:
        f.write(f"""# TikTok Post — {slideshow['metadata'].get('topic', 'Unknown')}

## Quick Upload Steps
1. Open TikTok app on your phone
2. Tap (+) to create new post
3. Upload `video.mp4` from this folder
4. Copy-paste caption from `caption.txt`
5. **ADD A TRENDING SOUND** (this is crucial for reach!)
6. Set to "Everyone" visibility
7. Post!

## Caption (copy this):
```
{caption}
```

## Metadata
- **Hook:** {slideshow['metadata'].get('hook', 'N/A')}
- **Topic:** {slideshow['metadata'].get('topic', 'N/A')}  
- **Slides:** {len(slideshow['slides'])}
- **Video Duration:** ~{len(slideshow['slides']) * SLIDE_DURATION - (len(slideshow['slides'])-1) * TRANSITION_DURATION:.1f}s
- **Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}
- **Account:** @{config['account']['username']}

## Tips
- Post during peak hours (11am, 4pm, or 9pm UTC)
- Trending sounds boost reach 2-5x
- First 3 seconds matter most — the hook slide is designed for this
- Engage with comments in the first hour for algorithm boost
""")
    
    # Write machine-readable metadata
    meta_path = package_dir / "package.json"
    with open(meta_path, "w") as f:
        json.dump({
            "slideshow_id": slideshow_id,
            "topic": slideshow["metadata"].get("topic", ""),
            "hook": slideshow["metadata"].get("hook", ""),
            "slide_count": len(slideshow["slides"]),
            "video_path": str(video_path),
            "caption": caption,
            "created_at": datetime.now().isoformat(),
            "account": config["account"]["username"],
            "status": "ready_to_post",
            "posted": False
        }, f, indent=2)
    
    return package_dir


def process_all_slideshows(force=False):
    """
    Process all slideshows: convert to video, generate captions, package for upload.
    
    Args:
        force: If True, reprocess already-converted slideshows
    """
    config = load_config()
    slideshows = get_slideshow_dirs()
    
    if not slideshows:
        print("📭 No slideshows found to process")
        return []
    
    # Create output directories
    VIDEOS_DIR.mkdir(parents=True, exist_ok=True)
    READY_DIR.mkdir(parents=True, exist_ok=True)
    
    print(f"🎬 Processing {len(slideshows)} slideshows...")
    results = []
    
    for i, slideshow in enumerate(slideshows, 1):
        sid = slideshow["id"]
        topic = slideshow["metadata"].get("topic", "Unknown")
        print(f"\n[{i}/{len(slideshows)}] {topic}")
        print(f"  📁 {sid} ({len(slideshow['slides'])} slides)")
        
        video_path = VIDEOS_DIR / f"{sid}.mp4"
        
        # Skip if already processed (unless force)
        if video_path.exists() and not force:
            print(f"  ⏭️  Already converted, skipping (use --force to redo)")
            # Still generate caption and package
        else:
            # Convert slides to video
            print(f"  🎥 Creating video...")
            success = create_video_from_slides(slideshow, video_path)
            if not success:
                print(f"  ❌ Failed to create video, skipping")
                continue
            
            # Get file size
            size_mb = video_path.stat().st_size / (1024 * 1024)
            print(f"  ✅ Video created ({size_mb:.1f} MB)")
        
        # Generate caption
        caption = generate_caption(slideshow["metadata"], config)
        print(f"  📝 Caption generated ({len(caption)} chars)")
        
        # Package for upload
        package_dir = package_for_upload(slideshow, video_path, caption, config)
        print(f"  📦 Packaged at {package_dir}")
        
        results.append({
            "id": sid,
            "topic": topic,
            "video": str(video_path),
            "package": str(package_dir),
            "caption_length": len(caption)
        })
    
    # Summary
    print(f"\n{'='*60}")
    print(f"🏁 DONE: {len(results)}/{len(slideshows)} slideshows processed")
    print(f"📂 Ready-to-post packages: {READY_DIR}")
    print(f"\nJay: Open each folder in ready_to_post/, upload video.mp4 to TikTok,")
    print(f"paste the caption, add a trending sound, and publish! 🚀")
    
    return results


def process_single(slideshow_id, force=False):
    """Process a single slideshow by ID."""
    config = load_config()
    slideshow_dir = SLIDESHOWS_DIR / slideshow_id
    
    if not slideshow_dir.exists():
        print(f"❌ Slideshow not found: {slideshow_id}")
        return None
    
    meta_path = slideshow_dir / "metadata.json"
    if not meta_path.exists():
        print(f"❌ No metadata.json in {slideshow_id}")
        return None
    
    with open(meta_path, "r") as f:
        metadata = json.load(f)
    
    slides = sorted(slideshow_dir.glob("slide_*.png"))
    slideshow = {
        "dir": slideshow_dir,
        "metadata": metadata,
        "slides": slides,
        "id": slideshow_id
    }
    
    VIDEOS_DIR.mkdir(parents=True, exist_ok=True)
    READY_DIR.mkdir(parents=True, exist_ok=True)
    
    video_path = VIDEOS_DIR / f"{slideshow_id}.mp4"
    
    if video_path.exists() and not force:
        print(f"⏭️  Video already exists (use --force to redo)")
    else:
        print(f"🎥 Creating video from {len(slides)} slides...")
        success = create_video_from_slides(slideshow, video_path)
        if not success:
            return None
        size_mb = video_path.stat().st_size / (1024 * 1024)
        print(f"✅ Video created ({size_mb:.1f} MB)")
    
    caption = generate_caption(metadata, config)
    package_dir = package_for_upload(slideshow, video_path, caption, config)
    print(f"📦 Ready at: {package_dir}")
    
    return {
        "id": slideshow_id,
        "video": str(video_path),
        "package": str(package_dir)
    }


def list_ready():
    """List all ready-to-post packages."""
    if not READY_DIR.exists():
        print("📭 No ready-to-post packages yet")
        return
    
    packages = sorted(READY_DIR.glob("*/package.json"))
    if not packages:
        print("📭 No ready-to-post packages yet")
        return
    
    print(f"📋 Ready-to-post packages ({len(packages)}):\n")
    for pkg_path in packages:
        with open(pkg_path, "r") as f:
            pkg = json.load(f)
        
        status = "✅ POSTED" if pkg.get("posted") else "📤 READY"
        print(f"  {status} [{pkg['slideshow_id']}]")
        print(f"    Topic: {pkg['topic']}")
        print(f"    Hook: {pkg['hook']}")
        print(f"    Slides: {pkg['slide_count']}")
        print(f"    Created: {pkg['created_at']}")
        print()


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="TikTok Draft Uploader")
    parser.add_argument("action", choices=["process", "single", "list"],
                        help="Action: process all, single slideshow, or list ready")
    parser.add_argument("--id", help="Slideshow ID (for 'single' action)")
    parser.add_argument("--force", action="store_true",
                        help="Force reprocessing of existing videos")
    
    args = parser.parse_args()
    
    if args.action == "process":
        process_all_slideshows(force=args.force)
    elif args.action == "single":
        if not args.id:
            print("❌ --id required for 'single' action")
            sys.exit(1)
        process_single(args.id, force=args.force)
    elif args.action == "list":
        list_ready()
