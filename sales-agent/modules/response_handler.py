#!/usr/bin/env python3
"""
Response Handler Module
=======================
Monitors email responses, classifies intent, and generates smart replies.
Handles meeting booking, objections, and follow-up scheduling.
"""

import json
import os
import re
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


# ─── Response Classification ──────────────────────────────────────────────────

RESPONSE_PATTERNS = {
    "interested": {
        "keywords": [
            "interested", "tell me more", "sounds good", "love to chat",
            "let's talk", "schedule", "available", "yes", "sure",
            "when can we", "book", "meet", "call me", "send me more",
            "how much", "pricing", "what do you charge", "demo",
            "would like to", "open to", "curious", "learn more",
        ],
        "action": "book_meeting",
        "priority": "high",
    },
    "objection_price": {
        "keywords": [
            "too expensive", "can't afford", "budget", "cost",
            "not in our budget", "pricey", "cheaper", "discount",
        ],
        "action": "handle_price_objection",
        "priority": "medium",
    },
    "objection_timing": {
        "keywords": [
            "not right now", "maybe later", "busy", "not a good time",
            "next quarter", "next year", "check back", "revisit",
            "not ready", "too soon",
        ],
        "action": "schedule_followup",
        "priority": "medium",
    },
    "objection_no_need": {
        "keywords": [
            "not interested", "we're good", "already have", "don't need",
            "no thanks", "pass", "not for us", "we handle it",
            "have a solution", "already use",
        ],
        "action": "graceful_exit",
        "priority": "low",
    },
    "unsubscribe": {
        "keywords": [
            "unsubscribe", "remove me", "stop emailing", "spam",
            "don't contact", "take me off", "remove from list",
        ],
        "action": "remove_from_list",
        "priority": "immediate",
    },
    "question": {
        "keywords": [
            "what do you", "how does", "what's included", "examples",
            "case study", "results", "how long", "what kind",
            "explain", "more details", "specifics",
        ],
        "action": "answer_question",
        "priority": "high",
    },
    "referral": {
        "keywords": [
            "talk to", "reach out to", "contact my", "speak with",
            "my colleague", "forward this to", "refer you",
            "decision maker", "boss", "manager",
        ],
        "action": "follow_referral",
        "priority": "high",
    },
}


def classify_response(response_text):
    """Classify a response by intent."""
    text_lower = response_text.lower()

    scores = {}
    for intent, data in RESPONSE_PATTERNS.items():
        score = sum(1 for kw in data["keywords"] if kw in text_lower)
        if score > 0:
            scores[intent] = score

    if not scores:
        return {
            "intent": "unclear",
            "action": "manual_review",
            "priority": "medium",
            "confidence": 0,
        }

    best_intent = max(scores, key=scores.get)
    return {
        "intent": best_intent,
        "action": RESPONSE_PATTERNS[best_intent]["action"],
        "priority": RESPONSE_PATTERNS[best_intent]["priority"],
        "confidence": min(scores[best_intent] / 3, 1.0),
        "matched_keywords": scores[best_intent],
    }


# ─── Response Generators ──────────────────────────────────────────────────────

REPLY_TEMPLATES = {
    "book_meeting": """Hi {first_name},

Great to hear from you! I'd love to show you exactly how AI automation can help {company_name}.

Here's my calendar — pick any time that works for you:
📅 {calendar_link}

In the meantime, here's a quick look at what we'd cover:
• Your current manual workflows and biggest time sinks
• 2-3 quick-win automations we could implement this month
• Expected time and cost savings (with real numbers)

No pressure, no hard sell — just a straightforward conversation about what's possible.

Looking forward to it,
{sender_name}""",

    "handle_price_objection": """Hi {first_name},

Totally understand — budget matters, especially with a new investment.

Here's the thing: most of my {industry} clients actually SAVE money with AI automation. Here's a quick breakdown:

💰 Average monthly savings:
• 15-20 hours of staff time reclaimed
• 30-40% reduction in manual processing costs
• 2-3x faster customer response times

The investment typically pays for itself within the first month.

I'm happy to do a quick ROI analysis for {company_name} specifically — no cost, no commitment. Just a 15-minute call to crunch the numbers.

{calendar_link}

{sender_name}""",

    "schedule_followup": """Hi {first_name},

No problem at all — timing is everything.

I'll make a note to circle back with you in a few weeks. In the meantime, if anything changes or you want to explore AI automation for {company_name}, just reply to this email.

Wishing you and the team a productive few weeks!

{sender_name}""",

    "graceful_exit": """Hi {first_name},

Completely understand — thanks for letting me know.

If anything changes down the road, feel free to reach out anytime. AI automation is evolving fast, so what doesn't fit today might be a game-changer next quarter.

Wishing {company_name} continued success!

{sender_name}""",

    "answer_question": """Hi {first_name},

Great question! Here's a quick overview:

**What I do:** I build custom AI automations specifically for {industry} businesses. Think of it as giving your team a tireless digital assistant that handles the repetitive stuff — so your people can focus on what actually matters.

**Common automations for {industry}:**
• {automation_1}
• {automation_2}
• {automation_3}

**How it works:**
1. Quick discovery call (15 min) to understand your workflows
2. I identify the top 3 automation opportunities
3. Build and deploy — usually within 1-2 weeks
4. Ongoing support and optimization

Want to see it in action? Happy to walk through a live demo:
📅 {calendar_link}

{sender_name}""",

    "follow_referral": """Hi {first_name},

Thanks so much for the referral! I'll reach out to them directly.

And just so you know — I offer a referral bonus for every introduction that becomes a client. If this one works out, I'll make sure you're taken care of.

Thanks again,
{sender_name}""",

    "remove_from_list": """Hi {first_name},

Done — you've been removed from all future emails. Apologies for any inconvenience.

Wishing {company_name} all the best.

{sender_name}""",
}


def generate_reply(lead, classification):
    """Generate an appropriate reply based on response classification."""
    template_key = classification.get("action", "manual_review")
    template = REPLY_TEMPLATES.get(template_key, "")

    if not template:
        return {
            "needs_manual_review": True,
            "reason": f"No template for action: {template_key}",
            "classification": classification,
        }

    # Get industry-specific automations
    from outreach_engine import get_automations_for_industry
    automations = get_automations_for_industry(lead.get("industry", ""))

    reply = template.format(
        first_name=lead.get("contact_name", "there"),
        company_name=lead.get("name", "your company"),
        industry=lead.get("industry", "your industry"),
        calendar_link=config.MEETING_LINK,
        sender_name=config.AGENT_NAME,
        sender_company=config.COMPANY_NAME,
        automation_1=automations[0] if len(automations) > 0 else "workflow automation",
        automation_2=automations[1] if len(automations) > 1 else "customer communication",
        automation_3=automations[2] if len(automations) > 2 else "data processing",
    )

    return {
        "needs_manual_review": False,
        "reply_text": reply,
        "action": classification["action"],
        "intent": classification["intent"],
        "priority": classification["priority"],
    }


def process_response(lead, response_text):
    """Full pipeline: classify response → generate reply → log it."""
    print(f"\n📬 Processing response from: {lead.get('name', 'Unknown')}")
    print(f"   Response: {response_text[:100]}...")

    # Classify
    classification = classify_response(response_text)
    print(f"   Intent: {classification['intent']} (confidence: {classification.get('confidence', 0):.0%})")
    print(f"   Action: {classification['action']}")
    print(f"   Priority: {classification['priority']}")

    # Generate reply
    reply_data = generate_reply(lead, classification)

    if reply_data.get("needs_manual_review"):
        print(f"   ⚠️  NEEDS MANUAL REVIEW: {reply_data.get('reason', 'Unknown')}")
    else:
        print(f"   ✅ Auto-reply generated ({len(reply_data.get('reply_text', ''))} chars)")

    # Update lead status
    if classification["intent"] == "interested":
        lead["status"] = "hot_lead"
    elif classification["intent"] == "unsubscribe":
        lead["status"] = "removed"
    elif "objection" in classification["intent"]:
        lead["status"] = "objection"
    elif classification["intent"] == "referral":
        lead["status"] = "referral"
    else:
        lead["status"] = "responded"

    return {
        "lead_id": lead.get("id", ""),
        "lead_name": lead.get("name", ""),
        "response_text": response_text,
        "classification": classification,
        "reply": reply_data,
        "lead_status": lead["status"],
        "processed_at": datetime.now().isoformat(),
    }


if __name__ == "__main__":
    # Test response handling
    test_responses = [
        ("Yes, I'd love to learn more! When are you available?", "interested"),
        ("Not right now, maybe next quarter.", "objection_timing"),
        ("How much does this cost? Seems expensive.", "objection_price"),
        ("Please remove me from your list.", "unsubscribe"),
        ("What exactly do you automate? Can you give examples?", "question"),
        ("You should talk to our operations manager, Sarah.", "referral"),
    ]

    test_lead = {
        "id": "test_001",
        "name": "Test Corp",
        "industry": "insurance agencies",
        "contact_name": "John",
    }

    for response, expected in test_responses:
        result = process_response(test_lead.copy(), response)
        match = "✅" if result["classification"]["intent"] == expected else "❌"
        print(f"  {match} Expected: {expected} | Got: {result['classification']['intent']}")
        print()
