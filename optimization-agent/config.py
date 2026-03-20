"""
Optimization Agent Configuration
=================================
Central config for the process optimization engine.
"""

AGENT_NAME = "Mr. Toyota"
VERSION = "1.0.0"

# ─── Systems to Monitor ──────────────────────────────────────────────────
MONITORED_SYSTEMS = {
    "ryan_sales": {
        "name": "Ryan Serhant Sales Pipeline",
        "leads_db": "../sales-agent/data/leads.json",
        "outreach_log": "../sales-agent/data/outreach_log.json",
        "responses_log": "../sales-agent/data/responses.json",
        "config": "../sales-agent/config.py",
        "rotation_state": "../sales-agent/data/rotation_state.json",
    },
    "website": {
        "name": "SM Marketing Website",
        "url": "https://sm-marketing-tau.vercel.app",
        "project_dir": "../jay-agency/",
    },
    "dashboard": {
        "name": "Jarvis Command Dashboard",
        "url": "https://cortez-dashboard.vercel.app",
        "project_dir": "../cortez-dashboard/",
    },
}

# ─── Optimization Thresholds ─────────────────────────────────────────────
THRESHOLDS = {
    # Sales pipeline
    "min_email_discovery_rate": 0.30,      # At least 30% of leads should have emails
    "min_email_send_rate": 0.80,           # 80% of verified emails should send successfully
    "target_reply_rate": 0.05,             # 5% reply rate target
    "target_meeting_rate": 0.02,           # 2% meeting booking rate target
    "max_bounce_rate": 0.05,               # Under 5% bounce rate
    "min_lead_score": 35,                  # Minimum score for outreach

    # Lead quality
    "min_hot_lead_pct": 0.10,              # 10% of leads should be HOT
    "min_warm_lead_pct": 0.30,             # 30% should be WARM or higher

    # Timing
    "max_days_between_followups": 5,       # Don't wait more than 5 days
    "min_days_between_followups": 2,       # Don't follow up too fast

    # Coverage
    "min_industries_active": 10,           # At least 10 industries being prospected
    "min_locations_active": 20,            # At least 20 locations being prospected
}

# ─── Optimization Flow Templates ─────────────────────────────────────────
FLOW_PRIORITIES = [
    "critical",    # Blocking revenue — fix immediately
    "high",        # Significant impact — fix within 24h
    "medium",      # Moderate impact — fix within 1 week
    "low",         # Nice to have — backlog
]

# ─── Data Paths ──────────────────────────────────────────────────────────
OPTIMIZATION_LOG = "data/optimization_log.json"
METRICS_HISTORY = "data/metrics_history.json"
ACTIVE_FLOWS = "data/active_flows.json"
REPORTS_DIR = "reports/"
