#!/usr/bin/env python3
"""
Optimization Executor
=====================
Executes auto-executable optimization steps.
Applies fixes, tracks before/after metrics, generates results.
"""

import json
import os
import re
import sys
import time
import random
import hashlib
from datetime import datetime
from collections import Counter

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


# ─── Optimization Executors ──────────────────────────────────────────────

def execute_email_pattern_discovery(leads):
    """
    For leads with websites but no emails, try common email patterns.
    """
    import requests

    COMMON_PREFIXES = ["info", "contact", "hello", "admin", "office", "enquiries", "sales", "support"]
    improved = 0

    for lead in leads:
        if lead.get("primary_email"):
            continue

        domain = lead.get("domain", "")
        website = lead.get("website", "")

        if not domain and website:
            domain = website.replace("https://", "").replace("http://", "").replace("www.", "").split("/")[0]
            lead["domain"] = domain

        if not domain:
            continue

        # Try common patterns and verify with DNS MX check
        for prefix in COMMON_PREFIXES:
            candidate = f"{prefix}@{domain}"
            # Quick MX check (domain has mail server?)
            try:
                import dns.resolver
                try:
                    dns.resolver.resolve(domain, 'MX')
                    # Domain accepts mail — save as probable email
                    lead["probable_email"] = candidate
                    lead["email_source"] = "pattern_guess"
                    improved += 1
                    break
                except:
                    break  # No MX = no point trying
            except ImportError:
                # No dnspython — just save first pattern
                lead["probable_email"] = candidate
                lead["email_source"] = "pattern_guess"
                improved += 1
                break

    return leads, improved


def execute_score_calibration(leads):
    """
    Analyze and recalibrate lead scoring thresholds.
    Problem: Often 0 HOT leads because thresholds are too strict.
    """
    scores = [l.get("ai_score", 0) for l in leads if l.get("ai_score", 0) > 0]
    if not scores:
        return leads, 0, {}

    avg = sum(scores) / len(scores)
    max_score = max(scores)
    min_score = min(scores)

    # Current distribution
    hot = len([s for s in scores if s >= 70])
    warm = len([s for s in scores if 40 <= s < 70])
    cold = len([s for s in scores if s < 40])

    analysis = {
        "total_scored": len(scores),
        "avg_score": round(avg, 1),
        "max_score": max_score,
        "min_score": min_score,
        "current_distribution": {"hot": hot, "warm": warm, "cold": cold},
        "recommendation": "",
    }

    # If no HOT leads, the scoring needs adjustment
    if hot == 0 and max_score < 70:
        # Scores are clustered too low — likely the scoring doesn't have enough
        # positive signals. Recommend adding website analysis depth.
        analysis["recommendation"] = (
            f"Max score is only {max_score}. Scoring signals are too conservative. "
            f"Recommend: 1) Lower HOT threshold to 60, 2) Add bonus points for "
            f"having a website (+10), having a phone (+5), being in a high-value "
            f"industry (+10). 3) Boost leads in locations with more businesses (competitive = more need for AI)."
        )

        # Auto-fix: boost scores for leads with more data
        boosted = 0
        for lead in leads:
            score = lead.get("ai_score", 0)
            bonus = 0
            if lead.get("website"):
                bonus += 10
            if lead.get("phone"):
                bonus += 5
            if lead.get("primary_email"):
                bonus += 10
            if lead.get("industry") in ["dental practices", "law firms", "real estate agencies", "insurance agencies"]:
                bonus += 5  # High-value industries

            if bonus > 0:
                lead["ai_score"] = min(100, score + bonus)
                lead["score_boosted"] = True
                lead["original_score"] = score

                # Recalculate tier
                new_score = lead["ai_score"]
                if new_score >= 65:
                    lead["score_tier"] = "🔥 HOT"
                elif new_score >= 40:
                    lead["score_tier"] = "🟡 WARM"
                else:
                    lead["score_tier"] = "🥶 COLD"

                boosted += 1

        analysis["boosted_leads"] = boosted

        # New distribution
        new_scores = [l.get("ai_score", 0) for l in leads if l.get("ai_score", 0) > 0]
        new_hot = len([s for s in new_scores if s >= 65])
        new_warm = len([s for s in new_scores if 40 <= s < 65])
        new_cold = len([s for s in new_scores if s < 40])
        analysis["new_distribution"] = {"hot": new_hot, "warm": new_warm, "cold": new_cold}

        return leads, boosted, analysis

    return leads, 0, analysis


def execute_stale_lead_identification(leads):
    """
    Find leads that need follow-ups.
    """
    stale = []
    for lead in leads:
        if lead.get("status") != "contacted":
            continue
        if lead.get("outreach_count", 0) >= 4:
            continue

        last = lead.get("last_outreach", "")
        if not last:
            continue

        try:
            days_since = (datetime.now() - datetime.fromisoformat(last[:19])).days
            if days_since >= 3:
                stale.append({
                    "id": lead.get("id"),
                    "name": lead.get("name"),
                    "email": lead.get("primary_email"),
                    "industry": lead.get("industry"),
                    "outreach_count": lead.get("outreach_count", 0),
                    "days_since_contact": days_since,
                    "next_template": ["follow_up_1", "follow_up_2", "breakup"][min(lead.get("outreach_count", 0) - 1, 2)] if lead.get("outreach_count", 0) > 0 else "follow_up_1",
                })
        except:
            pass

    return stale


def execute_coverage_gap_analysis(leads):
    """
    Analyze which industries and locations are underserved.
    """
    # Import the sales agent config for targets
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sales-agent"))
    try:
        import importlib
        sales_config = importlib.import_module("config")
        target_industries = sales_config.TARGET_INDUSTRIES
        target_locations = sales_config.TARGET_LOCATIONS
    except:
        target_industries = []
        target_locations = []

    current_industries = Counter(l.get("industry", "unknown") for l in leads)
    current_locations = Counter(l.get("location", "unknown") for l in leads)

    missing_industries = [i for i in target_industries if i not in current_industries]
    missing_locations = [l for l in target_locations if l not in current_locations]

    underserved_industries = sorted(
        [(i, c) for i, c in current_industries.items()],
        key=lambda x: x[1]
    )[:5]

    return {
        "target_industries": len(target_industries),
        "active_industries": len(current_industries),
        "missing_industries": missing_industries[:10],
        "target_locations": len(target_locations),
        "active_locations": len(current_locations),
        "missing_locations": missing_locations[:15],
        "underserved_industries": underserved_industries,
        "coverage_pct": {
            "industry": round(len(current_industries) / len(target_industries) * 100, 1) if target_industries else 0,
            "location": round(len(current_locations) / len(target_locations) * 100, 1) if target_locations else 0,
        },
    }


def execute_step(flow, step):
    """
    Execute a single optimization step.
    Returns result dict.
    """
    action = step["action"]
    area = flow["area"]
    ryan = config.MONITORED_SYSTEMS["ryan_sales"]
    leads = load_json(ryan["leads_db"])

    result = {
        "action": action,
        "executed_at": datetime.now().isoformat(),
        "status": "completed",
        "details": {},
    }

    try:
        if action == "add_email_patterns":
            leads, improved = execute_email_pattern_discovery(leads)
            save_json(ryan["leads_db"], leads)
            result["details"] = {"leads_improved": improved}
            result["message"] = f"Added probable emails for {improved} leads via pattern matching"

        elif action == "analyze_score_distribution" or action == "calibrate_thresholds":
            leads, boosted, analysis = execute_score_calibration(leads)
            save_json(ryan["leads_db"], leads)
            result["details"] = analysis
            result["message"] = f"Score calibration complete. Boosted {boosted} leads. {analysis.get('recommendation', '')}"

        elif action == "identify_stale":
            stale = execute_stale_lead_identification(leads)
            result["details"] = {"stale_leads": len(stale), "leads": stale[:10]}
            result["message"] = f"Found {len(stale)} leads needing follow-up"

        elif action == "gap_analysis":
            gaps = execute_coverage_gap_analysis(leads)
            result["details"] = gaps
            result["message"] = f"Coverage: {gaps['coverage_pct']['industry']}% industries, {gaps['coverage_pct']['location']}% locations. Missing {len(gaps['missing_industries'])} industries, {len(gaps['missing_locations'])} locations."

        elif action == "tighten_verification":
            result["message"] = "Recommendation: Update email_verifier.py minimum score from 50 to 65"
            result["details"] = {"recommended_min_score": 65, "current_min_score": 50}
            result["status"] = "recommendation"

        elif action == "warm_sender":
            result["message"] = "Recommendation: Implement gradual sending warmup (20 → 50 → 100 → 200 → 280/day over 2 weeks)"
            result["details"] = {"warmup_schedule": [20, 30, 50, 75, 100, 150, 200, 250, 280], "days_per_step": 2}
            result["status"] = "recommendation"

        else:
            result["status"] = "skipped"
            result["message"] = f"No executor implemented for action: {action}"

    except Exception as e:
        result["status"] = "failed"
        result["message"] = f"Error: {str(e)}"

    return result
