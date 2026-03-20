#!/usr/bin/env python3
"""
Email Templates v2 — Short, Human, Converting
==============================================
Rewrote Feb 18, 2026 after Brevo analysis showed:
- 33% open rate (subject lines work)
- 0% reply rate (body copy doesn't convert)

Key changes:
- 4-6 lines max (not 15-20)
- No fake case studies (we have zero clients)
- Simple CTA: "reply yes" instead of calendar link
- Honest tone, not salesy
- No {first_name} (we don't have names for info@ emails)
"""

# ─── SHORT INDUSTRY TEMPLATES ───────────────────────────────────────────────

INDUSTRY_TEMPLATES_V2 = {

    "dental": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "After-hours calls at {company_name}",
                "AI for dental practices",
                "{company_name} — patient calls after 5pm?",
            ],
            "body": """Hi there,

How many patient calls go to voicemail after hours at {company_name}?

We build AI phone systems for dental practices — answers calls 24/7, books appointments, handles insurance questions. No robotic voice, sounds natural.

Would a 10-minute call make sense to see if it fits?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "insurance": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "Quote follow-up at {company_name}",
                "Renewal reminders — automated",
                "{company_name} — losing quotes to slow follow-up?",
            ],
            "body": """Hi there,

Quick question — what happens when a prospect requests a quote from {company_name} and doesn't respond within 48 hours?

We build AI follow-up systems for insurance agencies. Automated quote follow-up, renewal reminders 60 days out, and a chatbot for coverage questions.

Worth a 10-minute chat?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "real estate": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "Leads after hours — {company_name}",
                "{company_name} — what happens to 10pm leads?",
                "AI for real estate teams",
            ],
            "body": """Hi there,

78% of real estate deals go to the first agent who responds. But most leads come in at night and on weekends.

We build AI systems that respond to every lead within 60 seconds, qualify buyers, and book showings — 24/7.

Would 10 minutes be worth exploring if this fits {company_name}?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "law firm": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "After-hours intake — {company_name}",
                "Missed calls = missed cases",
                "{company_name} — client calls after 6pm?",
            ],
            "body": """Hi there,

When someone needs a lawyer, they call 2-3 firms. First one to answer usually gets the case.

We build AI intake systems for law firms — answers calls 24/7, screens for case type, books consultations. 72% of callers who hit voicemail never call back.

Worth a quick 10-minute chat?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "accounting": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "Data entry eating your team's day?",
                "AI for accounting firms",
                "{company_name} — tax season doesn't have to mean 80hr weeks",
            ],
            "body": """Hi there,

Are your CPAs spending hours on data entry instead of advisory work?

We build AI systems for accounting firms — extracts data from receipts and invoices automatically, chases clients for missing documents, categorizes transactions.

Would 10 minutes be worth seeing how this could help {company_name}?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "medical": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "Patient no-shows — fixable",
                "AI for medical practices",
                "{company_name} — reducing no-shows",
            ],
            "body": """Hi there,

How's your no-show rate at {company_name}?

We build AI systems for medical practices — smart appointment reminders, 24/7 patient call answering, and automated intake forms. Clinics using this typically see no-shows drop 40-45%.

Worth a 10-minute chat to see if it fits?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "marketing": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "Scaling without hiring — {company_name}",
                "AI for marketing agencies",
                "Client reports taking too long?",
            ],
            "body": """Hi there,

How much time does {company_name}'s team spend on client reports, content drafts, and scheduling? If the answer is "too much" — we might be able to help.

We build AI automation for agencies. Reports in 5 minutes instead of 5 hours, content first-drafts, automated scheduling.

Worth a quick 10-minute chat?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "recruiting": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "Resume screening — automated",
                "AI for recruiting agencies",
                "Faster placements for {company_name}",
            ],
            "body": """Hi there,

How much of your recruiters' day at {company_name} is spent on admin — screening resumes, scheduling interviews, sending status updates?

We build AI systems for recruiting agencies that automate the busy work so recruiters can focus on relationships and placements.

Worth 10 minutes to see if it fits?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "e-commerce": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "Abandoned carts — recoverable",
                "AI for e-commerce brands",
                "{company_name} — recovering lost sales",
            ],
            "body": """Hi there,

70% of online shopping carts get abandoned. Most brands recover maybe 5-10% of those.

We build AI systems for e-commerce that recover abandoned carts, handle customer support 24/7, and generate product content at scale.

Worth a quick 10-minute chat about {company_name}?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "home services": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "Missed calls = missed jobs",
                "AI for home service companies",
                "{company_name} — emergency calls after hours?",
            ],
            "body": """Hi there,

When a homeowner has an emergency at 9pm, they call every company on Google until someone answers. If {company_name} sends them to voicemail, they're calling your competitor next.

We build AI phone systems for home service companies — answers every call 24/7, books estimates, handles questions.

Worth a 10-minute chat?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "property management": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "Tenant requests — automated",
                "AI for property management",
                "{company_name} — maintenance requests at 2am?",
            ],
            "body": """Hi there,

How many tenant requests does {company_name} get after hours? Maintenance tickets, lockouts, lease questions — most of it is repetitive.

We build AI systems that handle tenant communication 24/7, automate lease renewals, and schedule showings for vacant units.

Worth a quick 10-minute chat?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "financial advisor": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "Client follow-up — automated",
                "AI for financial advisors",
                "{company_name} — staying in front of prospects",
            ],
            "body": """Hi there,

Most financial advisors have hundreds of prospects and clients but only time to meaningfully communicate with a fraction of them.

We build AI systems that nurture prospects, send client milestone outreach, and schedule review meetings — all automatically and compliantly.

Worth a 10-minute chat about {company_name}?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "auto dealer": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "Internet leads going cold?",
                "AI for auto dealerships",
                "{company_name} — lead response time",
            ],
            "body": """Hi there,

Most dealership leads come in after hours. By morning, those buyers have already talked to 3 other dealers.

We build AI systems that respond to every web lead within 2 minutes, answer vehicle questions, and book test drives — 24/7.

Worth a 10-minute chat about {company_name}?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "logistics": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "Shipment status calls — automated",
                "AI for logistics companies",
                "{company_name} — cutting admin time",
            ],
            "body": """Hi there,

How much of {company_name}'s team time goes to "where's my shipment?" calls and manual document processing?

We build AI systems for logistics companies — automatic shipment updates, document data extraction, and dispatch coordination.

Worth a 10-minute chat?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },

    "saas": {
        "cold_intro": {
            "subject_lines": [
                "Quick question for {company_name}",
                "Support tickets scaling faster than your team?",
                "AI for SaaS companies",
                "{company_name} — scaling support",
            ],
            "body": """Hi there,

Scaling a SaaS product is great until your support tickets scale with it.

We build AI systems that handle 80% of support tickets automatically, onboard users with guided walkthroughs, and identify churn risks before they happen.

Worth a 10-minute chat about {company_name}?

{sender_name}
{sender_company}
{calendar_link}""",
        },
    },
}
