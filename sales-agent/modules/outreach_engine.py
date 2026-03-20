#!/usr/bin/env python3
"""
Outreach Engine Module
======================
Generates personalized AI outreach emails based on lead intelligence.
Handles email sending via Brevo (free tier: 300/day) or SMTP.
"""

import json
import os
import re
import sys
import time
import random
import smtplib
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

import requests

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from modules.email_templates import (
    get_industry_template,
    match_industry,
    INDUSTRY_TEMPLATES,
    BREAKUP_TEMPLATE,
)


# ─── GENERIC FALLBACK TEMPLATES ───────────────────────────────────────────────
# Only used when no industry-specific template matches

TEMPLATES = {
    "cold_intro": {
        "subject_lines": [
            "Quick question for {company_name}",
            "Idea for {company_name}",
            "{company_name} + AI automation",
            "Saving {industry} businesses 15+ hrs/week",
            "AI for {company_name}?",
        ],
        "body": """Hi there,

I help {industry} businesses automate the repetitive stuff — things like {specific_automations}.

Would it make sense to chat for 10 minutes about what this could look like for {company_name}?

Either way, no pressure.

{sender_name}
{sender_company}
{calendar_link}""",
    },

    "follow_up_1": {
        "subject_lines": [
            "Re: Quick question for {company_name}",
            "Bumping this — {company_name}",
            "Following up",
        ],
        "body": """Hi there,

Just floating this back up — I help {industry} businesses save 15-20 hours/week with AI automation.

If you're curious what that looks like for {company_name}, happy to show you in 10 minutes.

{calendar_link}

{sender_name}""",
    },

    "follow_up_2": {
        "subject_lines": [
            "Last note — {company_name}",
            "One more thought",
            "Closing the loop",
        ],
        "body": """Hi there,

Last note from me — if {company_name} ever needs help automating {pain_point}, we're here.

No hard feelings if the timing's off. Just reply whenever.

{sender_name}
{sender_company}""",
    },

    "breakup": {
        "subject_lines": [
            "Closing your file — {company_name}",
            "Should I close this out?",
        ],
        "body": """Hi there,

I've reached out a few times and haven't heard back — totally understand.

I'll close your file for now. If you ever want to explore AI automation for {company_name}, just reply to this email.

All the best,
{sender_name}""",
    },

    "killer_offer": {
        "subject_lines": [
            "Free AI audit for {company_name}",
            "{company_name} — 30-day guarantee on this",
            "AI for {industry} businesses (limited spots)",
        ],
        "body": """Hi there,

We build custom AI automation for {industry} businesses — chatbots, voice agents, workflow automation.

We're offering a free AI audit for a few businesses this month. We'll map out exactly where AI could save {company_name} time and money — no strings attached.

If you don't see at least 15 hrs/week saved within 30 days of working together, full refund.

Interested? Just reply "yes" and I'll send over details.

{sender_name}
{sender_company}
🔗 {website_link}""",
    },
}


# ─── Industry-Specific Automation Examples (fallback) ──────────────────────────

INDUSTRY_AUTOMATIONS = {
    "real estate": [
        "automated lead follow-up and nurture sequences",
        "AI chatbot for property inquiries 24/7",
        "automatic listing description generation",
        "CRM data entry automation",
        "appointment scheduling automation",
    ],
    "insurance": [
        "automated policy renewal reminders",
        "AI-powered claims processing",
        "lead qualification chatbot",
        "document extraction and processing",
        "customer onboarding automation",
    ],
    "accounting": [
        "automated invoice processing and data entry",
        "AI-powered receipt categorization",
        "client communication automation",
        "report generation automation",
        "tax document preparation workflows",
    ],
    "law firm": [
        "automated client intake and screening",
        "document review and summarization",
        "AI-powered legal research assistance",
        "billing and time tracking automation",
        "appointment scheduling and reminders",
    ],
    "dental": [
        "automated patient appointment reminders",
        "AI chatbot for scheduling and FAQs",
        "patient form processing automation",
        "insurance verification automation",
        "follow-up care sequence automation",
    ],
    "medical": [
        "patient intake form automation",
        "appointment scheduling and reminders",
        "AI triage chatbot for patient inquiries",
        "medical record data extraction",
        "billing and claims processing",
    ],
    "marketing": [
        "content creation and scheduling automation",
        "AI-powered analytics and reporting",
        "social media management automation",
        "lead scoring and qualification",
        "client reporting automation",
    ],
    "recruiting": [
        "resume screening and shortlisting",
        "automated candidate communication",
        "interview scheduling automation",
        "job posting distribution automation",
        "candidate pipeline management",
    ],
    "default": [
        "customer inquiry response automation",
        "data entry and processing automation",
        "appointment scheduling and reminders",
        "email follow-up sequences",
        "report generation and distribution",
    ],
}

CASE_STUDIES = [
    "A {industry} company reduced their admin workload by 60% — their team now focuses on revenue-generating work instead of data entry.",
    "We helped a {industry} business automate their entire lead follow-up process. They went from losing 40% of leads to converting 3x more — all on autopilot.",
    "One {industry} client was spending 4 hours/day on manual scheduling. Now it runs itself with AI, and they've booked 35% more appointments.",
    "A {industry} firm automated their client onboarding — went from a 45-minute manual process to 5 minutes. Clients love the experience.",
    "We set up AI customer support for a {industry} business. They now handle 80% of inquiries automatically, 24/7, without hiring anyone.",
]

PS_LINES = [
    "No lock-in contracts — if it doesn't save you time in 30 days, you pay nothing.",
    "I only work with {industry} businesses, so the solutions are already tailored to your exact workflows.",
    "Happy to send over a quick case study if you'd prefer to see results first.",
    "We just helped another {location} {industry} company save $4K/month — happy to share how.",
    "This isn't theoretical — my clients typically see ROI within the first 2 weeks.",
]


def get_automations_for_industry(industry):
    """Get relevant automation examples for an industry."""
    industry_lower = industry.lower()
    for key, automations in INDUSTRY_AUTOMATIONS.items():
        if key in industry_lower:
            return automations
    return INDUSTRY_AUTOMATIONS["default"]


def extract_first_name(company_name):
    """Try to extract a reasonable first name or use Owner/Team."""
    # For now, use a generic professional greeting
    return ""


def generate_personalized_hook(lead):
    """Generate a personalized opening hook based on lead data."""
    hooks = []

    # Pain point based hooks
    pain_points = lead.get("pain_points", [])
    if pain_points:
        hook = pain_points[0].split("(")[0].strip().lower()
        hooks.append(f"you're still using {hook}")

    # Website based hooks
    signals = lead.get("_signals", {})
    if signals.get("has_contact_form") and not signals.get("has_chat_widget"):
        hooks.append("you have a great website but no AI-powered chat to capture leads 24/7")
    if signals.get("has_scheduling"):
        hooks.append("you're handling scheduling manually — which is a huge time sink")
    if signals.get("uses_old_tech"):
        hooks.append(f"your site is built on {signals['tech_stack'][0]} — there's a lot of easy AI wins there")

    # Fallback hooks
    if not hooks:
        hooks = [
            f"you're doing great work in the {lead.get('industry', 'local')} space",
            f"your {lead.get('industry', '')} business caught my eye",
            f"I've been helping {lead.get('industry', '')} businesses in {lead.get('location', 'your area')} grow with AI",
        ]

    return random.choice(hooks)


def generate_email(lead, template_key="cold_intro"):
    """
    Generate a personalized email for a lead.
    Uses industry-specific templates when available, falls back to generic.
    """
    industry = lead.get("industry", "your industry")

    # ─── TRY INDUSTRY-SPECIFIC TEMPLATE FIRST ─────────────────
    industry_match = get_industry_template(industry, template_key)

    if industry_match and template_key != "breakup":
        # Use industry-specific template
        template = industry_match["template"]
        case_studies = industry_match["case_studies"]
        ps_lines = industry_match["ps_lines"]
        automations = industry_match["automations"]
        matched = industry_match["matched_industry"]
        print(f"     🎯 Using industry template: {matched}")
    elif template_key == "breakup":
        # Breakup is universal
        template = BREAKUP_TEMPLATE if 'BREAKUP_TEMPLATE' in dir() else TEMPLATES.get("breakup", TEMPLATES["cold_intro"])
        case_studies = CASE_STUDIES
        ps_lines = PS_LINES
        automations = get_automations_for_industry(industry)
        matched = None
        print(f"     📝 Using breakup template (universal)")
    else:
        # Fall back to generic templates
        template = TEMPLATES.get(template_key, TEMPLATES["cold_intro"])
        case_studies = CASE_STUDIES
        ps_lines = PS_LINES
        automations = get_automations_for_industry(industry)
        matched = None
        print(f"     📝 Using generic template (no industry match for '{industry}')")

    # Build personalization data
    data = {
        "first_name": extract_first_name(lead.get("name", "")),
        "company_name": lead.get("name", "your company"),
        "industry": industry,
        "location": lead.get("location", "your area"),
        "personalized_hook": generate_personalized_hook(lead),
        "specific_automations": ", ".join(random.sample(automations, min(3, len(automations)))),
        "pain_point": lead.get("pain_points", ["manual processes"])[0] if lead.get("pain_points") else "repetitive manual tasks",
        "case_study": random.choice(case_studies).format(industry=industry) if case_studies else "",
        "calendar_link": f"📅 Book a quick chat: {config.MEETING_LINK}",
        "website_link": config.WEBSITE,
        "sender_name": config.FROM_NAME,
        "sender_company": config.COMPANY_NAME,
        "ps_line": random.choice(ps_lines).format(
            industry=industry,
            location=lead.get("location", "your area"),
            company_name=lead.get("name", "your company"),
        ) if ps_lines else "",
    }

    # Generate subject and body
    subject = random.choice(template["subject_lines"]).format(**data)
    body = template["body"].format(**data)

    # Clean up empty first_name artifacts in subject/body
    # e.g. "there, saw your..." or ", saw your..." → "Hey, saw your..."
    subject = re.sub(r'^,\s*', 'Hey, ', subject)
    subject = re.sub(r'^there,\s*', 'Hey, ', subject, flags=re.IGNORECASE)
    body = body.replace("Hi ,\n", "Hi there,\n").replace("Hi \n", "Hi there,\n")

    # Ensure website link is in every email
    if config.WEBSITE and config.WEBSITE not in body:
        # Insert landing page link before the sign-off
        body = body.rstrip()
        body += f"\n\n🌐 See how we help businesses like yours: {config.WEBSITE}"

    # Ensure offer page link is in killer_offer emails
    OFFER_PAGE_URL = "https://sm-marketing-tau.vercel.app/offer"
    if template_key == "killer_offer" and OFFER_PAGE_URL not in body:
        body = body.rstrip()
        body += f"\n\n🔥 See the full offer: {OFFER_PAGE_URL}"

    return {
        "to": lead.get("primary_email", ""),
        "subject": subject,
        "body": body,
        "template_used": f"{matched or 'generic'}_{template_key}",
        "lead_id": lead.get("id", ""),
        "generated_at": datetime.now().isoformat(),
    }


def send_via_brevo(email_data):
    """Send email via Brevo free API (300 emails/day free)."""
    if not config.BREVO_API_KEY:
        print("  ⚠️  Brevo API key not configured. Email saved but not sent.")
        return {"sent": False, "reason": "no_api_key", "saved": True}

    url = "https://api.brevo.com/v3/smtp/email"
    headers = {
        "accept": "application/json",
        "api-key": config.BREVO_API_KEY,
        "content-type": "application/json",
    }

    payload = {
        "sender": {"name": config.FROM_NAME, "email": config.FROM_EMAIL or config.SMTP_USER},
        "to": [{"email": email_data["to"]}],
        "subject": email_data["subject"],
        "textContent": email_data["body"],
    }

    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=30)
        if resp.status_code in (200, 201):
            print(f"  ✅ Email sent to {email_data['to']}")
            return {"sent": True, "message_id": resp.json().get("messageId", "")}
        else:
            print(f"  ❌ Brevo error: {resp.status_code} - {resp.text}")
            return {"sent": False, "reason": f"api_error_{resp.status_code}"}
    except Exception as e:
        print(f"  ❌ Send error: {e}")
        return {"sent": False, "reason": str(e)}


def send_via_smtp(email_data):
    """Send email via SMTP (Gmail, Outlook, etc)."""
    if not config.SMTP_HOST or not config.SMTP_USER:
        print("  ⚠️  SMTP not configured. Email saved but not sent.")
        return {"sent": False, "reason": "no_smtp_config", "saved": True}

    try:
        msg = MIMEMultipart("alternative")
        msg["From"] = f"{config.FROM_NAME} <{config.FROM_EMAIL or config.SMTP_USER}>"
        msg["To"] = email_data["to"]
        msg["Subject"] = email_data["subject"]
        msg.attach(MIMEText(email_data["body"], "plain"))

        with smtplib.SMTP(config.SMTP_HOST, config.SMTP_PORT) as server:
            server.starttls()
            server.login(config.SMTP_USER, config.SMTP_PASS)
            server.send_message(msg)

        print(f"  ✅ Email sent to {email_data['to']}")
        return {"sent": True}
    except Exception as e:
        print(f"  ❌ SMTP error: {e}")
        return {"sent": False, "reason": str(e)}


def send_email(email_data):
    """Send email via configured method."""
    if config.USE_BREVO:
        return send_via_brevo(email_data)
    else:
        return send_via_smtp(email_data)


def _flush_outreach_to_disk(new_results):
    """Incrementally append outreach results to the log file on disk.
    This ensures sent emails are recorded even if the process is killed by timeout."""
    log_path = config.OUTREACH_LOG
    try:
        existing = []
        if os.path.exists(log_path):
            with open(log_path, "r") as f:
                existing = json.load(f)
        existing.extend(new_results)
        with open(log_path, "w") as f:
            json.dump(existing, f, indent=2)
    except Exception as e:
        print(f"  ⚠️ Failed to flush outreach log: {e}")


def run_outreach(leads, dry_run=True, skip_verification=False, max_time_seconds=300):
    """
    Run outreach campaign on scored leads.
    dry_run=True: generates emails but doesn't send (for review)
    dry_run=False: actually sends emails
    skip_verification=True: skip email verification (not recommended)
    max_time_seconds: hard time limit to prevent timeout kills (default 5 min)
    """
    import time as _time
    from modules.email_verifier import verify_email

    _outreach_start = _time.time()

    print(f"\n📨 OUTREACH ENGINE: Processing {len(leads)} leads")
    print(f"   Mode: {'DRY RUN (preview only)' if dry_run else '🔴 LIVE SENDING'}")
    print(f"   Email verification: {'DISABLED ⚠️' if skip_verification else 'ENABLED ✅'}")
    print(f"   Daily limit: {config.DAILY_OUTREACH_LIMIT}")
    print(f"   Time limit: {max_time_seconds}s")
    print("=" * 60)

    outreach_results = []
    sent_count = 0
    verified_count = 0
    rejected_count = 0
    _sent_emails_this_run = set()  # Within-run dedup to prevent double-sends

    # === Build authoritative send history from outreach log ===
    # This is the SOURCE OF TRUTH — lead objects may be stale across cron runs
    from collections import defaultdict
    _outreach_log_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "outreach_log.json")
    _log_email_counts = defaultdict(int)
    _log_email_last_ts = {}
    try:
        with open(_outreach_log_path) as _lf:
            _prior_log = json.load(_lf)
        for _entry in _prior_log:
            if not _entry.get("result", {}).get("sent"):
                continue
            _e = (_entry.get("email_to") or "").strip().lower()
            if _e:
                _log_email_counts[_e] += 1
                _ts = _entry.get("timestamp", "")
                if _ts > _log_email_last_ts.get(_e, ""):
                    _log_email_last_ts[_e] = _ts
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    MAX_EMAILS_PER_CONTACT = 3
    COOLDOWN_HOURS = 72

    for lead in leads:
        # Time guard — stop before parent timeout kills us
        elapsed = _time.time() - _outreach_start
        if elapsed > max_time_seconds:
            print(f"\n⏱️  Time limit reached ({int(elapsed)}s / {max_time_seconds}s). Remaining leads queued for next run.")
            break

        if sent_count >= config.DAILY_OUTREACH_LIMIT:
            print(f"\n⚠️  Daily limit reached ({config.DAILY_OUTREACH_LIMIT}). Remaining leads queued for tomorrow.")
            break

        if not lead.get("primary_email"):
            # NEVER use guessed/probable emails (info@, contact@, etc.)
            # Jay directive Feb 17: guessed emails destroy domain reputation
            print(f"  ⏭️  Skipping {lead.get('name', 'Unknown')[:40]}: no confirmed email")
            continue

        # Sanitize email: URL-decode, strip whitespace, remove invalid chars
        import urllib.parse as _urlparse
        _raw_email = lead["primary_email"]
        _clean_email = _urlparse.unquote(_raw_email).strip()
        if _clean_email != _raw_email:
            print(f"  🧹 Sanitized email: '{_raw_email}' → '{_clean_email}'")
            lead["primary_email"] = _clean_email

        # Within-run dedup — prevent sending to same email twice in one batch
        _email_lower = lead["primary_email"].strip().lower()
        if _email_lower in _sent_emails_this_run:
            print(f"  ⏭️  Skipping {lead.get('name', 'Unknown')[:40]}: already emailed this run ({_email_lower})")
            continue

        # === HARD CAP + COOLDOWN from outreach log (source of truth) ===
        _actual_sends = _log_email_counts.get(_email_lower, 0)
        if _actual_sends >= MAX_EMAILS_PER_CONTACT:
            print(f"  ⏭️  Skipping {lead.get('name', 'Unknown')[:40]}: maxed out ({_actual_sends} emails sent, cap={MAX_EMAILS_PER_CONTACT})")
            rejected_count += 1
            continue
        _last_ts = _log_email_last_ts.get(_email_lower, "")
        if _last_ts:
            try:
                from datetime import datetime as _dt
                _hours_ago = (_dt.now() - _dt.fromisoformat(_last_ts)).total_seconds() / 3600
                if _hours_ago < COOLDOWN_HOURS:
                    print(f"  ⏭️  Skipping {lead.get('name', 'Unknown')[:40]}: cooldown ({_hours_ago:.1f}h < {COOLDOWN_HOURS}h)")
                    rejected_count += 1
                    continue
            except ValueError:
                pass

        # ─── EMAIL VERIFICATION GATE ─────────────────────────────
        if not skip_verification:
            email_addr = lead.get("primary_email", "")
            print(f"\n  🔍 Verifying: {email_addr}")
            # Dry run: skip slow SMTP handshake, just check syntax + DNS/MX
            # Live run: full SMTP verification for deliverability
            v_result = verify_email(email_addr, skip_smtp=dry_run)
            lead["email_verification"] = v_result

            if v_result["status"] == "invalid":
                print(f"     ❌ REJECTED — {v_result['reason']}")
                lead["email_rejected"] = True
                lead["email_reject_reason"] = v_result.get("reason", "invalid")
                rejected_count += 1
                continue
            elif v_result["status"] == "disposable":
                print(f"     🗑️ REJECTED — disposable email")
                lead["email_rejected"] = True
                lead["email_reject_reason"] = "disposable"
                rejected_count += 1
                continue
            elif v_result["status"] == "risky" and v_result["score"] < 50:
                print(f"     ⚠️ REJECTED — too risky (score: {v_result['score']})")
                lead["email_rejected"] = True
                lead["email_reject_reason"] = f"risky (score: {v_result['score']})"
                rejected_count += 1
                continue
            else:
                status_icon = "✅" if v_result["status"] == "valid" else "⚠️"
                print(f"     {status_icon} PASSED — {v_result['status']} (score: {v_result['score']})")
                verified_count += 1

        # Determine which template based on ACTUAL send count from log (not stale lead obj)
        outreach_count = _log_email_counts.get(_email_lower, 0)
        if outreach_count == 0:
            template = "cold_intro"
        elif outreach_count == 1:
            template = "follow_up_1"
        elif outreach_count == 2:
            template = "follow_up_2"
        else:
            print(f"  ⏭️  Skipping {lead.get('name', 'Unknown')}: max outreach reached ({outreach_count} sends in log)")
            continue

        # Generate personalized email
        email = generate_email(lead, template)

        print(f"\n  📧 Lead: {lead.get('name', 'Unknown')[:40]}")
        print(f"     Score: {lead.get('ai_score', 0)}/100 ({lead.get('score_tier', 'N/A')})")
        print(f"     To: {email['to']}")
        print(f"     Subject: {email['subject']}")
        print(f"     Template: {template}")

        if dry_run:
            print(f"     Status: 📋 PREVIEW (not sent)")
            result = {"sent": False, "reason": "dry_run"}
        else:
            result = send_email(email)
            if result.get("sent"):
                sent_count += 1
                _sent_emails_this_run.add(_email_lower)

        entry = {
            "lead_id": lead.get("id", ""),
            "lead_name": lead.get("name", ""),
            "email_to": email["to"],
            "subject": email["subject"],
            "template": template,
            "result": result,
            "timestamp": datetime.now().isoformat(),
        }
        outreach_results.append(entry)

        # 💾 Flush to disk immediately after each send — protects against timeout kills
        if not dry_run and result.get("sent"):
            _flush_outreach_to_disk([entry])

        # Update lead status
        lead["outreach_count"] = outreach_count + 1
        lead["last_outreach"] = datetime.now().isoformat()
        lead["status"] = "contacted"

        time.sleep(random.uniform(5, 15))  # Human-like sending intervals

    print(f"\n📊 OUTREACH SUMMARY:")
    print(f"   Processed: {len(outreach_results) + rejected_count}")
    if not skip_verification:
        print(f"   ✅ Emails verified: {verified_count}")
        print(f"   ❌ Emails rejected: {rejected_count}")
    print(f"   Sent: {sent_count}")
    print(f"   Previewed: {len(outreach_results) - sent_count}")

    return outreach_results


if __name__ == "__main__":
    # Test email generation
    test_lead = {
        "id": "test_001",
        "name": "ABC Insurance Group",
        "url": "https://example.com",
        "industry": "insurance agencies",
        "location": "Miami, FL",
        "primary_email": "test@example.com",
        "pain_points": ["Manual scheduling detected ('book a call')"],
        "ai_score": 75,
        "score_tier": "🔥 HOT",
        "outreach_count": 0,
        "_signals": {"has_contact_form": True, "has_chat_widget": False},
    }

    email = generate_email(test_lead, "cold_intro")
    print(f"Subject: {email['subject']}")
    print(f"\n{email['body']}")
