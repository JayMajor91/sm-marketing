# Faceless Content Generator 🎬

Automated pipeline for creating viral-style vertical videos without showing faces.

## Features

✨ **Script Generation**: OpenAI-powered compelling scripts with hook + value + CTA  
🎤 **High-Quality TTS**: Sherpa-ONNX voice synthesis  
🎥 **Stock Video Integration**: Pexels API for professional B-roll  
📝 **Viral-Style Captions**: Animated TikTok-style subtitles  
🎬 **Professional Assembly**: FFmpeg-powered video production  

## Quick Start

```bash
# Install dependencies
pip3 install -r requirements.txt

# Set OpenAI API key (required for script generation)
export OPENAI_API_KEY="your-key-here"

# Optional: Set Pexels API key for stock video (falls back to colorful backgrounds)
export PEXELS_API_KEY="your-key-here"

# Generate video from topic
python3 generator.py "5 AI tools every marketer needs in 2026"

# Use custom duration
python3 generator.py "Amazing productivity hacks" --duration 30

# Use full script instead of topic
python3 generator.py "Did you know that 90% of people don't know this secret? Here's how to boost your productivity by 300% in just 5 minutes. First, eliminate distractions..."
```

## Pipeline Overview

1. **Script Generation**: Topic → Compelling script with viral structure
2. **Voice Synthesis**: Script → Professional voiceover (Sherpa-ONNX TTS)
3. **Visual Content**: Keywords → Stock videos (Pexels) or animated backgrounds
4. **Caption Creation**: Script → Word-by-word animated subtitles
5. **Video Assembly**: Everything → Final vertical MP4 (1080x1920)

## Output

- **Format**: MP4 (1080x1920 vertical)
- **Platform Ready**: Instagram/TikTok/YouTube Shorts
- **Naming**: `topic-slug_YYYYMMDD_HHMMSS.mp4`
- **Captions**: Burned-in viral-style animated text
- **Audio**: High-quality TTS voiceover

## Technical Details

- **TTS Engine**: Sherpa-ONNX with Piper Lessac model
- **Video Processing**: FFmpeg with professional codecs
- **API Integration**: OpenAI GPT-4 + Pexels Stock Video
- **Subtitle Format**: ASS with custom viral styling
- **Color Fallback**: Professional gradient backgrounds when no stock video

## Examples

```bash
# Business content
python3 generator.py "3 mistakes killing your startup"

# Educational content  
python3 generator.py "How compound interest actually works" --duration 60

# Lifestyle content
python3 generator.py "Morning routine that changed my life"
```

## Requirements

- Python 3.7+
- FFmpeg binary
- Sherpa-ONNX TTS installation
- OpenAI API key (for script generation)
- Pexels API key (optional, for stock video)

Perfect for content creators, marketers, and social media managers who need professional faceless videos at scale!