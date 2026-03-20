# Social Media Manager 🚀

A Claude-powered AI agent that automates social media content creation and optimization across Instagram, Twitter, LinkedIn, and TikTok.

## Features

✨ **Content Generator** - Generate platform-optimized content with multiple variations  
📅 **Content Calendar** - Create weekly content calendars with strategic content mix  
🎯 **Caption Optimizer** - Optimize captions for maximum engagement  
🔍 **Hashtag Researcher** - Research and categorize hashtags for better reach  

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API Key
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### 3. Test the System
```bash
python3 social_manager.py status --check-key
```

## Usage

### Generate Content
```bash
# Generate Instagram post about AI
python3 social_manager.py generate "artificial intelligence tips" instagram post

# Generate 5 variations for LinkedIn
python3 social_manager.py generate "productivity hacks" linkedin post -v 5 -o output.json
```

### Create Content Calendar
```bash
# Generate weekly calendar for multiple platforms
python3 social_manager.py calendar "TechStartup" "AI and Technology" "tech enthusiasts" \
  -p instagram -p twitter -p linkedin \
  --posts-per-week 3 \
  -o calendar.json -m calendar.md
```

### Optimize Captions
```bash
# Optimize a caption for Instagram
python3 social_manager.py optimize "Check out our new AI tool!" instagram

# Optimize with context
python3 social_manager.py optimize "Product launch post" twitter \
  --target-audience "developers" --brand-voice "friendly and technical"
```

### Research Hashtags
```bash
# Research hashtags for AI content on Instagram
python3 social_manager.py hashtags "artificial intelligence" --topic "machine learning" --platform instagram

# Get hashtag research as JSON
python3 social_manager.py hashtags "fitness" --platform instagram -o hashtags.json
```

## System Components

### 1. Content Generator (`content_generator.py`)
- **Input**: topic, platform, content type
- **Output**: optimized content, hashtags, posting times, engagement hooks
- **Features**: Multiple variations, A/B testing ready

### 2. Content Calendar (`content_calendar.py`)
- **Input**: brand name, niche, target audience, platforms, posts per week
- **Output**: 7-day content calendar with strategic mix
- **Content Mix**: Educational (40%), Entertaining (20%), Promotional (20%), Engagement (20%)

### 3. Caption Optimizer (`caption_optimizer.py`)
- **Input**: draft caption, platform
- **Output**: optimized caption, hashtags, engagement score
- **Features**: Platform-specific optimization, emoji suggestions

### 4. Hashtag Researcher (`hashtag_researcher.py`)
- **Input**: niche, topic, platform
- **Output**: categorized hashtags (high/medium/niche/branded)
- **Platform Limits**: Instagram (30), Twitter (3), LinkedIn (5), TikTok (5)

## Platform Guidelines

### Instagram
- **Character Limit**: 2,200
- **Hashtag Limit**: 30
- **Style**: Visual storytelling, authentic, emoji-friendly
- **Optimal Times**: 8AM, 12PM, 5PM, 8PM

### Twitter
- **Character Limit**: 280
- **Hashtag Limit**: 3
- **Style**: Concise, conversational, trending-focused
- **Optimal Times**: 9AM, 12PM, 3PM, 6PM

### LinkedIn
- **Character Limit**: 3,000
- **Hashtag Limit**: 5
- **Style**: Professional, insightful, industry-focused
- **Optimal Times**: 8AM, 12PM, 5PM, 7PM

### TikTok
- **Character Limit**: 150
- **Hashtag Limit**: 5
- **Style**: Trendy, entertaining, hook-focused
- **Optimal Times**: 6AM, 10AM, 4PM, 8PM

## Example Outputs

### Content Generation
```json
{
  "topic": "AI productivity tips",
  "platform": "instagram",
  "content_type": "post",
  "variations": [
    {
      "content": "🤖 5 AI tools that'll 10x your productivity...",
      "hashtags": ["#AI", "#productivity", "#tech"],
      "hook": "Want to work smarter, not harder?",
      "best_time": "12:00",
      "engagement_tips": "Ask followers to share their favorite AI tools"
    }
  ]
}
```

### Content Calendar
```json
{
  "brand_name": "BeginnerAI",
  "niche": "AI Education",
  "total_posts": 63,
  "calendar": [
    {
      "date": "2024-03-11",
      "time": "08:00",
      "platform": "instagram",
      "content_type": "educational",
      "topic": "AI Fundamentals",
      "content": "🧠 What is Machine Learning?...",
      "hashtags": ["#AI", "#MachineLearning", "#Education"]
    }
  ]
}
```

## Advanced Usage

### Batch Operations
```bash
# Generate content for multiple topics
topics=("AI tips" "machine learning" "data science")
for topic in "${topics[@]}"; do
  python3 social_manager.py generate "$topic" instagram post -o "${topic// /_}.json"
done
```

### Custom Content Mix
Edit `content_calendar.py` to adjust the content mix ratios:
```python
self.content_mix = {
    'educational': 0.50,    # Increase educational content
    'entertaining': 0.20,
    'promotional': 0.15,    # Reduce promotional content
    'engagement': 0.15
}
```

## Configuration

### Environment Variables
```bash
OPENAI_API_KEY=your_openai_api_key_here
```

### Platform Customization
Each platform's configuration can be customized in the respective component files:
- Character limits
- Hashtag limits
- Optimal posting times
- Content style guidelines

## Troubleshooting

### Common Issues

**API Key Error**
```bash
python3 social_manager.py status --check-key
```

**Installation Issues**
```bash
pip install --upgrade -r requirements.txt
```

**Output Formatting**
Use JSON output for programmatic processing:
```bash
python3 social_manager.py generate "topic" platform post -o output.json
```

## Files Structure

```
social-media-manager/
├── content_generator.py      # Content generation engine
├── content_calendar.py       # Calendar creation
├── caption_optimizer.py      # Caption optimization
├── hashtag_researcher.py     # Hashtag research
├── social_manager.py         # Main CLI interface
├── requirements.txt          # Python dependencies
├── .env.example             # Environment template
├── README.md               # This file
└── output/                 # Generated content storage
```

## Contributing

1. Fork the repository
2. Create your feature branch
3. Add tests for new functionality
4. Submit a pull request

## License

MIT License - Feel free to use and modify for your projects!

---

*Built with ❤️ using Claude AI*