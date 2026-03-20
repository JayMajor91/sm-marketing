#!/usr/bin/env python3
"""
TikTok Slideshow Content Generator
Generates slideshow images with text overlays for TikTok posts.
Uses PIL/Pillow for image creation — no paid APIs needed for the base version.
Can optionally use OpenAI for AI-generated background images.
"""

import json
import os
import random
import textwrap
from datetime import datetime
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("Installing Pillow...")
    os.system("pip install Pillow")
    from PIL import Image, ImageDraw, ImageFont

# Paths
BASE_DIR = Path(__file__).parent.parent
CONFIG_PATH = BASE_DIR / "config.json"
HOOKS_PATH = BASE_DIR / "hooks" / "hook_library.json"
OUTPUT_DIR = BASE_DIR / "output" / "slideshows"
DRAFTS_DIR = BASE_DIR / "output" / "drafts"

# Ensure output dirs exist
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
DRAFTS_DIR.mkdir(parents=True, exist_ok=True)


def load_config():
    with open(CONFIG_PATH) as f:
        return json.load(f)


def load_hooks():
    with open(HOOKS_PATH) as f:
        return json.load(f)


def save_hooks(hooks_data):
    with open(HOOKS_PATH, "w") as f:
        json.dump(hooks_data, f, indent=2)


def get_font(size):
    """Get a font, falling back to default if custom fonts aren't available."""
    font_paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
    ]
    for path in font_paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def select_hook(hooks_data):
    """Select a hook using rotation logic — mix proven and new hooks."""
    active_hooks = [h for h in hooks_data["hooks"] if h["status"] == "active"]
    
    if not active_hooks:
        return None
    
    # Prioritize least-used hooks for even rotation
    active_hooks.sort(key=lambda h: h["uses"])
    
    # Weight toward less-used hooks but allow some randomness
    weights = [max(1, 10 - h["uses"]) for h in active_hooks]
    selected = random.choices(active_hooks, weights=weights, k=1)[0]
    
    return selected


def generate_slide(text, slide_num, total_slides, config, is_hook=False, is_cta=False):
    """Generate a single slide image with text overlay."""
    width = config["content"]["image_size"]["width"]
    height = config["content"]["image_size"]["height"]
    colors = config["content"]["colors"]
    
    # Create image with gradient-like background
    bg_color = random.choice(colors["backgrounds"])
    img = Image.new("RGB", (width, height), bg_color)
    draw = ImageDraw.Draw(img)
    
    # Add subtle design elements
    # Top accent bar
    accent_color = colors["text_accent"]
    draw.rectangle([(0, 0), (width, 8)], fill=accent_color)
    
    # Bottom accent bar  
    draw.rectangle([(0, height - 8), (width, height)], fill=accent_color)
    
    # Slide indicator dots at bottom
    dot_y = height - 120
    dot_spacing = 30
    total_width = (total_slides - 1) * dot_spacing
    start_x = (width - total_width) // 2
    
    for i in range(total_slides):
        dot_x = start_x + i * dot_spacing
        dot_color = accent_color if i == slide_num else "#555555"
        dot_size = 8 if i == slide_num else 6
        draw.ellipse(
            [(dot_x - dot_size, dot_y - dot_size), (dot_x + dot_size, dot_y + dot_size)],
            fill=dot_color,
        )
    
    # Text rendering
    if is_hook:
        font_size = config["content"]["font_sizes"]["headline"]
        text_color = colors["text_primary"]
    elif is_cta:
        font_size = config["content"]["font_sizes"]["cta"]
        text_color = colors["cta_color"]
    else:
        font_size = config["content"]["font_sizes"]["body"]
        text_color = colors["text_primary"]
    
    font = get_font(font_size)
    
    # Word wrap — use shorter lines for headlines to prevent clipping
    if is_hook:
        max_chars = 22
    elif is_cta:
        max_chars = 24
    else:
        max_chars = config["content"]["max_text_per_slide"]
    wrapped = textwrap.fill(text, width=max_chars)
    lines = wrapped.split("\n")
    
    # Calculate text position (centered)
    line_height = font_size + 10
    total_text_height = len(lines) * line_height
    y_start = (height - total_text_height) // 2 - 50  # Slightly above center
    
    for i, line in enumerate(lines):
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]
        x = (width - text_width) // 2
        y = y_start + i * line_height
        
        # Text shadow for readability
        draw.text((x + 3, y + 3), line, fill="#000000", font=font)
        draw.text((x, y), line, fill=text_color, font=font)
    
    # Add branding watermark
    brand_font = get_font(28)
    brand_text = "@the.ai.marketer3"
    bbox = draw.textbbox((0, 0), brand_text, font=brand_font)
    brand_width = bbox[2] - bbox[0]
    draw.text(
        ((width - brand_width) // 2, height - 80),
        brand_text,
        fill="#666666",
        font=brand_font,
    )
    
    return img


# Content topics for AI marketing niche
CONTENT_TOPICS = [
    {
        "title": "5 AI Tools That Replace a Marketing Team",
        "slides": [
            "5 AI Tools That Replace a Marketing Team",
            "1. ChatGPT → Content Writer\nGenerate blog posts, emails, and ad copy in minutes",
            "2. Midjourney → Graphic Designer\nCreate stunning visuals without Photoshop",
            "3. Eleven Labs → Voice Actor\nProfessional voiceovers for ads and videos",
            "4. Zapier + AI → Marketing Ops\nAutomate workflows that used to need a full team",
            "5. Claude → Strategy Consultant\nGet marketing strategy advice 24/7",
            "Want the full AI marketing playbook?\n\nJoin AI Enabled Marketer\n(Link in bio 👆)",
        ],
    },
    {
        "title": "The 3-Step AI Content System",
        "slides": [
            "How I Create 30 Days of Content in 1 Hour",
            "Step 1: Feed AI Your Brand Voice\nGive it 5 examples of your best content",
            "Step 2: Generate a Month of Ideas\nAsk for 30 post ideas with hooks and CTAs",
            "Step 3: Batch Create Everything\nImages, captions, hashtags — all at once",
            "Result:\n30 posts ready to schedule\n< 1 hour of work\n$0 spent",
            "I teach the exact system inside AI Enabled Marketer\n\nLink in bio 👆",
        ],
    },
    {
        "title": "ChatGPT Prompts Marketers Need",
        "slides": [
            "Stop Using ChatGPT Like This\n(Do This Instead)",
            "❌ \"Write me a blog post\"\n✅ \"Act as a conversion copywriter. Write a 800-word blog post targeting [audience] about [topic]. Use the PAS framework.\"",
            "❌ \"Give me ad copy\"\n✅ \"Write 5 Facebook ad variations for [product]. Include a hook, social proof, and urgency CTA. Max 125 characters.\"",
            "❌ \"Create a marketing plan\"\n✅ \"Build a 90-day marketing plan for a [business type] with $500/month budget. Focus on organic growth channels.\"",
            "The difference?\nContext + Constraints = Quality Output",
            "Get 50+ proven prompts for marketers\n\nJoin AI Enabled Marketer\nLink in bio 👆",
        ],
    },
    {
        "title": "Why AI Won't Replace Marketers",
        "slides": [
            "Unpopular Opinion:\nAI Won't Replace Marketers",
            "But marketers who USE AI\nwill replace those who don't",
            "AI can:\n✅ Write copy faster\n✅ Analyze data instantly\n✅ Generate creative ideas\n✅ Automate repetitive tasks",
            "AI can't:\n❌ Understand your customer deeply\n❌ Build genuine relationships\n❌ Make strategic decisions\n❌ Replace human creativity",
            "The winning formula:\nHuman Strategy + AI Execution\n= Unstoppable Marketing",
            "Learn how to combine both\n\nAI Enabled Marketer\nLink in bio 👆",
        ],
    },
    {
        "title": "I Automated My Email Marketing",
        "slides": [
            "I Automated My Entire Email Marketing With AI",
            "Before:\n• 4 hours writing weekly newsletter\n• Manually segmenting lists\n• Guessing subject lines\n• Copy-pasting everywhere",
            "After:\n• AI writes drafts in 10 minutes\n• Auto-segments by behavior\n• AI tests 10 subject lines\n• One-click automation flows",
            "Results:\n📈 Open rate: 18% → 34%\n📈 Click rate: 2% → 8%\n📈 Time saved: 15 hrs/week",
            "The tools I used:\n1. Claude for copy\n2. N8N for automation\n3. AI scoring for segments",
            "Full tutorial inside\nAI Enabled Marketer\nLink in bio 👆",
        ],
    },
    {
        "title": "AI Marketing Mistakes to Avoid",
        "slides": [
            "The #1 Mistake Marketers Make With AI",
            "They use AI to create MORE content\ninstead of BETTER content",
            "Quality > Quantity\n\nOne viral post > 100 mediocre posts\nOne perfect email > 30 generic blasts",
            "The right approach:\n\n1. Use AI to research deeply\n2. Use AI to draft variations\n3. Use YOUR judgment to pick the best\n4. Use AI to optimize what works",
            "AI is your assistant,\nnot your replacement",
            "Learn the right way to use AI\n\nAI Enabled Marketer\nLink in bio 👆",
        ],
    },
    {
        "title": "Free AI Stack for Marketers",
        "slides": [
            "The $0 AI Marketing Stack\n(That Actually Works)",
            "📝 Content: ChatGPT Free\nWrite posts, emails, and scripts",
            "🎨 Design: Canva AI + Leonardo\nCreate pro graphics for free",
            "📊 Analytics: Google Analytics + AI\nLet AI explain your data",
            "🤖 Automation: N8N (self-hosted)\nConnect everything for free",
            "Total cost: $0/month\nTotal value: Thousands saved",
            "Get the full setup guide\n\nAI Enabled Marketer\nLink in bio 👆",
        ],
    },
    {
        "title": "AI Lead Generation System",
        "slides": [
            "This AI System Gets Me 50 Leads Per Day",
            "Step 1: AI Content Engine\nAuto-generates posts across platforms",
            "Step 2: Lead Magnet\nAI-powered quiz or calculator captures emails",
            "Step 3: Email Nurture\nAI writes personalized follow-up sequences",
            "Step 4: Score & Convert\nAI identifies hottest leads for outreach",
            "Running 24/7 while I sleep 💤",
            "Build your own AI lead machine\n\nAI Enabled Marketer\nLink in bio 👆",
        ],
    },
]


def generate_slideshow(topic_index=None, custom_hook=None):
    """Generate a complete slideshow (set of slide images) for a TikTok post."""
    config = load_config()
    hooks_data = load_hooks()
    
    # Select topic
    if topic_index is not None:
        topic = CONTENT_TOPICS[topic_index % len(CONTENT_TOPICS)]
    else:
        topic = random.choice(CONTENT_TOPICS)
    
    # Select or use custom hook
    if custom_hook:
        hook_text = custom_hook
        hook_obj = None
    else:
        hook_obj = select_hook(hooks_data)
        hook_text = hook_obj["template"] if hook_obj else topic["slides"][0]
    
    # Generate slides
    slides = topic["slides"].copy()
    slides[0] = hook_text  # Replace first slide with selected hook
    
    total_slides = len(slides)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    slideshow_dir = OUTPUT_DIR / f"slideshow_{timestamp}"
    slideshow_dir.mkdir(parents=True, exist_ok=True)
    
    images = []
    for i, slide_text in enumerate(slides):
        is_hook = i == 0
        is_cta = i == total_slides - 1
        
        img = generate_slide(slide_text, i, total_slides, config, is_hook=is_hook, is_cta=is_cta)
        
        img_path = slideshow_dir / f"slide_{i + 1:02d}.png"
        img.save(img_path, "PNG", quality=95)
        images.append(str(img_path))
    
    # Update hook usage
    if hook_obj:
        for h in hooks_data["hooks"]:
            if h["id"] == hook_obj["id"]:
                h["uses"] += 1
                break
        save_hooks(hooks_data)
    
    # Create draft metadata
    draft_meta = {
        "id": timestamp,
        "created_at": datetime.now().isoformat(),
        "topic": topic["title"],
        "hook": hook_text,
        "hook_id": hook_obj["id"] if hook_obj else None,
        "hook_category": hook_obj["category"] if hook_obj else "custom",
        "num_slides": total_slides,
        "slide_texts": slides,
        "image_paths": images,
        "status": "ready",
        "uploaded": False,
        "published": False,
        "analytics": None,
    }
    
    meta_path = slideshow_dir / "metadata.json"
    with open(meta_path, "w") as f:
        json.dump(draft_meta, f, indent=2)
    
    return draft_meta


def generate_batch(batch_size=5):
    """Generate a batch of slideshows for uploading."""
    results = []
    used_topics = set()
    
    for _ in range(batch_size):
        # Pick a topic we haven't used in this batch
        available = [
            i for i in range(len(CONTENT_TOPICS)) if i not in used_topics
        ]
        if not available:
            available = list(range(len(CONTENT_TOPICS)))
            used_topics.clear()
        
        topic_idx = random.choice(available)
        used_topics.add(topic_idx)
        
        result = generate_slideshow(topic_index=topic_idx)
        results.append(result)
        print(f"✅ Generated: {result['topic']} (Hook: {result['hook'][:50]}...)")
    
    # Save batch manifest
    batch_manifest = {
        "batch_id": datetime.now().strftime("%Y%m%d_%H%M%S"),
        "created_at": datetime.now().isoformat(),
        "count": len(results),
        "slideshows": [
            {
                "id": r["id"],
                "topic": r["topic"],
                "hook": r["hook"],
                "slides": r["num_slides"],
            }
            for r in results
        ],
    }
    
    manifest_path = DRAFTS_DIR / f"batch_{batch_manifest['batch_id']}.json"
    with open(manifest_path, "w") as f:
        json.dump(batch_manifest, f, indent=2)
    
    print(f"\n📦 Batch complete: {len(results)} slideshows generated")
    print(f"📁 Manifest: {manifest_path}")
    
    return results


if __name__ == "__main__":
    print("🎬 TikTok Content Generator — AI Enabled Marketer")
    print("=" * 50)
    
    # Generate a batch of 5 slideshows
    batch = generate_batch(5)
    
    print(f"\n🎯 Generated {len(batch)} slideshows ready for upload")
    for item in batch:
        print(f"  📸 {item['topic']} ({item['num_slides']} slides)")
