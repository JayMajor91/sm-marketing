# TikTok Automation System — "Larry Loop"

## Overview
Autonomous TikTok slideshow content system for driving AI Enabled Marketer (Skool) signups.

## Architecture
```
Content Engine → Draft Upload → Jay adds sound → Publish → Analytics → Feedback Loop
     ↑                                                          |
     └──────────────────────────────────────────────────────────┘
```

## Target
- **Account:** Jay's TikTok
- **Niche:** AI tips for marketers
- **Goal:** AI Enabled Marketer Skool community signups
- **CTA:** Link in bio → Skool signup page

## Phases
1. **Content Engine** — Generate slideshow images with text overlays + rotating hooks
2. **Draft Upload** — Browser automation to upload as drafts (NOT via API — TikTok suppresses API posts)
3. **Analytics Scraper** — Pull view counts, engagement, profile visits
4. **Optimization Loop** — Kill underperformers, double down on winners

## Human Step
Jay adds a trending sound from his phone and hits publish. Everything else is automated.

## File Structure
```
tiktok-automation/
├── modules/
│   ├── content_generator.py    # Slideshow creation with AI
│   ├── hook_rotator.py         # Hook testing & rotation logic
│   ├── draft_uploader.py       # Browser automation for TikTok uploads
│   └── analytics_scraper.py    # Performance data collection
├── output/
│   ├── slideshows/             # Generated slideshow images
│   ├── drafts/                 # Ready-to-upload content packages
│   └── analytics/              # Performance data
├── hooks/
│   └── hook_library.json       # Tested hooks database
├── templates/
│   └── slide_templates.json    # Visual templates for slideshows
└── config.json                 # System configuration
```
