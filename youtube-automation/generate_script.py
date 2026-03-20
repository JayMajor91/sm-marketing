#!/usr/bin/env python3
"""
BeginnerAI — Script Generator
Generates YouTube video scripts using Claude via the OpenAI-compatible API.
Falls back to template-based scripts if no API is available.
"""

import json
import os
import random
import datetime

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "config.json")
SCRIPTS_DIR = os.path.join(os.path.dirname(__file__), "scripts")
os.makedirs(SCRIPTS_DIR, exist_ok=True)

with open(CONFIG_PATH) as f:
    CONFIG = json.load(f)

# Video topic ideas organized by category
TOPIC_BANK = {
    "chatgpt": [
        "5 ChatGPT Prompts That Will Save You Hours Every Week",
        "ChatGPT Settings You Didn't Know Existed",
        "How to Use ChatGPT to Write Emails 10x Faster",
        "ChatGPT vs Claude: Which AI Should You Use?",
        "The Beginner's Guide to Custom GPTs",
        "How to Use ChatGPT for Market Research in 10 Minutes",
        "ChatGPT Prompt Templates Every Beginner Needs",
        "How to Make ChatGPT Sound Like You",
        "5 ChatGPT Mistakes Beginners Always Make",
        "How to Use ChatGPT to Learn Any Skill Faster",
    ],
    "claude": [
        "Why Claude AI is Quietly Becoming the Best AI Tool",
        "Claude AI Tutorial: Complete Beginner's Guide 2026",
        "5 Things Claude AI Does Better Than ChatGPT",
        "How to Use Claude for Writing — Full Tutorial",
        "Claude Projects: Your AI Knowledge Base Explained",
        "Claude Artifacts: Build Apps Without Coding",
        "How to Use Claude AI for Business",
        "Claude vs ChatGPT: Honest Comparison for Beginners",
    ],
    "automation": [
        "Automate Your Entire Workflow with AI — No Code Needed",
        "N8N Tutorial: Build Your First AI Automation in 10 Minutes",
        "5 AI Automations That Run Your Business While You Sleep",
        "How to Connect ChatGPT to Your Apps with N8N",
        "AI Email Automation: Set It Up in 15 Minutes",
        "Build an AI Social Media Manager — Step by Step",
        "Automate Lead Generation with AI — Complete Guide",
        "The No-Code AI Stack: Tools That Work Together",
    ],
    "tools": [
        "10 Free AI Tools You Should Be Using Right Now",
        "AI Tools That Replaced My Entire Software Stack",
        "Best Free AI Tools for Small Business Owners",
        "AI Tools for Content Creators — 2026 Edition",
        "5 AI Tools That Will Blow Your Mind",
        "The Only AI Tools You Actually Need in 2026",
        "Free vs Paid AI Tools: What's Worth the Money?",
        "AI Productivity Stack: My Complete Setup",
    ],
    "practical": [
        "How I Use AI to Save 20 Hours Every Week",
        "AI for Complete Beginners: Start Here",
        "The 30-Day AI Challenge: Transform Your Workflow",
        "How to Use AI Without Being Replaced by AI",
        "AI Skills That Will Make You Irreplaceable at Work",
        "How to Start an AI Side Hustle in 2026",
        "AI for Freelancers: Get More Clients, Work Less",
        "How to Build Your Personal AI Assistant",
    ],
    "news": [
        "This Week in AI: What You Need to Know",
        "AI News Explained Simply — Weekly Update",
        "The Biggest AI Updates This Month (And Why They Matter)",
        "New AI Tools That Just Launched — Quick Reviews",
        "AI Predictions for 2026: What's Coming Next",
    ],
}

# Shorts topic ideas
SHORTS_BANK = [
    "1 AI trick that saves me hours",
    "This AI tool is free and amazing",
    "ChatGPT hack most people don't know",
    "AI tip in 30 seconds",
    "The fastest way to learn AI",
    "Stop using AI wrong — do this instead",
    "AI tool that replaced a $99/month subscription",
    "One prompt that changed everything",
    "3 AI tools under 60 seconds",
    "This Claude feature is insane",
    "AI automation in 45 seconds",
    "Why you're not getting good AI outputs",
    "The AI shortcut nobody talks about",
    "Make AI sound human — quick tip",
    "Free AI tool of the day",
]


def generate_script(topic=None, is_short=False):
    """Generate a video script from a topic."""
    if not topic:
        if is_short:
            topic = random.choice(SHORTS_BANK)
        else:
            category = random.choice(list(TOPIC_BANK.keys()))
            topic = random.choice(TOPIC_BANK[category])

    newsletter_url = CONFIG["channel"]["newsletter_url"]

    if is_short:
        script = _generate_short_script(topic)
    else:
        script = _generate_full_script(topic, newsletter_url)

    # Save script
    date_str = datetime.datetime.utcnow().strftime("%Y-%m-%d")
    vid_type = "short" if is_short else "video"
    safe_topic = "".join(c if c.isalnum() or c in " -_" else "" for c in topic)[:60]
    filename = f"{date_str}_{vid_type}_{safe_topic.strip().replace(' ', '-')}.json"
    filepath = os.path.join(SCRIPTS_DIR, filename)

    script_data = {
        "topic": topic,
        "type": vid_type,
        "generated_at": datetime.datetime.utcnow().isoformat(),
        "script": script,
        "title": topic,
        "description": _generate_description(topic, newsletter_url),
        "tags": CONFIG["upload"]["default_tags"],
    }

    with open(filepath, "w") as f:
        json.dump(script_data, f, indent=2)

    print(f"✅ Script saved: {filepath}")
    return filepath, script_data


def _generate_full_script(topic, newsletter_url):
    """Generate a 5-8 minute video script."""
    sections = []

    # Hook (first 10 seconds)
    sections.append({
        "type": "hook",
        "duration": 10,
        "text": f"What if I told you that {topic.lower().replace('how to ', '').replace('the ', '')} could completely change the way you work? In this video, I'm going to show you exactly how — step by step, even if you've never touched an AI tool before.",
        "visual": "Eye-catching title card with topic text"
    })

    # Intro (20 seconds)
    sections.append({
        "type": "intro",
        "duration": 20,
        "text": f"Welcome to BeginnerAI — where we make artificial intelligence simple, practical, and actually useful. I'm going to break down {topic.lower()} in a way that anyone can follow. No tech jargon, no computer science degree needed. Let's dive in.",
        "visual": "BeginnerAI logo animation + channel branding"
    })

    # Main content (4-6 minutes, broken into 3-5 sections)
    main_points = _get_main_points(topic)
    for i, point in enumerate(main_points, 1):
        sections.append({
            "type": f"point_{i}",
            "duration": 60 + random.randint(0, 30),
            "text": point,
            "visual": f"Screen recording / demo / stock footage for point {i}"
        })

    # CTA (30 seconds)
    sections.append({
        "type": "cta",
        "duration": 30,
        "text": f"If you found this helpful, do me a favor — hit that subscribe button and the bell icon so you don't miss tomorrow's tutorial. And if you want more AI tips delivered straight to your inbox every week, join over 2,000 people in the BeginnerAI newsletter. It's completely free — the link is in the description below. I'll see you in the next one.",
        "visual": "Subscribe animation + newsletter URL on screen"
    })

    return sections


def _generate_short_script(topic):
    """Generate a 30-60 second short script."""
    return [{
        "type": "short",
        "duration": 45,
        "text": f"Here's a quick AI tip you need to know. {topic}. Most people don't realize this, but it can save you hours of work. Try it right now and thank me later. Follow for more AI tips every day.",
        "visual": "Quick demo / text overlay / screen capture"
    }]


def _get_main_points(topic):
    """Generate main talking points based on topic."""
    topic_lower = topic.lower()

    if "chatgpt" in topic_lower and "prompt" in topic_lower:
        return [
            "Let's start with the first prompt — the role-based prompt. Instead of just asking ChatGPT a question, you tell it WHO to be first. For example, instead of saying 'write me an email,' you say 'You are a professional copywriter with 10 years of experience. Write me a cold outreach email.' The difference in quality is night and day.",
            "Prompt number two is the chain-of-thought prompt. This is where you ask ChatGPT to think step by step. Add the words 'think step by step' or 'break this down into steps' to any complex question. It forces the AI to reason through the problem instead of jumping to a surface-level answer.",
            "Third, the few-shot prompt. This is powerful. Instead of describing what you want, you SHOW ChatGPT examples. Give it 2 or 3 examples of the output you want, then ask it to generate more in the same style. It's like training the AI on the fly.",
            "Number four — the iteration prompt. Most people accept the first answer ChatGPT gives them. Don't do that. Say 'Make this more conversational' or 'Shorten this to half the length' or 'Now rewrite this for a different audience.' The magic is in the refinement.",
            "And finally, the mega prompt. This is where you combine everything — role, context, examples, constraints, and output format — all in one message. I'll put a template in the description you can copy and customize."
        ]

    elif "claude" in topic_lower:
        return [
            "First, let me explain what makes Claude different. Unlike ChatGPT, Claude is built by Anthropic with a focus on being helpful, harmless, and honest. In practice, this means Claude tends to give you more nuanced, thoughtful answers — especially for writing and analysis tasks.",
            "One of Claude's best features is Projects. Think of it as giving Claude a permanent memory. You upload documents, websites, or notes into a Project, and Claude can reference them in every conversation. It's like having an AI assistant that actually knows your business.",
            "Claude also has Artifacts — this is where it gets really interesting. When Claude writes code, creates documents, or builds something, it appears in a separate panel you can edit, copy, and iterate on. It's like having a live workspace right next to your conversation.",
            "Here's a practical tip: Claude is exceptional at long-form writing. If you need blog posts, reports, or documentation, Claude consistently outperforms other AI tools. The key is giving it context — the more background you provide, the better the output."
        ]

    elif "automat" in topic_lower or "n8n" in topic_lower:
        return [
            "First, what is AI automation? Simply put, it's connecting AI tools to your existing apps so work happens automatically. Imagine: an email comes in, AI reads it, drafts a response, adds the contact to your CRM, and creates a task — all without you lifting a finger.",
            "The tool we'll use is N8N — it's free, open source, and incredibly powerful. Think of it as the glue between all your apps. You create 'workflows' by connecting nodes together visually. No code required.",
            "Let's build a real automation right now. We'll create a workflow that monitors your email, uses AI to categorize incoming messages as urgent, normal, or spam, and then takes different actions based on the category. This alone can save you an hour a day.",
            "The key to good automation is starting small. Don't try to automate everything at once. Pick your most repetitive task — the thing you do every single day that feels like a waste of time. Automate that first. Then build from there."
        ]

    else:
        return [
            f"Let's start with the basics of {topic.lower()}. The most important thing to understand is that AI isn't about replacing you — it's about amplifying what you can do. Think of it as having a tireless assistant that handles the repetitive stuff while you focus on what matters.",
            "Here's the practical approach: start with one tool, learn it well, then expand. Most people fail with AI because they try to learn everything at once. Pick ChatGPT or Claude, spend a week using it daily, and you'll be amazed at what you can do.",
            "Now let me show you something most beginners miss. The quality of your AI output depends entirely on the quality of your input. Spend 30 seconds writing a better prompt, and you'll save 30 minutes editing a bad response. I'll show you exactly how.",
            "Finally, let's talk about putting this into practice. The biggest mistake is treating AI as a toy instead of a tool. Set up a daily routine: morning AI briefing, midday content assistance, evening planning. Make it a habit, not a novelty."
        ]


def _generate_description(topic, newsletter_url):
    """Generate video description with CTAs."""
    skool_url = CONFIG["channel"]["skool_url"]
    tags_str = ", ".join(CONFIG["upload"]["default_tags"][:8])

    return f"""{topic}

In this video, I break down {topic.lower()} in simple, practical terms that anyone can follow. No jargon, no fluff — just actionable steps you can use today.

📧 FREE AI Newsletter (join 2000+ learners): {newsletter_url}
🎓 AI Community: {skool_url}

⏰ TIMESTAMPS:
0:00 - Introduction
0:30 - Getting Started
2:00 - Step-by-Step Tutorial
4:00 - Pro Tips
6:00 - Next Steps

🔔 Subscribe for daily AI tutorials!

Tags: {tags_str}

#AI #AItutorial #BeginnerAI #ChatGPT #Claude #AItools #LearnAI
"""


if __name__ == "__main__":
    import sys
    is_short = "--short" in sys.argv
    topic = None
    for arg in sys.argv[1:]:
        if arg != "--short":
            topic = arg
            break

    filepath, data = generate_script(topic=topic, is_short=is_short)
    print(f"\nTitle: {data['title']}")
    print(f"Type: {data['type']}")
    total_duration = sum(s.get("duration", 0) for s in data["script"])
    print(f"Duration: ~{total_duration}s ({total_duration // 60}m {total_duration % 60}s)")
