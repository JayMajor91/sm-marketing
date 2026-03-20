"""
Configuration for Business Scraper
Edit these values to customize your setup.
"""

# === Your Info (used in email templates) ===
YOUR_NAME = "Jay"
YOUR_COMPANY = "Your Company"
YOUR_EMAIL = "jay@example.com"
MEETING_LINK = "https://calendly.com/your-link/30min"  # Replace with your actual meeting link

# === Scraper Settings ===
RATE_LIMIT_SECONDS = 2.5        # Delay between requests (increase if getting blocked)
MAX_RETRIES = 3                  # Retry failed requests
REQUEST_TIMEOUT = 15             # Seconds before request times out
MAX_RESULTS_DEFAULT = 50         # Default number of results to scrape

# === Email Discovery Settings ===
EMAIL_DISCOVERY_TIMEOUT = 10     # Timeout for visiting business websites
EMAIL_PAGES_TO_CHECK = [         # Pages to scan for emails on business websites
    "",                           # Homepage
    "/contact",
    "/contact-us",
    "/about",
    "/about-us",
    "/team",
    "/our-team",
    "/support",
]

# === User Agent Rotation ===
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
]

# === Ollama Settings (for AI email generation) ===
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3.2"       # Free local LLM model

# === Output Settings ===
OUTPUT_DIR = "output"
CSV_ENCODING = "utf-8-sig"      # utf-8-sig for Excel compatibility
