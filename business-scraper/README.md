# 🏢 Business Scraper - Free Outbound Email Marketing Tool

A Python-based system for finding businesses and generating personalized outreach emails. **100% free tools — no paid APIs required.**

## Features

- 🔍 **Google Maps Scraping** — Find businesses by industry + location
- 📧 **Email Discovery** — Extract emails from business websites
- 📞 **Contact Extraction** — Business name, email, phone, website
- ✉️ **AI Email Templates** — Generate personalized outreach emails (uses free Ollama or template engine)
- 📊 **CSV Export** — Ready to import into any email tool (Mailchimp, Lemlist, etc.)
- 🔗 **Meeting Link Placeholder** — Auto-inserted into all templates

## Quick Start

### 1. Install Dependencies

```bash
cd business-scraper
pip install -r requirements.txt
```

### 2. Run the Scraper

```bash
# Scrape dentists in Austin, TX
python scraper.py --query "dentists" --location "Austin, TX" --max-results 50

# Scrape restaurants in Miami
python scraper.py --query "restaurants" --location "Miami, FL" --max-results 100

# Scrape with email discovery (slower, but finds emails)
python scraper.py --query "plumbers" --location "Denver, CO" --max-results 30 --find-emails
```

### 3. Generate Email Templates

```bash
# Generate emails from scraped CSV
python email_generator.py --input output/dentists_austin_tx.csv --template cold-outreach

# Use AI-powered generation (requires Ollama running locally — free!)
python email_generator.py --input output/dentists_austin_tx.csv --ai --your-name "Jay" --your-company "Acme Solutions"

# Set your meeting link
python email_generator.py --input output/dentists_austin_tx.csv --template cold-outreach \
  --meeting-link "https://calendly.com/jay/30min" \
  --your-name "Jay" --your-company "Acme Solutions"
```

### 4. Output

All results saved to the `output/` directory:
- `{query}_{location}.csv` — Raw scraped data
- `{query}_{location}_emails.csv` — Data with generated email templates

## Project Structure

```
business-scraper/
├── README.md              # This file
├── requirements.txt       # Python dependencies
├── scraper.py            # Main scraping engine
├── email_generator.py    # Email template generator
├── email_discoverer.py   # Website email extraction
├── config.py             # Configuration settings
├── templates/            # Email templates
│   ├── cold_outreach.txt
│   ├── follow_up.txt
│   └── value_prop.txt
└── output/               # Generated CSVs (auto-created)
```

## How It Works

### Scraping Approach
1. **Google Maps Search** — Uses Google Maps search URLs with requests + BeautifulSoup
2. **Alternative: Google Search scraping** — Falls back to Google search results for business listings
3. **Website Crawling** — Visits business websites to extract emails from contact pages
4. **Rate Limiting** — Built-in delays to avoid blocks (configurable)

### Email Discovery
- Scans business websites for `mailto:` links
- Checks common pages: /contact, /about, /team
- Regex pattern matching for email addresses
- Validates email format before saving

### Email Generation
- **Template Mode** — Pre-built templates with variable substitution
- **AI Mode** — Uses Ollama (free, local LLM) for personalized emails
- **Variables:** business name, owner name, industry, location, your info, meeting link

## Configuration

Edit `config.py` to customize:

```python
MEETING_LINK = "https://calendly.com/your-link"
YOUR_NAME = "Your Name"
YOUR_COMPANY = "Your Company"
RATE_LIMIT_SECONDS = 2  # Delay between requests
MAX_RETRIES = 3
```

## Email Templates

Three built-in templates in `templates/`:

1. **cold_outreach.txt** — Initial contact, value proposition + meeting link
2. **follow_up.txt** — Follow-up after no response
3. **value_prop.txt** — Lead with specific value/stats

Customize or add your own! Use `{business_name}`, `{industry}`, `{location}`, `{your_name}`, `{your_company}`, `{meeting_link}` as placeholders.

## Tips for Best Results

1. **Be specific with queries** — "pediatric dentist" > "dentist"
2. **Use --find-emails** for higher quality leads (but slower)
3. **Respect rate limits** — Don't hammer Google; increase delays if getting blocked
4. **Verify emails** — Use a free tool like Hunter.io's verifier before sending
5. **CAN-SPAM compliance** — Always include opt-out in your actual emails

## Legal Notice

⚠️ **Use responsibly.** This tool is for legitimate business outreach. Comply with:
- CAN-SPAM Act (US)
- GDPR (EU) 
- Local anti-spam laws
- Google's Terms of Service

The author is not responsible for misuse. Always include an unsubscribe option in your emails.

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Getting blocked by Google | Increase `RATE_LIMIT_SECONDS` in config.py |
| No emails found | Try `--find-emails` flag; not all businesses list emails publicly |
| Ollama not working | Install from ollama.ai, run `ollama pull llama3.2` |
| Empty results | Try different query terms or broader location |
