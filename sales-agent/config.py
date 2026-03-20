"""
Sales Agent Configuration
========================
Edit these values to customize your autonomous sales agent.
"""

# === Your Business Info ===
AGENT_NAME = "Ryan Serhant"               # Sales agent persona name
AGENT_CODENAME = "Ryan Serhant"           # Internal codename
COMPANY_NAME = "SM Marketing"
COMPANY_DESCRIPTION = "We help businesses automate workflows, cut costs, and scale with custom AI automation solutions — chatbots, voice agents, workflow automation, and full AI transformation"
YOUR_EMAIL = "jay@smmarketing.xyz"
MEETING_LINK = "https://calendly.com/jay-smmarketing/30min"
LINKEDIN_PROFILE = "https://linkedin.com/in/jarrod-frankel"
WEBSITE = "https://sm-marketing-tau.vercel.app"

# === Target Market ===
TARGET_INDUSTRIES = [
    "real estate agencies",
    "insurance agencies",
    "accounting firms",
    "law firms",
    "dental practices",
    "medical clinics",
    "marketing agencies",
    "e-commerce stores",
    "recruiting agencies",
    "logistics companies",
    "property management",
    "financial advisors",
    "auto dealerships",
    "home services companies",
    "SaaS startups",
]

TARGET_LOCATIONS = [
    # ─── UK ─────────────────────────────────────────────
    "London, UK",
    "Manchester, UK",
    "Birmingham, UK",
    "Leeds, UK",
    "Bristol, UK",
    "Edinburgh, UK",
    "Glasgow, UK",
    "Liverpool, UK",
    "Sheffield, UK",
    "Cardiff, UK",
    # ─── US — Secondary Markets ─────────────────────────
    "Savannah, GA",
    "Augusta, GA",
    "Athens, GA",
    "Charleston, SC",
    "Greenville, SC",
    "Charlotte, NC",
    "Raleigh, NC",
    "Asheville, NC",
    "Billings, MT",
    "Bozeman, MT",
    "Missoula, MT",
    "Knoxville, TN",
    "Chattanooga, TN",
    "Boise, ID",
    "Lexington, KY",
    "Richmond, VA",
    "Roanoke, VA",
    "Birmingham, AL",
    "Huntsville, AL",
    "Tulsa, OK",
    "Little Rock, AR",
    "Des Moines, IA",
    "Sioux Falls, SD",
    "Fargo, ND",
    "Burlington, VT",
    # ─── US — Major Metros ──────────────────────────────
    "Miami, FL",
    "Houston, TX",
    "Austin, TX",
    "Atlanta, GA",
    "Nashville, TN",
    "Denver, CO",
    "Phoenix, AZ",
    "San Diego, CA",
    "Portland, OR",
    "Seattle, WA",
    "Minneapolis, MN",
    "Tampa, FL",
    "Dallas, TX",
    "Chicago, IL",
    "Boston, MA",
    # ─── Canada ─────────────────────────────────────────
    "Toronto, Canada",
    "Vancouver, Canada",
    "Calgary, Canada",
    "Montreal, Canada",
    "Ottawa, Canada",
    # ─── Europe ─────────────────────────────────────────
    "Dublin, Ireland",
    "Amsterdam, Netherlands",
    "Berlin, Germany",
    "Munich, Germany",
    "Frankfurt, Germany",
    "Paris, France",
    "Lyon, France",
    "Zurich, Switzerland",
    "Geneva, Switzerland",
    "Stockholm, Sweden",
    "Copenhagen, Denmark",
    "Oslo, Norway",
    "Helsinki, Finland",
    "Vienna, Austria",
    "Brussels, Belgium",
    "Lisbon, Portugal",
    "Madrid, Spain",
    "Barcelona, Spain",
    "Milan, Italy",
    "Rome, Italy",
    "Warsaw, Poland",
    "Prague, Czech Republic",
    # ─── Australia & New Zealand ────────────────────────
    "Sydney, Australia",
    "Melbourne, Australia",
    "Brisbane, Australia",
    "Perth, Australia",
    "Auckland, New Zealand",
    # ─── Middle East & Africa ───────────────────────────
    "Dubai, UAE",
    "Abu Dhabi, UAE",
    "Riyadh, Saudi Arabia",
    "Tel Aviv, Israel",
    "Johannesburg, South Africa",
    "Cape Town, South Africa",
    "Nairobi, Kenya",
    # ─── Asia-Pacific ───────────────────────────────────
    "Singapore, Singapore",
    "Hong Kong, China",
    "Tokyo, Japan",
    "Seoul, South Korea",
    "Bangalore, India",
    "Mumbai, India",
    "New Delhi, India",
    "Manila, Philippines",
    "Bangkok, Thailand",
    "Kuala Lumpur, Malaysia",
    "Jakarta, Indonesia",
    # ─── Latin America ──────────────────────────────────
    "Mexico City, Mexico",
    "Sao Paulo, Brazil",
    "Buenos Aires, Argentina",
    "Bogota, Colombia",
    "Santiago, Chile",
    "Lima, Peru",
]

# === AI Readiness Scoring Signals ===
# Companies get scored 0-100 on how likely they need AI automation
AI_READINESS_SIGNALS = {
    # Positive signals (company likely needs AI)
    "hiring_keywords": [
        "data entry", "manual process", "administrative",
        "repetitive tasks", "customer service", "scheduling",
        "invoicing", "bookkeeping", "lead management",
        "CRM", "spreadsheet", "follow-up",
    ],
    # Website signals that indicate manual processes
    "website_pain_signals": [
        "contact form", "request a quote", "get in touch",
        "call us", "schedule appointment", "book now",
        "free consultation", "request demo",
    ],
    # Tech stack signals (outdated = opportunity)
    "outdated_tech": [
        "wordpress", "wix", "squarespace", "godaddy",
        "joomla", "drupal",
    ],
    # Size signals (sweet spot: 5-200 employees)
    "ideal_employee_range": (5, 200),
}

# === Scraping Settings ===
RATE_LIMIT_SECONDS = 3.0
MAX_RETRIES = 3
REQUEST_TIMEOUT = 15
MAX_LEADS_PER_RUN = 50
DAILY_OUTREACH_LIMIT = 295      # Max emails per day (Brevo free = 300/day, keep 5 buffer)

# Ramp complete — Jay confirmed 300/day is the permanent standard (Feb 17, 2026)
# Using 295 to keep 5 buffer for transactional emails on Brevo free tier

def get_daily_limit():
    """Get today's email limit. Ramp complete — always 295."""
    return DAILY_OUTREACH_LIMIT

# === Email Settings ===
SMTP_HOST = ""                   # e.g., smtp.gmail.com
SMTP_PORT = 587
SMTP_USER = ""                   # Your email
SMTP_PASS = ""                   # App password (not regular password)
FROM_NAME = "Jay Frankel"
FROM_EMAIL = "jay@smmarketing.xyz"

# === Brevo (Free Email API - 300/day free) ===
BREVO_API_KEY = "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"
USE_BREVO = True                 # Set True to use Brevo instead of SMTP

# === Service Packages ===
SERVICE_PACKAGES = [
    {"name": "AI Chatbots & Support", "price": "$2,500", "desc": "24/7 AI-powered customer support that handles inquiries, books appointments, and qualifies leads"},
    {"name": "Voice AI Agents", "price": "$5,000", "desc": "AI agents that make and receive phone calls with natural, human-like conversation"},
    {"name": "Workflow Automation", "price": "$3,000", "desc": "Eliminate manual data entry, email sorting, and repetitive tasks — connect your tools, let AI handle the rest"},
    {"name": "AI Outreach Engine", "price": "$4,000", "desc": "Autonomous prospecting that finds leads, crafts personalized emails, and books meetings"},
    {"name": "Data & Insights", "price": "$3,500", "desc": "Turn documents, reports, and unstructured data into actionable insights"},
    {"name": "Full AI Transformation", "price": "$15,000", "desc": "End-to-end AI overhaul — audit, identify opportunities, and build a custom AI agent suite"},
]

# === Schedule ===
RUN_HOUR = 9                    # Hour to run daily (24h format)
RUN_MINUTE = 0
TIMEZONE = "Europe/Lisbon"

# === File Paths ===
LEADS_DB = "data/leads.json"
OUTREACH_LOG = "data/outreach_log.json"
RESPONSES_LOG = "data/responses.json"
DAILY_REPORT = "logs/daily_report_{date}.md"

# === User Agent Rotation ===
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
]
