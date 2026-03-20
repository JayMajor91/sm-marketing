#!/usr/bin/env python3
"""
Process Auditor
===============
Scans all monitored systems and collects current metrics.
Identifies gaps between current performance and targets.
"""

import json
import os
import sys
from datetime import datetime, timedelta
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


def load_json(filepath):
    """Load JSON relative to optimization-agent dir."""
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    full_path = os.path.join(base, filepath)
    if os.path.exists(full_path):
        with open(full_path, "r") as f:
            return json.load(f)
    return []


def audit_sales_pipeline():
    """Audit Ryan Serhant sales pipeline performance."""
    ryan = config.MONITORED_SYSTEMS["ryan_sales"]
    leads = load_json(ryan["leads_db"])
    outreach = load_json(ryan["outreach_log"])
    responses = load_json(ryan["responses_log"])

    if not leads:
        return {"status": "no_data", "issues": ["No leads in database"]}

    total = len(leads)
    with_email = len([l for l in leads if l.get("primary_email")])
    scored = len([l for l in leads if l.get("ai_score", 0) > 0])
    hot = len([l for l in leads if l.get("score_tier") == "🔥 HOT"])
    warm = len([l for l in leads if l.get("score_tier") == "🟡 WARM"])
    cold = len([l for l in leads if l.get("score_tier") == "🥶 COLD"])
    contacted = len([l for l in leads if l.get("status") == "contacted"])
    responded = len([l for l in leads if l.get("status") in ("responded", "hot_lead", "referral")])

    # Email metrics
    emails_sent = len([o for o in outreach if o.get("result", {}).get("sent")])
    emails_failed = len([o for o in outreach if not o.get("result", {}).get("sent") and o.get("result", {}).get("reason") != "dry_run"])
    bounced = len([o for o in outreach if "bounce" in str(o.get("result", {}).get("reason", "")).lower()])

    # Industry distribution
    industry_counts = Counter(l.get("industry", "unknown") for l in leads)
    location_counts = Counter(l.get("location", "unknown") for l in leads)

    # Time analysis
    today = datetime.now().date()
    leads_today = len([l for l in leads if l.get("discovered_at", "")[:10] == today.isoformat()])
    leads_last_7d = len([l for l in leads if l.get("discovered_at", "") and
                         (today - datetime.fromisoformat(l["discovered_at"][:19]).date()).days <= 7])

    # Email enrichment rate
    email_rate = with_email / total if total > 0 else 0

    # Outreach effectiveness
    reply_rate = responded / emails_sent if emails_sent > 0 else 0
    bounce_rate = bounced / emails_sent if emails_sent > 0 else 0

    # Score distribution
    scores = [l.get("ai_score", 0) for l in leads if l.get("ai_score", 0) > 0]
    avg_score = sum(scores) / len(scores) if scores else 0

    # Leads without follow-up (contacted > 3 days ago, no response, < 4 outreach)
    stale_leads = []
    for l in leads:
        if l.get("status") == "contacted" and l.get("outreach_count", 0) < 4:
            last = l.get("last_outreach", "")
            if last:
                try:
                    days_since = (datetime.now() - datetime.fromisoformat(last[:19])).days
                    if days_since >= 3:
                        stale_leads.append(l)
                except:
                    pass

    metrics = {
        "timestamp": datetime.now().isoformat(),
        "total_leads": total,
        "leads_with_email": with_email,
        "email_discovery_rate": round(email_rate, 3),
        "scored_leads": scored,
        "hot_leads": hot,
        "warm_leads": warm,
        "cold_leads": cold,
        "hot_pct": round(hot / total, 3) if total > 0 else 0,
        "warm_pct": round((hot + warm) / total, 3) if total > 0 else 0,
        "avg_score": round(avg_score, 1),
        "contacted": contacted,
        "responded": responded,
        "reply_rate": round(reply_rate, 3),
        "emails_sent": emails_sent,
        "emails_failed": emails_failed,
        "bounce_rate": round(bounce_rate, 3),
        "leads_today": leads_today,
        "leads_last_7d": leads_last_7d,
        "stale_leads_count": len(stale_leads),
        "industries_active": len(industry_counts),
        "locations_active": len(location_counts),
        "top_industries": dict(industry_counts.most_common(5)),
        "top_locations": dict(location_counts.most_common(5)),
        "industry_distribution": dict(industry_counts),
        "outreach_by_template": dict(Counter(o.get("template", "unknown") for o in outreach)),
    }

    # Identify issues
    issues = []
    t = config.THRESHOLDS

    if email_rate < t["min_email_discovery_rate"]:
        issues.append({
            "severity": "critical",
            "area": "email_discovery",
            "metric": "email_discovery_rate",
            "current": email_rate,
            "target": t["min_email_discovery_rate"],
            "message": f"Email discovery rate is {email_rate:.1%} — below {t['min_email_discovery_rate']:.0%} target. {total - with_email} leads have no email.",
            "suggestion": "Add secondary email discovery: try common patterns (info@, contact@, hello@) + domain-based guessing. Also try scraping LinkedIn profiles.",
        })

    if hot / total < t["min_hot_lead_pct"] if total > 0 else True:
        issues.append({
            "severity": "high",
            "area": "lead_quality",
            "metric": "hot_lead_pct",
            "current": hot / total if total > 0 else 0,
            "target": t["min_hot_lead_pct"],
            "message": f"Only {hot} HOT leads ({hot/total:.1%}) — below {t['min_hot_lead_pct']:.0%} target.",
            "suggestion": "Refine lead scoring: weight website signals higher, add employee count data, check for recent hiring activity.",
        })

    if len(stale_leads) > 5:
        issues.append({
            "severity": "medium",
            "area": "follow_up",
            "metric": "stale_leads",
            "current": len(stale_leads),
            "target": 0,
            "message": f"{len(stale_leads)} leads contacted but no follow-up sent (3+ days old).",
            "suggestion": "Run follow-up cycle immediately. These leads are going cold.",
        })

    if bounce_rate > t["max_bounce_rate"]:
        issues.append({
            "severity": "critical",
            "area": "deliverability",
            "metric": "bounce_rate",
            "current": bounce_rate,
            "target": t["max_bounce_rate"],
            "message": f"Bounce rate {bounce_rate:.1%} exceeds {t['max_bounce_rate']:.0%} limit. Sender reputation at risk.",
            "suggestion": "Tighten email verification: increase minimum verification score from 50 to 70. Remove invalid domains.",
        })

    if len(industry_counts) < t["min_industries_active"]:
        issues.append({
            "severity": "medium",
            "area": "coverage",
            "metric": "industries_active",
            "current": len(industry_counts),
            "target": t["min_industries_active"],
            "message": f"Only {len(industry_counts)} industries active — targeting {t['min_industries_active']}+.",
            "suggestion": "Expand discovery rotation to cover more industries per cycle.",
        })

    return {
        "system": "ryan_sales",
        "status": "audited",
        "metrics": metrics,
        "issues": issues,
        "issues_by_severity": {
            "critical": len([i for i in issues if i["severity"] == "critical"]),
            "high": len([i for i in issues if i["severity"] == "high"]),
            "medium": len([i for i in issues if i["severity"] == "medium"]),
            "low": len([i for i in issues if i["severity"] == "low"]),
        },
    }


def audit_all_systems():
    """Run audit across all monitored systems."""
    results = {
        "timestamp": datetime.now().isoformat(),
        "systems": {},
    }

    # Audit sales pipeline
    results["systems"]["ryan_sales"] = audit_sales_pipeline()

    # Count total issues
    total_issues = sum(
        len(s.get("issues", []))
        for s in results["systems"].values()
    )
    critical = sum(
        s.get("issues_by_severity", {}).get("critical", 0)
        for s in results["systems"].values()
    )

    results["summary"] = {
        "systems_audited": len(results["systems"]),
        "total_issues": total_issues,
        "critical_issues": critical,
        "health": "🔴 CRITICAL" if critical > 0 else "🟡 NEEDS ATTENTION" if total_issues > 3 else "🟢 HEALTHY",
    }

    return results


if __name__ == "__main__":
    results = audit_all_systems()
    print(json.dumps(results, indent=2))
