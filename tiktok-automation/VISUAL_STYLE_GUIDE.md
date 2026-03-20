# TikTok Visual Style Guide — @the.ai.marketer3

## Reference: @scratchaigolf (TikTok)
Studied 8 slides from their "7 Realizations That Will Make You Better at Golf" post.

---

## 🎯 What Makes It Work

### 1. Consistent Mascot Character
- **Same character in EVERY slide** — a golf ball-headed figure in navy polo, khakis, navy shoes
- Character shows **different emotions** per slide (happy, confused, focused, excited)
- Character is in **different poses/actions** per slide (swinging, putting, standing, holding phone)
- This creates **brand recognition** — people see 1 slide and know it's @scratchaigolf

### 2. Each Slide Is a Unique Scene (Not Just Text)
- Every slide is a **complete illustration** that tells a visual story
- The concept is **shown, not just said** — visual metaphors everywhere:
  - "Your Aim Is the Real Issue" → shows target vs misses arrows
  - "Center Contact > Speed" → shows club hitting ball with ✗ vs ✓ and stats
  - "Hero Shots Hurt You" → shows DANGER vs SAFE paths
  - "Play Your Natural Curve" → shows FADE vs DRAW arrows
- **Information density** — each slide has data, labels, arrows, comparisons

### 3. Text Layout Pattern (Consistent Across All Slides)
- **Top 20% of image:** Bold serif/display headline (numbered: "1-Your Aim Is the Real Issue")
- **Below headline:** Lighter italic subtitle/explainer ("Most misses start at setup")
- **Bottom 60-70%:** Full illustration with the mascot + visual elements
- Text is **part of the illustration**, not pasted on top

### 4. Art Style
- **Vintage/retro cartoon illustration** — textured paper background, hand-drawn feel
- **Warm muted palette:** cream background, navy, forest green, gold/yellow, red/brown accents
- **Clean lines** with subtle texture (not flat vector, not photorealistic)
- **Infographic elements** mixed in: arrows, signs, labels, stat boxes, checkmarks, X marks
- Portrait orientation (approx 3:4 ratio displayed as TikTok photo post)

### 5. Information Architecture Per Slide
| Slide Type | Purpose | Visual Elements |
|---|---|---|
| **Cover (Slide 1)** | Hook + establish character | Mascot in action pose, listicle title |
| **Content (Slides 2-7)** | One tip per slide | Numbered headline, subtitle, mascot showing concept, visual metaphors |
| **CTA (Last Slide)** | Conversion | Mascot with product, app store badges, social proof stats |

### 6. Color Coding for Concepts
- **Yellow/Gold:** Positive, target, correct path
- **Red/Brown:** Negative, wrong path, danger
- **Navy/Dark:** Stats, data boxes
- **Green checkmark / Red X:** Right vs wrong

---

## 🤖 Adapted for @the.ai.marketer3

### Our Mascot: "Marky" — The AI Marketing Bot
- **Design:** Friendly robot with a monitor/screen face, wearing a marketing cap with "AI" logo
- **Body:** Compact humanoid robot, teal/cyan accent color, professional look
- **Expressions:** Happy 😊, thinking 🤔, excited 🤩, confused 😟, victorious 💪
- **Props:** Laptop, phone, megaphone, magnifying glass, rocket, charts
- **Consistent outfit:** Same base design every slide — only expression/pose/props change

### Our Visual Metaphors (AI Marketing Niche)
| Topic | Visual Concept |
|---|---|
| Automation | Robot Marky sleeping while machines work (conveyor belt of emails/posts) |
| Lead Generation | Marky with fishing rod catching email icons from a pond |
| AI vs Manual | Split screen: tired human marketer vs energized Marky |
| Content Creation | Marky painting/creating on a canvas that shows social posts |
| Email Marketing | Marky at a mailroom with conveyor belt sorting emails |
| Analytics | Marky looking at giant dashboard with charts going up |
| Workflow Building | Marky connecting puzzle pieces / building blocks with tool logos |
| Mistakes to Avoid | Marky with danger signs, red X marks, falling into traps |
| Tools/Stack | Marky surrounded by floating tool icons like a superhero |
| CTA/Join | Marky at a door labeled "AI Enabled Marketer" welcoming viewer in |

### Our Color Palette
- **Background:** Warm cream/off-white (#F5F0E8) with subtle paper texture
- **Primary accent:** Teal/Cyan (#00B4D8) — robot color, positive elements
- **Secondary:** Navy (#1B2A4A) — headlines, data boxes
- **Positive:** Green (#2D9B3A) — checkmarks, good metrics, correct path
- **Negative:** Red/Coral (#E74C3C) — X marks, mistakes, wrong approach
- **Warm accent:** Gold/Amber (#F4A100) — highlights, stars, important callouts
- **Text:** Dark charcoal (#2C2C2C) for headlines, medium gray for subtitles

### Text Rules
- **Headlines:** Bold serif/display font, 60-80pt equivalent, top 15-20% of image
- **Subtitles:** Light italic, 36-44pt equivalent, directly below headline
- **NO text in the illustration area** — let DALL-E generate the scene clean
- **All text overlaid via Pillow** after image generation for crisp, consistent typography

---

## 🔧 Production Pipeline

### Step 1: Generate Scene (DALL-E 3)
```
Prompt template:
"A vintage retro cartoon illustration of a friendly robot mascot named Marky 
(compact robot with screen face showing [EMOTION], teal/cyan accent color, 
wearing a cap with 'AI' on it) in a scene where [SCENE DESCRIPTION]. 
The robot is [POSE/ACTION]. Include visual metaphors: [VISUAL ELEMENTS].
Background: warm cream paper texture, green/nature or office setting.
Style: vintage educational illustration, hand-drawn feel, warm muted colors.
NO TEXT in the image. Leave top 20% of image as plain cream background for text overlay.
Portrait orientation."
```

### Step 2: Overlay Text (Pillow)
- Add headline at top (bold, dark charcoal)
- Add subtitle below (italic, lighter weight)
- Add numbered prefix for content slides ("1-", "2-", etc.)
- Add @the.ai.marketer3 watermark at bottom
- Add slide indicator dots

### Step 3: Quality Check
- Character should be recognizable as same mascot across all slides
- Visual metaphor should be immediately obvious (3-second test)
- Text should be 100% readable
- Color coding should be consistent

---

## 📐 Image Specs
- **Size:** 1024x1792 (DALL-E 3) → upscale to 1080x1920 if needed
- **Format:** PNG for maximum quality
- **File size:** Aim for <3MB per slide
- **Aspect ratio:** ~9:16 (TikTok photo post)

## 💰 Cost Per Slideshow
- DALL-E 3 Standard 1024x1792: ~$0.08 per image
- 7 slides per slideshow: ~$0.56 per post
- 3 posts per day: ~$1.68/day
- Monthly: ~$50/month for daily content

---

*Reference images saved at: tiktok-automation/reference-style/*
*Last updated: March 12, 2026*
