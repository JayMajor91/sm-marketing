# 🤖 Ryan Serhant — Autonomous AI Sales Agent

**Named after the king of sales himself. Finds companies ripe for AI automation. Reaches out on autopilot. Books meetings while you sleep.**

## What It Does

This sales agent runs daily on autopilot:

1. **🔍 Discovers leads** — Scrapes Google, YellowPages, and Yelp for businesses in your target industries/locations
2. **📊 Scores them** — AI readiness score (0-100) based on website analysis, tech stack, manual processes detected
3. **📧 Sends personalized outreach** — Industry-specific emails with pain-point hooks, case studies, and CTAs
4. **📬 Handles responses** — Auto-classifies replies (interested, objection, question) and generates smart follow-ups
5. **📋 Reports daily** — Pipeline summary, top leads, outreach stats

## Quick Start

```bash
# Install dependencies
cd sales-agent
pip install -r requirements.txt

# 1. Edit config.py with your details
#    - YOUR_EMAIL, MEETING_LINK, COMPANY_NAME
#    - TARGET_INDUSTRIES & TARGET_LOCATIONS
#    - BREVO_API_KEY (free at brevo.com — 300 emails/day)

# 2. Discover leads (no emails sent)
python run_agent.py --discover-only

# 3. Preview what emails look like
python run_agent.py --preview-email

# 4. Full dry run (finds leads + generates emails, doesn't send)
python run_agent.py

# 5. GO LIVE (actually sends emails)
python run_agent.py --live
```

## Architecture

```
sales-agent/
├── run_agent.py              # Main entry point
├── config.py                 # All settings in one place
├── requirements.txt          # Python dependencies
├── modules/
│   ├── lead_finder.py        # Multi-source lead discovery
│   ├── lead_scorer.py        # AI readiness scoring (0-100)
│   ├── outreach_engine.py    # Email generation + sending
│   ├── response_handler.py   # Reply classification + auto-response
│   └── daily_runner.py       # Full pipeline orchestrator
├── data/
│   ├── leads.json            # Lead database (auto-created)
│   ├── outreach_log.json     # Email history
│   └── responses.json        # Response tracking
├── logs/
│   └── daily_report_*.md     # Daily pipeline reports
└── templates/                # Custom email templates (optional)
```

## Lead Scoring

Every lead gets scored 0-100 on **AI automation readiness**:

| Signal | Points |
|--------|--------|
| High-value industry (insurance, legal, medical) | +25 |
| Has contact forms but no chat widget | +15 |
| Manual scheduling detected on website | +8 |
| Manual processes ("call us", "email us") | +7 |
| Outdated tech stack (WordPress, Wix) | +5 |
| Email available for outreach | +10 |
| Medium company size (5-50 employees) | +15 |
| Has LinkedIn company page | +4 |

**Score tiers:**
- 🔥 **HOT** (70+) — Priority outreach, high conversion probability
- 🟡 **WARM** (45-69) — Good prospects, standard outreach
- 🔵 **COOL** (30-44) — Worth a shot, lower priority

## Email Sequences

The agent runs a 4-step outreach sequence with 3-day spacing:

1. **Cold Intro** — Personalized based on website analysis + pain points
2. **Follow-Up 1** — Case study + social proof
3. **Follow-Up 2** — Short & direct, last value pitch
4. **Breakup** — "Should I close your file?" (drives urgency)

## Email Sending (Free)

Two options, both free:

### Option A: Brevo (Recommended)
- **300 emails/day free** at [brevo.com](https://brevo.com)
- Sign up → Get API key → Add to `config.py`
- Best deliverability and tracking

### Option B: Gmail SMTP
- Use a Gmail app password
- Lower sending limits (~500/day)
- Less reliable deliverability

## Target Industries (Pre-configured)

These industries have the highest AI automation ROI:

1. 🏠 Real Estate Agencies
2. 🛡️ Insurance Agencies
3. 📊 Accounting Firms
4. ⚖️ Law Firms
5. 🦷 Dental Practices
6. 🏥 Medical Clinics
7. 📢 Marketing Agencies
8. 🛒 E-commerce Stores
9. 👥 Recruiting Agencies
10. 🚚 Logistics Companies

## Commands

```bash
# Full pipeline (dry run)
python run_agent.py

# Full pipeline (live — sends emails)
python run_agent.py --live

# Just discover leads
python run_agent.py --discover-only

# Score existing leads
python run_agent.py --score-only

# Generate pipeline report
python run_agent.py --report

# Preview email for top lead
python run_agent.py --preview-email

# Target specific industries/locations
python run_agent.py --industries "dental practices" "law firms" --locations "Miami, FL" "Austin, TX"

# Limit new leads per run
python run_agent.py --max-leads 20

# Set minimum score for outreach
python run_agent.py --min-score 50
```

## Daily Automation

To run automatically every morning, add to crontab:

```bash
# Run at 9 AM daily (dry run for review)
0 9 * * * cd /path/to/sales-agent && python run_agent.py >> logs/cron.log 2>&1

# Run at 9 AM daily (live sending)
0 9 * * * cd /path/to/sales-agent && python run_agent.py --live >> logs/cron.log 2>&1
```

Or use OpenClaw's built-in cron system for monitoring and notifications.

## Safety & Compliance

- **CAN-SPAM compliant** — Includes sender info, unsubscribe handling
- **Rate limiting** — Configurable delays between requests and emails
- **Daily caps** — Max 30 emails/day by default (configurable)
- **3-day spacing** — Between follow-up emails
- **Auto-remove** — Unsubscribe requests processed immediately
- **Breakup email** — Sequence stops after 4 touches

## Cost

**$0.** Everything runs on free tools:
- Free web scraping (requests + BeautifulSoup)
- Free email sending (Brevo 300/day or Gmail SMTP)
- Free lead scoring (Python analysis, no API calls)
- No paid databases or APIs required

---

*Ryan Serhant never sleeps. Built by the Cortez team for Jay's AI automation agency. Sell, sell, sell. 🚀*
