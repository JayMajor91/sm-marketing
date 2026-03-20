#!/usr/bin/env python3
"""
Lead Scorer Module
==================
Scores leads 0-100 on AI automation readiness.
Higher score = more likely to need and pay for AI automation.
"""

import os
import re
import signal
import sys
import time
import random

import requests
from bs4 import BeautifulSoup


class _Timeout(Exception):
    pass


def _timeout_handler(signum, frame):
    raise _Timeout("Lead scoring timed out")

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


def get_headers():
    return {
        "User-Agent": random.choice(config.USER_AGENTS),
        "Accept": "text/html,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }


def analyze_website(url):
    """Analyze a website for AI readiness signals."""
    signals = {
        "has_contact_form": False,
        "has_scheduling": False,
        "has_chat_widget": False,
        "uses_old_tech": False,
        "has_manual_processes": False,
        "has_team_page": False,
        "estimated_size": "unknown",
        "tech_stack": [],
        "pain_points": [],
    }

    try:
        resp = requests.get(url, headers=get_headers(),
                            timeout=config.REQUEST_TIMEOUT, allow_redirects=True)
        if resp.status_code != 200:
            return signals

        text = resp.text.lower()
        soup = BeautifulSoup(resp.text, "html.parser")

        # Check for contact forms
        forms = soup.find_all("form")
        if forms:
            signals["has_contact_form"] = True
            signals["pain_points"].append("Uses web forms (could automate with AI chatbot)")

        # Check for scheduling needs
        scheduling_words = ["schedule", "appointment", "book now", "book a call",
                            "request a quote", "get estimate", "free consultation"]
        for word in scheduling_words:
            if word in text:
                signals["has_scheduling"] = True
                signals["pain_points"].append(f"Manual scheduling detected ('{word}')")
                break

        # Check for chat widgets (or lack thereof)
        chat_indicators = ["intercom", "drift", "crisp", "tawk", "livechat",
                           "zendesk", "hubspot", "freshchat"]
        has_chat = any(indicator in text for indicator in chat_indicators)
        signals["has_chat_widget"] = has_chat
        if not has_chat:
            signals["pain_points"].append("No AI chat widget — missing 24/7 customer support")

        # Check tech stack for outdated platforms
        for tech in config.AI_READINESS_SIGNALS["outdated_tech"]:
            if tech in text:
                signals["uses_old_tech"] = True
                signals["tech_stack"].append(tech)

        # Check for manual process indicators
        manual_words = ["fill out", "call us", "email us", "send us",
                        "request a callback", "leave a message", "fax",
                        "mail us", "drop by", "walk in"]
        for word in manual_words:
            if word in text:
                signals["has_manual_processes"] = True
                signals["pain_points"].append(f"Manual process: '{word}'")

        # Check for team page (indicates company size)
        team_links = soup.find_all("a", href=re.compile(r"(team|about|staff|people)", re.I))
        signals["has_team_page"] = len(team_links) > 0

        # Estimate company size from page content
        employee_patterns = [
            r'(\d+)\+?\s*(?:employees|team members|professionals|staff)',
            r'team of (\d+)',
            r'(\d+)\+?\s*(?:years? (?:of )?experience)',
        ]
        for pattern in employee_patterns:
            match = re.search(pattern, text)
            if match:
                num = int(match.group(1))
                if num < 10:
                    signals["estimated_size"] = "small"
                elif num < 50:
                    signals["estimated_size"] = "medium"
                elif num < 200:
                    signals["estimated_size"] = "large"
                else:
                    signals["estimated_size"] = "enterprise"
                break

    except Exception as e:
        pass

    return signals


def score_lead(lead):
    """
    Score a lead 0-100 based on AI automation readiness.

    Scoring breakdown:
    - Industry fit: 0-25 points
    - Website signals: 0-30 points
    - Contact availability: 0-15 points
    - Company size: 0-15 points
    - Online presence: 0-15 points
    """
    score = 0
    reasons = []

    # === Industry Fit (0-25) ===
    high_value_industries = [
        "real estate", "insurance", "accounting", "law firm",
        "dental", "medical", "recruiting", "property management",
        "financial advisor",
    ]
    medium_value_industries = [
        "marketing", "e-commerce", "logistics", "auto dealer",
        "home services", "saas",
    ]

    industry_lower = lead.get("industry", "").lower()
    if any(ind in industry_lower for ind in high_value_industries):
        score += 25
        reasons.append("High-value industry for AI automation (+25)")
    elif any(ind in industry_lower for ind in medium_value_industries):
        score += 15
        reasons.append("Medium-value industry for AI automation (+15)")
    else:
        score += 5
        reasons.append("General industry (+5)")

    # === Website Analysis (0-30) ===
    # Use cached signals if available, otherwise use fast local scoring
    # (Website scraping is too slow for batch scoring in cron runs)
    url = lead.get("url", lead.get("website", ""))
    if lead.get("_signals"):
        # Already analyzed — use cached signals
        signals = lead["_signals"]
        if signals.get("has_contact_form"):
            score += 8
            reasons.append("Has contact forms — ripe for AI chatbot (+8)")
        if signals.get("has_scheduling"):
            score += 8
            reasons.append("Manual scheduling — needs automation (+8)")
        if not signals.get("has_chat_widget"):
            score += 7
            reasons.append("No chat widget — needs 24/7 AI support (+7)")
        if signals.get("has_manual_processes"):
            score += 7
            reasons.append("Manual processes detected — automation opportunity (+7)")
        if signals.get("uses_old_tech"):
            score += 5
            reasons.append(f"Outdated tech stack: {', '.join(signals.get('tech_stack', []))} (+5)")
        lead["pain_points"] = signals.get("pain_points", [])
    elif url:
        # Has website but no cached signals — give baseline points without scraping
        score += 15
        reasons.append("Has website — likely has automation opportunities (+15)")
    else:
        score += 5  # No website at all

    # === Contact Availability (0-15) ===
    if lead.get("primary_email"):
        score += 10
        reasons.append("Email available — direct outreach possible (+10)")
    if lead.get("phone"):
        score += 3
        reasons.append("Phone available (+3)")
    if lead.get("social", {}).get("linkedin"):
        score += 2
        reasons.append("LinkedIn available (+2)")

    # === Company Size (0-15) ===
    size = lead.get("_signals", {}).get("estimated_size", "unknown")
    if size == "medium":
        score += 15
        reasons.append("Medium company — ideal AI automation target (+15)")
    elif size == "small":
        score += 10
        reasons.append("Small company — good automation fit (+10)")
    elif size == "large":
        score += 12
        reasons.append("Larger company — higher contract value (+12)")
    else:
        score += 5
        reasons.append("Unknown size (+5)")

    # === Online Presence (0-15) ===
    if lead.get("url"):
        score += 5
        reasons.append("Has website (+5)")
    if lead.get("social", {}).get("facebook"):
        score += 3
        reasons.append("Active on Facebook (+3)")
    if lead.get("social", {}).get("linkedin"):
        score += 4
        reasons.append("Has LinkedIn company page (+4)")
    if lead.get("social", {}).get("twitter"):
        score += 3
        reasons.append("Active on Twitter/X (+3)")

    # Cap at 100
    score = min(score, 100)

    lead["ai_score"] = score
    lead["score_reasons"] = reasons
    lead["score_tier"] = (
        "🔥 HOT" if score >= 70 else
        "🟡 WARM" if score >= 45 else
        "🔵 COOL"
    )

    return lead


def score_all_leads(leads, min_score=30):
    """Score all leads and return sorted by AI readiness."""
    print(f"\n📊 SCORING {len(leads)} LEADS FOR AI READINESS")
    print("=" * 60)

    scored = []
    for i, lead in enumerate(leads):
        print(f"  [{i+1}/{len(leads)}] Scoring: {lead.get('name', 'Unknown')[:40]}...", flush=True)
        try:
            # 5s timeout per lead (scoring is local-only now, should be instant)
            old_handler = signal.signal(signal.SIGALRM, _timeout_handler)
            signal.alarm(5)
            scored_lead = score_lead(lead)
            signal.alarm(0)
            signal.signal(signal.SIGALRM, old_handler)
            scored.append(scored_lead)
        except _Timeout:
            signal.alarm(0)
            print(f"    ⚠️ Timed out scoring {lead.get('name', 'Unknown')}, assigning default score", flush=True)
            lead["ai_score"] = 20
            lead["score_reasons"] = ["Scoring timed out — default score"]
            lead["score_tier"] = "🔵 COOL"
            scored.append(lead)
        except Exception as e:
            signal.alarm(0)
            print(f"    ⚠️ Error scoring: {e}", flush=True)
            lead["ai_score"] = 10
            lead["score_reasons"] = [f"Scoring error: {e}"]
            lead["score_tier"] = "🔵 COOL"
            scored.append(lead)
        # No sleep needed — scoring is now local-only (no web requests)

    # Sort by score descending
    scored.sort(key=lambda x: x["ai_score"], reverse=True)

    # Filter by minimum score
    qualified = [l for l in scored if l["ai_score"] >= min_score]

    # Print summary
    hot = len([l for l in qualified if l["score_tier"] == "🔥 HOT"])
    warm = len([l for l in qualified if l["score_tier"] == "🟡 WARM"])
    cool = len([l for l in qualified if l["score_tier"] == "🔵 COOL"])

    print(f"\n📊 SCORING COMPLETE:")
    print(f"   🔥 HOT leads (70+): {hot}")
    print(f"   🟡 WARM leads (45-69): {warm}")
    print(f"   🔵 COOL leads (30-44): {cool}")
    print(f"   ❌ Disqualified (<30): {len(scored) - len(qualified)}")
    print(f"   Total qualified: {len(qualified)}")

    return qualified


if __name__ == "__main__":
    # Test with sample lead
    test_lead = {
        "name": "Test Insurance Agency",
        "url": "https://www.example.com",
        "industry": "insurance agencies",
        "primary_email": "info@example.com",
        "phone": "(555) 123-4567",
        "social": {"linkedin": "https://linkedin.com/company/test"},
    }
    result = score_lead(test_lead)
    print(f"\nScore: {result['ai_score']}/100 ({result['score_tier']})")
    for reason in result["score_reasons"]:
        print(f"  → {reason}")
