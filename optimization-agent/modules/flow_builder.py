#!/usr/bin/env python3
"""
Optimization Flow Builder
=========================
Takes audit results and builds actionable optimization flows.
Each flow is a structured improvement plan with:
- Problem statement
- Root cause analysis
- Proposed solution
- Implementation steps
- Expected impact metrics
- Before/after tracking
"""

import json
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


def load_json(filepath):
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    full_path = os.path.join(base, filepath)
    if os.path.exists(full_path):
        with open(full_path, "r") as f:
            return json.load(f)
    return []


def save_json(filepath, data):
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    full_path = os.path.join(base, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w") as f:
        json.dump(data, f, indent=2, default=str)


# ─── Optimization Flow Blueprints ─────────────────────────────────────────

FLOW_BLUEPRINTS = {
    "email_discovery": {
        "name": "Improve Email Discovery Rate",
        "description": "Increase the percentage of discovered leads that have valid email addresses",
        "steps": [
            {
                "action": "add_email_patterns",
                "description": "Try common email patterns (info@, contact@, hello@, admin@) for leads with websites but no emails",
                "script": "optimize_email_discovery.py",
                "auto_executable": True,
            },
            {
                "action": "domain_guessing",
                "description": "For leads with a business name but no website, try common domain patterns (.com, .co.uk, .net)",
                "script": "optimize_email_discovery.py",
                "auto_executable": True,
            },
            {
                "action": "contact_page_deep_scrape",
                "description": "Deep scrape /contact, /about, /team, /staff pages for hidden email addresses",
                "script": "optimize_email_discovery.py",
                "auto_executable": True,
            },
        ],
        "expected_impact": {
            "email_discovery_rate": "+15-25%",
            "outreach_volume": "+30-50 emails/day",
        },
    },

    "lead_quality": {
        "name": "Improve Lead Scoring Accuracy",
        "description": "Refine the AI readiness scoring to better identify high-value prospects",
        "steps": [
            {
                "action": "analyze_score_distribution",
                "description": "Examine current score distribution and identify why no leads are scoring as HOT",
                "script": "optimize_lead_scoring.py",
                "auto_executable": True,
            },
            {
                "action": "calibrate_thresholds",
                "description": "Adjust scoring thresholds based on actual response data",
                "script": "optimize_lead_scoring.py",
                "auto_executable": True,
            },
            {
                "action": "add_signals",
                "description": "Add new scoring signals: social media presence, review count, employee growth",
                "script": "optimize_lead_scoring.py",
                "auto_executable": False,
            },
        ],
        "expected_impact": {
            "hot_lead_pct": "+10-20%",
            "reply_rate": "+2-5%",
        },
    },

    "follow_up": {
        "name": "Activate Follow-Up Sequences",
        "description": "Ensure leads who don't respond get timely follow-ups",
        "steps": [
            {
                "action": "identify_stale",
                "description": "Find all leads contacted 3+ days ago without response and with fewer than 4 outreach attempts",
                "script": "optimize_followups.py",
                "auto_executable": True,
            },
            {
                "action": "queue_followups",
                "description": "Queue follow-up emails (follow_up_1, follow_up_2, breakup) for stale leads",
                "script": "optimize_followups.py",
                "auto_executable": True,
            },
            {
                "action": "optimize_timing",
                "description": "Analyze best send times based on industry and timezone for maximum open rates",
                "script": "optimize_followups.py",
                "auto_executable": False,
            },
        ],
        "expected_impact": {
            "reply_rate": "+3-8%",
            "meeting_rate": "+1-3%",
        },
    },

    "deliverability": {
        "name": "Improve Email Deliverability",
        "description": "Reduce bounce rate and improve inbox placement",
        "steps": [
            {
                "action": "tighten_verification",
                "description": "Increase minimum email verification score from 50 to 65",
                "script": "optimize_deliverability.py",
                "auto_executable": True,
            },
            {
                "action": "remove_bad_domains",
                "description": "Identify and blacklist domains with repeated bounces",
                "script": "optimize_deliverability.py",
                "auto_executable": True,
            },
            {
                "action": "warm_sender",
                "description": "Implement sending warmup: start with 20 emails/day, increase by 10 every 3 days",
                "script": "optimize_deliverability.py",
                "auto_executable": True,
            },
        ],
        "expected_impact": {
            "bounce_rate": "-50%",
            "inbox_placement": "+20%",
        },
    },

    "coverage": {
        "name": "Expand Industry & Geographic Coverage",
        "description": "Ensure all configured industries and locations are being actively prospected",
        "steps": [
            {
                "action": "gap_analysis",
                "description": "Compare configured targets vs actual coverage in lead database",
                "script": "optimize_coverage.py",
                "auto_executable": True,
            },
            {
                "action": "rebalance_rotation",
                "description": "Adjust rotation to prioritize underserved industries/locations",
                "script": "optimize_coverage.py",
                "auto_executable": True,
            },
        ],
        "expected_impact": {
            "industries_active": "+5-10",
            "locations_active": "+20-30",
            "lead_diversity": "Higher",
        },
    },

    "conversion": {
        "name": "Improve Email-to-Reply Conversion",
        "description": "A/B test subject lines, optimize send times, improve personalization",
        "steps": [
            {
                "action": "subject_line_analysis",
                "description": "Track which subject lines get opens/replies, identify top performers",
                "script": "optimize_conversion.py",
                "auto_executable": True,
            },
            {
                "action": "personalization_depth",
                "description": "Add deeper personalization: recent news, tech stack details, competitor mentions",
                "script": "optimize_conversion.py",
                "auto_executable": False,
            },
            {
                "action": "timezone_send",
                "description": "Send emails during recipient's business hours (9-11 AM local time)",
                "script": "optimize_conversion.py",
                "auto_executable": True,
            },
        ],
        "expected_impact": {
            "open_rate": "+10-20%",
            "reply_rate": "+3-5%",
        },
    },
}


def build_flows_from_audit(audit_results):
    """
    Takes audit results, matches issues to flow blueprints,
    creates actionable optimization flows.
    """
    flows = []
    existing_flows = load_json(config.ACTIVE_FLOWS)
    # Skip areas that already have ANY flow (active or completed) to prevent duplicates
    existing_areas = {f.get("area") for f in existing_flows}

    for system_key, system_data in audit_results.get("systems", {}).items():
        issues = system_data.get("issues", [])

        for issue in issues:
            area = issue.get("area")

            # Skip if already have an active flow for this area
            if area in existing_areas:
                continue

            blueprint = FLOW_BLUEPRINTS.get(area)
            if not blueprint:
                continue

            flow = {
                "id": f"flow_{area}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                "area": area,
                "system": system_key,
                "name": blueprint["name"],
                "description": blueprint["description"],
                "priority": issue["severity"],
                "created_at": datetime.now().isoformat(),
                "status": "pending",
                "trigger_issue": issue,
                "steps": blueprint["steps"],
                "expected_impact": blueprint["expected_impact"],
                "before_metrics": {
                    issue["metric"]: issue["current"],
                },
                "after_metrics": {},
                "progress": 0,
                "completed_steps": [],
            }

            flows.append(flow)

    return flows


def get_executable_flows():
    """Get flows that can be auto-executed."""
    flows = load_json(config.ACTIVE_FLOWS)
    executable = []

    for flow in flows:
        if flow.get("status") in ("pending", "in_progress"):
            # Find next unexecuted auto-executable step
            completed = set(flow.get("completed_steps", []))
            for step in flow["steps"]:
                if step["action"] not in completed and step.get("auto_executable"):
                    executable.append({
                        "flow": flow,
                        "next_step": step,
                    })
                    break

    return executable


def save_flows(flows):
    """Save optimization flows."""
    existing = load_json(config.ACTIVE_FLOWS)
    existing_ids = {f["id"] for f in existing}

    for flow in flows:
        if flow["id"] not in existing_ids:
            existing.append(flow)
        else:
            # Update existing
            for i, ef in enumerate(existing):
                if ef["id"] == flow["id"]:
                    existing[i] = flow
                    break

    save_json(config.ACTIVE_FLOWS, existing)
    return existing


if __name__ == "__main__":
    from auditor import audit_all_systems
    results = audit_all_systems()
    flows = build_flows_from_audit(results)
    print(f"\nBuilt {len(flows)} optimization flows:")
    for f in flows:
        print(f"  [{f['priority'].upper()}] {f['name']} — {f['description']}")
        for step in f['steps']:
            auto = "🤖" if step.get("auto_executable") else "👤"
            print(f"    {auto} {step['action']}: {step['description']}")
