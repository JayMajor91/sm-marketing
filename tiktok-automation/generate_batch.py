#!/usr/bin/env python3
"""
TikTok Content Pipeline — Full Batch
Generates new slideshows and converts them to ready-to-post video packages.

Usage:
    python3 generate_batch.py              # Generate 5 slideshows + convert to videos
    python3 generate_batch.py --count 10   # Generate 10 slideshows + convert
    python3 generate_batch.py --videos-only  # Only convert existing slideshows to videos
"""

import sys
import argparse
from pathlib import Path

# Add modules to path
sys.path.insert(0, str(Path(__file__).parent / "modules"))

from content_generator import generate_batch
from draft_uploader import process_all_slideshows


def main():
    parser = argparse.ArgumentParser(description="TikTok Content Pipeline")
    parser.add_argument("--count", type=int, default=5, help="Number of slideshows to generate")
    parser.add_argument("--videos-only", action="store_true", help="Skip generation, only convert existing to video")
    parser.add_argument("--force", action="store_true", help="Force reprocess existing videos")
    
    args = parser.parse_args()
    
    if not args.videos_only:
        print("=" * 60)
        print(f"📸 PHASE 1: Generating {args.count} slideshows")
        print("=" * 60)
        generate_batch(args.count)
    
    print("\n" + "=" * 60)
    print("🎬 PHASE 2: Converting to TikTok-ready videos")
    print("=" * 60)
    results = process_all_slideshows(force=args.force)
    
    print("\n" + "=" * 60)
    print("🎉 PIPELINE COMPLETE")
    print(f"📦 {len(results)} videos ready to post")
    print(f"📂 Check: tiktok-automation/output/ready_to_post/")
    print("=" * 60)


if __name__ == "__main__":
    main()
