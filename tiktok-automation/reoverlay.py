#!/usr/bin/env python3
"""Re-overlay text on existing raw DALL-E images with updated positioning."""
import json
from pathlib import Path
from generate_illustrated_batch import overlay_text

BASE = Path(__file__).parent / "output" / "illustrated"

for slideshow_dir in BASE.iterdir():
    if not slideshow_dir.is_dir():
        continue
    
    meta_path = slideshow_dir / "metadata.json"
    if not meta_path.exists():
        # Need to figure out slides from raw files
        raw_files = sorted(slideshow_dir.glob("slide_*_raw.png"))
        if not raw_files:
            continue
        print(f"\n⚠️  No metadata for {slideshow_dir.name}, skipping")
        continue
    
    with open(meta_path) as f:
        meta = json.load(f)
    
    slides = meta["slides"]
    total = len(slides)
    
    print(f"\n🔄 Re-overlaying: {meta.get('title', slideshow_dir.name)} ({total} slides)")
    
    for i, slide in enumerate(slides, 1):
        raw_path = slideshow_dir / f"slide_{i:02d}_raw.png"
        final_path = slideshow_dir / f"slide_{i:02d}.png"
        
        if not raw_path.exists():
            print(f"  [{i}/{total}] ❌ No raw file, skipping")
            continue
        
        # Remove old final
        if final_path.exists():
            final_path.unlink()
        jpg_path = final_path.with_suffix('.jpg')
        if jpg_path.exists():
            jpg_path.unlink()
        
        overlay_text(raw_path, slide["headline"], slide["subtitle"], i, total, final_path)
        print(f"  [{i}/{total}] ✅ {slide['headline'][:40]}...")
    
    print(f"  ✅ Done: {slideshow_dir.name}")

print("\n🏁 All slideshows re-overlaid!")
