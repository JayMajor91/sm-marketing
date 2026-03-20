"""
Freelance Sniper Agent — Configuration
Finds and applies to high-value freelance gigs automatically
"""

# ─── Jay's Profile ──────────────────────────────────────────
PROFILE = {
    "name": "Jay Franks",
    "agency": "SM Marketing",
    "title": "AI Automation Specialist & Growth Strategist",
    "tagline": "I build AI systems that save businesses 20+ hours/week and cut costs by 40%",
    "website": "https://sm-marketing-tau.vercel.app",
    "calendly": "https://calendly.com/jay-smmarketing/30min",
    "email": "jay@smmarketing.xyz",
    "experience_years": 5,
    "bio": """I run SM Marketing, an AI automation agency that helps businesses implement 
AI chatbots, voice agents, workflow automation, and AI-powered outreach systems. 
We've helped businesses save 20+ hours per week and reduce operational costs by 40%. 
Our approach: identify repetitive processes, build custom AI solutions, and deliver 
measurable ROI within 30 days.""",
}

# ─── Skills to Match ────────────────────────────────────────
TARGET_SKILLS = [
    "ai automation", "ai chatbot", "chatbot development", "ai agent",
    "workflow automation", "zapier", "make.com", "n8n",
    "marketing automation", "email automation", "lead generation",
    "ai integration", "openai", "chatgpt", "claude", "llm",
    "voice ai", "voice agent", "ivr", "conversational ai",
    "python automation", "web scraping", "data extraction",
    "crm automation", "hubspot", "salesforce automation",
    "ai consulting", "ai strategy", "digital transformation",
    "content automation", "social media automation",
    "ai development", "machine learning", "nlp",
    "growth hacking", "growth marketing", "funnel building",
    "cold email", "outbound automation", "sales automation",
]

# ─── Keywords to Search ─────────────────────────────────────
SEARCH_QUERIES = [
    "AI automation", "AI chatbot", "chatbot developer",
    "workflow automation", "marketing automation",
    "AI agent builder", "OpenAI integration", "ChatGPT",
    "voice AI", "lead generation automation",
    "Python automation", "web scraping",
    "AI consulting", "digital transformation AI",
    "Zapier expert", "Make.com automation",
    "n8n automation", "sales automation",
    "cold email automation", "growth hacking",
]

# ─── Budget Filters ─────────────────────────────────────────
MIN_BUDGET = 200          # Minimum gig value ($)
PREFERRED_MIN = 500       # Preferred minimum ($)
MAX_PROPOSALS_PER_DAY = 15  # Don't spam — quality over quantity

# ─── Platform RSS/Search URLs ───────────────────────────────
PLATFORMS = {
    "upwork_rss": [
        "https://www.upwork.com/ab/feed/jobs/rss?q=AI+automation&sort=recency",
        "https://www.upwork.com/ab/feed/jobs/rss?q=chatbot+development&sort=recency",
        "https://www.upwork.com/ab/feed/jobs/rss?q=workflow+automation&sort=recency",
        "https://www.upwork.com/ab/feed/jobs/rss?q=marketing+automation&sort=recency",
        "https://www.upwork.com/ab/feed/jobs/rss?q=AI+agent&sort=recency",
        "https://www.upwork.com/ab/feed/jobs/rss?q=voice+AI&sort=recency",
        "https://www.upwork.com/ab/feed/jobs/rss?q=Python+automation&sort=recency",
        "https://www.upwork.com/ab/feed/jobs/rss?q=lead+generation+automation&sort=recency",
    ],
    "freelancer_api": "https://www.freelancer.com/api/projects/0.1/projects/active/",
    "peopleperhour": "https://www.peopleperhour.com/freelance-jobs",
}

# ─── Proposal Templates ────────────────────────────────────
PROPOSAL_TEMPLATES = {
    "chatbot": {
        "hook": "I noticed you need a {type} chatbot — I've built 15+ AI chatbots that handle customer support, booking, and lead qualification on autopilot.",
        "proof": "My last client saw a 40% reduction in support tickets within the first week of deployment.",
        "offer": "I can build your chatbot in 5-7 days, fully integrated with your existing systems, with 30 days of free support included.",
    },
    "automation": {
        "hook": "I specialize in exactly this kind of automation. I run an AI automation agency and we've built {count}+ custom workflow systems.",
        "proof": "Our clients typically save 20+ hours/week after we automate their repetitive processes — that's real money back in your pocket.",
        "offer": "I'd love to jump on a quick call to understand your workflow and give you a clear plan with timeline and pricing.",
    },
    "ai_consulting": {
        "hook": "As someone who runs an AI automation agency, I can help you navigate the AI landscape and identify the highest-ROI opportunities for your business.",
        "proof": "I've helped businesses implement AI solutions that saved them $50K+ annually in operational costs.",
        "offer": "Let's do a free 30-minute AI audit call — I'll show you exactly where AI can save you time and money.",
    },
    "lead_gen": {
        "hook": "Lead generation automation is my bread and butter. I've built systems that find, qualify, and reach prospects on autopilot.",
        "proof": "My own agency uses an AI sales agent that discovers and emails 200+ qualified prospects per day — zero manual work.",
        "offer": "I can build you a similar system tailored to your industry. Let's discuss your target market on a quick call.",
    },
    "general": {
        "hook": "Hi! I read your project description carefully and I'm confident I can deliver exactly what you need.",
        "proof": "I run SM Marketing, an AI automation agency. We specialize in building systems that save businesses time and money using AI.",
        "offer": "I'd love to discuss your project in detail. Would a quick 15-minute call work to align on requirements and timeline?",
    },
}

# ─── Scoring Weights ────────────────────────────────────────
SCORING = {
    "skill_match": 30,      # How well skills match (0-30)
    "budget_fit": 25,        # Budget in our sweet spot (0-25)
    "description_quality": 20,  # Well-described = serious client (0-20)
    "recency": 15,           # Newer = less competition (0-15)
    "client_rating": 10,     # Client history (0-10)
}

# ─── Output ─────────────────────────────────────────────────
OUTPUT_DIR = "output"
LEADS_DB = "output/gigs.json"
PROPOSALS_LOG = "output/proposals.json"
DAILY_REPORT = "output/daily_report.md"
