#!/usr/bin/env python3
"""
TikTok Illustrated Content Generator — V2
Uses DALL-E 3 for illustrations + Pillow for text overlays.
"""

import requests
import json
import base64
import os
import sys
import time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# Config
BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"
API_KEY_PATH = Path(__file__).parent.parent / ".openai_api_key"
API_KEY = API_KEY_PATH.read_text().strip()

# Visual config
COLORS = {
    "bg_cream": (245, 240, 232),
    "text_dark": (44, 44, 44),
    "text_subtitle": (100, 100, 100),
    "text_watermark": (150, 150, 150),
    "dot_active": (0, 180, 216),
    "dot_inactive": (180, 180, 180),
    "overlay_bg": (245, 240, 232, 210),
}

# Font setup
FONT_PATHS = [
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
    '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',
    '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf',
]

def get_fonts():
    for fp in FONT_PATHS:
        if os.path.exists(fp):
            light_fp = fp.replace('Bold', 'Regular').replace('bold', 'regular')
            if not os.path.exists(light_fp):
                light_fp = fp
            return {
                "headline": ImageFont.truetype(fp, 58),
                "subtitle": ImageFont.truetype(light_fp, 36),
                "watermark": ImageFont.truetype(light_fp, 26),
                "number": ImageFont.truetype(fp, 52),
            }
    return None


MASCOT_BASE = """a friendly robot mascot named Marky (compact humanoid robot with a rectangular screen face showing {emotion}, teal/cyan body color, navy baseball cap with 'AI' on it, white gloves, wearing a teal business jacket with buttons)"""

STYLE_BASE = """Style: vintage educational cartoon illustration, hand-drawn textured feel, warm muted color palette (cream, teal, navy, gold accents). Clean lines with subtle paper grain texture. Background has warm cream/off-white tone. NO TEXT ANYWHERE in the image. Leave a plain cream/beige strip from 10% to 22% from the top of the image (for text overlay). Keep bottom 25% relatively simple (will be covered by UI). Portrait orientation."""


def generate_image(prompt, output_path, retries=2):
    """Generate an image via DALL-E 3."""
    for attempt in range(retries + 1):
        try:
            resp = requests.post(
                'https://api.openai.com/v1/images/generations',
                headers={'Authorization': f'Bearer {API_KEY}', 'Content-Type': 'application/json'},
                json={
                    'model': 'dall-e-3',
                    'prompt': prompt,
                    'n': 1,
                    'size': '1024x1792',
                    'quality': 'hd',
                    'response_format': 'b64_json'
                },
                timeout=120
            )
            if resp.status_code == 200:
                img_b64 = resp.json()['data'][0]['b64_json']
                output_path.write_bytes(base64.b64decode(img_b64))
                return True
            elif resp.status_code == 429:
                print(f"    ⏳ Rate limited, waiting 30s...")
                time.sleep(30)
                continue
            else:
                print(f"    ❌ API error {resp.status_code}: {resp.text[:200]}")
                if attempt < retries:
                    time.sleep(5)
                    continue
                return False
        except Exception as e:
            print(f"    ❌ Exception: {e}")
            if attempt < retries:
                time.sleep(5)
                continue
            return False
    return False


def overlay_text(img_path, headline, subtitle, slide_num, total_slides, output_path):
    """Overlay text on a DALL-E generated illustration."""
    fonts = get_fonts()
    if not fonts:
        print("    ❌ No fonts found!")
        return False

    img = Image.open(img_path).convert('RGBA')
    W, H = img.size

    # TikTok safe zones (9:16 / 1024x1792):
    # Top: ~25% covered by search bar, back button, and photo slideshow UI
    # Bottom: ~25% covered by username, caption, like/comment/share
    # Right: ~10% covered by action buttons
    SAFE_TOP = 450       # Start text well below TikTok top UI (~25% from top)
    SAFE_BOTTOM = 420    # Keep elements above TikTok bottom UI

    # Semi-transparent overlay for text readability (in safe zone)
    overlay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay)
    
    # Calculate text height needed
    header_top = SAFE_TOP - 20
    header_height_end = SAFE_TOP + (200 if '\n' in headline else 150)
    overlay_draw.rectangle([(0, header_top), (W, header_height_end)], fill=COLORS["overlay_bg"])
    
    img = Image.alpha_composite(img, overlay)
    draw = ImageDraw.Draw(img)

    # Headline — positioned in TikTok safe zone
    y_start = SAFE_TOP
    draw.multiline_text(
        (W // 2, y_start), headline,
        font=fonts["headline"], fill=COLORS["text_dark"],
        anchor='ma', align='center', spacing=8
    )

    # Subtitle
    subtitle_y = y_start + 130 if '\n' in headline else y_start + 80
    draw.text(
        (W // 2, subtitle_y), subtitle,
        font=fonts["subtitle"], fill=COLORS["text_subtitle"],
        anchor='ma'
    )

    # Slide indicator dots — above TikTok bottom UI
    dot_y = H - SAFE_BOTTOM - 30
    dot_spacing = 20
    total_width = (total_slides - 1) * dot_spacing
    start_x = W // 2 - total_width // 2
    for i in range(total_slides):
        x = start_x + i * dot_spacing
        color = COLORS["dot_active"] if i == slide_num - 1 else COLORS["dot_inactive"]
        draw.ellipse([(x - 5, dot_y - 5), (x + 5, dot_y + 5)], fill=color)

    # Watermark — above dots, still in safe zone
    draw.text(
        (W // 2, H - SAFE_BOTTOM), "@the.ai.marketer3",
        font=fonts["watermark"], fill=COLORS["text_watermark"],
        anchor='ma'
    )

    # Save
    img.convert('RGB').save(output_path, 'PNG')
    
    # Also save JPG
    jpg_path = output_path.with_suffix('.jpg')
    img.convert('RGB').save(jpg_path, 'JPEG', quality=90)
    
    return True


def generate_slideshow(topic_data):
    """Generate a full illustrated slideshow."""
    topic_id = topic_data["id"]
    slides = topic_data["slides"]
    total = len(slides)
    
    # Create output directory
    out_dir = OUTPUT_DIR / "illustrated" / topic_id
    out_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"\n🎨 Generating: {topic_data['title']}")
    print(f"   {total} slides, estimated cost: ${total * 0.08:.2f}")
    
    for i, slide in enumerate(slides, 1):
        print(f"\n  [{i}/{total}] {slide['headline']}")
        
        raw_path = out_dir / f"slide_{i:02d}_raw.png"
        final_path = out_dir / f"slide_{i:02d}.png"
        
        # Skip if already generated
        if final_path.exists():
            print(f"    ⏭️  Already exists, skipping")
            continue
        
        # Build DALL-E prompt
        mascot = MASCOT_BASE.format(emotion=slide["emotion"])
        prompt = f"A vintage retro cartoon illustration of {mascot}. {slide['scene']} {STYLE_BASE}"
        
        print(f"    🖼️  Generating illustration...")
        success = generate_image(prompt, raw_path)
        if not success:
            print(f"    ❌ Failed to generate, skipping")
            continue
        
        print(f"    ✏️  Overlaying text...")
        overlay_text(raw_path, slide["headline"], slide["subtitle"], i, total, final_path)
        
        size_kb = final_path.stat().st_size / 1024
        print(f"    ✅ Done ({size_kb:.0f} KB)")
        
        # Rate limit: DALL-E 3 allows ~5 req/min
        if i < total:
            print(f"    ⏳ Waiting 15s (rate limit)...")
            time.sleep(15)
    
    # Generate caption
    caption_lines = [f"{slides[0]['headline'].replace(chr(10), ' ')} 🤖", ""]
    
    # Add numbered steps from body slides (skip hook + CTA)
    body_slides = slides[1:-1]
    for idx, s in enumerate(body_slides, 1):
        emoji_nums = ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣", "9️⃣", "🔟"]
        num_emoji = emoji_nums[idx - 1] if idx <= len(emoji_nums) else f"{idx}."
        headline_clean = s["headline"].replace("\n", " ")
        # Remove "N — " prefix if present
        import re
        headline_clean = re.sub(r'^\d+\s*[—–-]\s*', '', headline_clean)
        caption_lines.append(f"{num_emoji} {headline_clean} — {s['subtitle'].lower()}")
    
    caption_lines.extend([
        "",
        "Stop doing this manually. Let AI handle it.",
        "",
        "Want to build this yourself? Link in bio 👆",
        "",
        "#aimarketing #leadgeneration #artificialintelligence #marketingautomation #digitalmarketing #aitools #growthhacking #entrepreneurship #smallbusiness #marketingtips"
    ])
    
    caption_text = "\n".join(caption_lines)
    
    # Save caption
    with open(out_dir / "caption.txt", "w") as f:
        f.write(caption_text)
    
    # Save metadata
    meta = {
        "id": topic_id,
        "title": topic_data["title"],
        "hook": slides[0]["headline"],
        "slide_count": total,
        "slides": [
            {
                "headline": s["headline"],
                "subtitle": s["subtitle"],
                "file": f"slide_{i:02d}.png"
            }
            for i, s in enumerate(slides, 1)
        ],
        "style": "illustrated_v2",
        "created_at": __import__('datetime').datetime.now().isoformat(),
        "caption": caption_text,
        "caption_file": "caption.txt"
    }
    with open(out_dir / "metadata.json", "w") as f:
        json.dump(meta, f, indent=2)
    
    print(f"\n✅ Slideshow complete: {out_dir}")
    print(f"📝 Caption saved: {out_dir / 'caption.txt'}")
    return out_dir


# ============================================================
# CONTENT: "I got 50 leads in 24 hours using only AI"
# ============================================================

LEAD_GEN_SLIDESHOW = {
    "id": "ai_lead_gen_50_leads",
    "title": "I got 50 leads in 24 hours using only AI",
    "slides": [
        {
            "headline": "I got 50 leads in 24 hours\nusing only AI",
            "subtitle": "Here's the exact system",
            "emotion": "an excited happy expression with big sparkling eyes",
            "scene": "The robot is sitting at a wooden desk surrounded by 8 floating holographic screens showing bar charts going up, email envelope icons, and social media notification bells. A glowing '50' number floats above. Small sparkle effects around. Cozy office with a plant and coffee mug on desk."
        },
        {
            "headline": "1 — AI Content Engine",
            "subtitle": "Auto-generates posts across platforms",
            "emotion": "a focused determined expression",
            "scene": "The robot is standing in front of a large conveyor belt machine. Social media post cards (Instagram, TikTok, LinkedIn icons visible on cards) are rolling off the conveyor belt. The robot is pressing a big green START button. Factory/workshop setting with gears and pipes in background."
        },
        {
            "headline": "2 — AI Lead Magnet",
            "subtitle": "Quiz or calculator captures emails",
            "emotion": "a clever scheming expression with one eyebrow raised",
            "scene": "The robot is holding a large magnet (horseshoe shape, glowing teal) that is attracting floating email envelope icons from all directions. Small human silhouettes are walking toward the magnet too. A laptop on a stand shows a quiz interface. Park or outdoor setting."
        },
        {
            "headline": "3 — Email Nurture Sequence",
            "subtitle": "AI writes personalized follow-ups",
            "emotion": "a warm caring expression, gentle smile",
            "scene": "The robot is at a post office sorting station with a conveyor belt of personalized letters/emails. Each envelope has a small heart sticker. A timeline/calendar on the wall shows Day 1, Day 3, Day 7 markers. Warm mailroom setting with wooden shelves of organized mail."
        },
        {
            "headline": "4 — Score & Convert",
            "subtitle": "AI finds your hottest leads",
            "emotion": "an intense focused expression, looking through a magnifying glass",
            "scene": "The robot is looking through a giant magnifying glass at a crowd of small lead icons. Some leads glow red/hot with fire effects, others are blue/cold. A thermometer gauge shows HOT at the top. The robot points at the hot ones. Detective/investigator setting."
        },
        {
            "headline": "5 — Runs 24/7 While You Sleep",
            "subtitle": "Set it up once, leads flow forever",
            "emotion": "a peaceful sleeping expression with closed eyes and a slight smile, wearing a sleep cap over the AI cap",
            "scene": "The robot is sleeping peacefully in a cozy armchair with a blanket. Behind it, a wall of screens and machines are all running autonomously — showing green checkmarks, emails being sent, charts going up. A moon and stars visible through a window. Clock on wall shows 3 AM. Zzz symbols floating."
        },
        {
            "headline": "Want to build this yourself?",
            "subtitle": "AI Enabled Marketer — Link in bio 👆",
            "emotion": "a welcoming excited expression, waving at the viewer with one hand",
            "scene": "The robot is standing at an open door/gateway that glows with warm golden light. The door has a sign that reads nothing (no text). Inside the doorway, silhouettes of other friendly robots are visible, representing community. The robot extends its hand inviting the viewer in. Confetti and sparkle effects. Warm welcoming atmosphere."
        }
    ]
}


if __name__ == "__main__":
    print("=" * 60)
    print("🎨 ILLUSTRATED TIKTOK CONTENT GENERATOR V2")
    print("=" * 60)
    
    result = generate_slideshow(LEAD_GEN_SLIDESHOW)
    
    print("\n" + "=" * 60)
    print("🏁 GENERATION COMPLETE")
    print(f"📂 Output: {result}")
    print(f"💰 Estimated cost: ${len(LEAD_GEN_SLIDESHOW['slides']) * 0.08:.2f}")
    print("=" * 60)
