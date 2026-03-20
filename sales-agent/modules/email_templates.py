#!/usr/bin/env python3
"""
Industry-Specific Email Templates
==================================
Hyper-personalized email templates for each industry vertical.
Each template speaks to the EXACT pain points and use cases
that business type faces daily.
"""

# ─── INDUSTRY TEMPLATES ─────────────────────────────────────────────────────
# Each industry has its own:
#   - subject_lines (tailored hooks)
#   - body (speaks their language, references their specific pain)
#   - case_study snippets (industry-relevant wins)
#   - ps_lines (industry-specific closers)
#   - automations (specific use cases they'd buy)

INDUSTRY_TEMPLATES = {

    # ═══════════════════════════════════════════════════════════════════
    # DENTAL PRACTICES
    # ═══════════════════════════════════════════════════════════════════
    "dental": {
        "cold_intro": {
            "subject_lines": [
                "{company_name} — patients calling after hours?",
                "Your front desk is losing you patients, {first_name}",
                "{first_name}, 34% of dental patients book outside office hours",
                "Stop losing new patients to voicemail at {company_name}",
                "The #1 reason dental practices lose new patients (and the fix)",
            ],
            "body": """Hi {first_name},

I was looking at {company_name} and had a thought — how many new patient calls go to voicemail after 5pm?

Industry data shows 34% of dental appointment requests come in outside office hours. Most practices lose those patients to whoever picks up first.

We build AI phone and chat systems specifically for dental practices that:

→ Answer every call 24/7 (sounds human, not robotic)
→ Book appointments directly into your practice management software
→ Handle insurance verification questions automatically
→ Send appointment reminders that actually reduce no-shows by 40%

One practice we work with in {location} went from 15 missed calls/week to zero — and added $12K/month in new patient revenue without hiring anyone.

Worth a 15-minute chat to see if this fits {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Missed calls at {company_name}",
                "Quick dental AI case study for you, {first_name}",
                "{first_name} — thought you'd find this interesting",
            ],
            "body": """Hi {first_name},

Wanted to share something quick — a dental practice similar to {company_name} came to us because their front desk was overwhelmed. Phones ringing, patients waiting, insurance questions piling up.

We set up an AI assistant that handles:
• New patient intake calls (24/7)
• Insurance eligibility checks (instant)
• Appointment reminders (cut no-shows by 40%)

Result? Their front desk team now focuses on in-office patients, and they booked 23 more appointments per month — on autopilot.

If your team at {company_name} deals with any of this, I'd love to show you how it works. 15 minutes, no pressure.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Last thought on {company_name}'s patient flow",
                "{first_name}, one more thing",
            ],
            "body": """Hi {first_name},

I'll be brief — I know running a dental practice keeps you busy.

If {company_name} ever deals with:
❌ Missed after-hours calls from new patients
❌ No-shows eating into your schedule
❌ Front desk overwhelmed with insurance questions

We solve all three with simple AI tools. No complex tech, no disruption to your workflow.

If the timing's right: {calendar_link}

If not, no worries at all. Wishing {company_name} a great month.

{sender_name}""",
        },
        "case_studies": [
            "A dental practice cut no-shows by 40% with automated AI reminders — their hygienists' chairs stayed full all week.",
            "We helped a 3-dentist practice capture 23 more appointments/month by answering after-hours calls with AI. Added $12K/month in revenue.",
            "One dental office automated their insurance verification — what took their front desk 45 minutes now takes 2 minutes. Patients love the instant answers.",
        ],
        "ps_lines": [
            "We integrate with Dentrix, Eaglesoft, Open Dental, and most practice management systems — setup takes less than a day.",
            "Fun fact: practices using AI phone answering see 2.3x more new patient bookings from after-hours calls.",
            "No long-term contracts — if it doesn't pay for itself in 30 days, you don't pay.",
            "We only work with dental practices, so everything is pre-built for your exact workflow.",
        ],
        "automations": [
            "24/7 AI phone answering for new patient calls",
            "automated appointment reminders (SMS + voice)",
            "insurance eligibility verification",
            "new patient intake form automation",
            "recall and reactivation campaigns",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for dental practices (limited spots)",
                "{company_name} — what would you do with 20 extra hours per week?",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

I'll cut right to it — we built an AI system specifically for dental practices like {company_name}, and the results have been too good not to share.

It's called the AI Growth Engine, and here's what it does for practices like yours:

→ Answers every patient call 24/7 (no more missed new patients)
→ Books appointments directly into your practice management software
→ Sends smart reminders that reduce no-shows by 40%
→ Automates insurance verification and intake forms

One practice added $12K/month in new patient revenue — without hiring anyone.

And here's the thing — we guarantee it.

🛡️ If you don't save at least 15 hours/week OR generate $5K in new pipeline within 30 days, we refund every penny. No questions.

We're only taking on 5 new clients this month (custom builds take time).

See the full offer: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes on my calendar: {calendar_link}

Best,
{sender_name}
{sender_company}

P.S. These are our founding client rates — $7,500 for what other agencies charge $15-50K. Once our roster fills, prices go up.""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # INSURANCE AGENCIES
    # ═══════════════════════════════════════════════════════════════════
    "insurance": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, your renewals are leaking revenue",
                "How {company_name} could close 30% more quotes automatically",
                "{company_name} — are you still chasing renewals manually?",
                "Insurance agencies are automating this (and winning)",
                "{first_name}, one question about your quote follow-up process",
            ],
            "body": """Hi {first_name},

Quick question for you at {company_name} — what happens when a prospect requests a quote and doesn't respond within 48 hours?

For most insurance agencies, the answer is: they fall through the cracks. The average agency loses 40% of quoted prospects to slow follow-up.

We build AI systems specifically for insurance agencies that:

→ Follow up on every quote automatically (email + SMS, timed perfectly)
→ Handle policy renewal reminders 60 days out (so you never lose a renewal)
→ Answer common coverage questions 24/7 via chatbot
→ Route hot leads to the right agent instantly based on policy type

One agency we work with automated their quote follow-up and closed 30% more policies — same lead volume, zero extra work.

Worth a quick 15-minute conversation to see if this could work for {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Quote follow-up at {company_name}",
                "{first_name} — quick insurance automation win",
                "This might save your team 15 hours/week",
            ],
            "body": """Hi {first_name},

I mentioned AI automation for {company_name} last week — wanted to share a specific result:

An insurance agency with 8 agents was manually tracking renewals in spreadsheets. They'd miss 10-15% of renewals every month simply because nobody followed up in time.

We set up:
• Automated 60/30/15-day renewal reminders
• AI quote follow-up sequences (5 touches over 14 days)
• Smart lead routing based on policy type and agent expertise

Result: 94% renewal rate (up from 82%) and 30% more closed quotes. The system pays for itself in the first month.

If {company_name} handles any of this manually, 15 minutes could save you a lot of headaches.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Closing the loop — {company_name}",
                "{first_name}, last thought on renewals",
            ],
            "body": """Hi {first_name},

Short and sweet — if {company_name} ever struggles with:
❌ Renewals slipping through the cracks
❌ Quoted prospects going cold from slow follow-up
❌ Agents buried in admin instead of selling

We fix all three with AI automation built specifically for insurance agencies.

If now's the time: {calendar_link}

If not, no pressure. Best of luck to the team at {company_name}.

{sender_name}""",
        },
        "case_studies": [
            "An 8-agent insurance agency went from 82% to 94% renewal rate — the automated reminders caught every expiring policy their team was missing.",
            "One agency automated quote follow-up and closed 30% more policies from the same leads. Zero extra cold calling.",
            "We helped an insurance brokerage eliminate 15 hours/week of manual data entry — their agents now spend that time actually selling.",
        ],
        "ps_lines": [
            "We integrate with AMS360, Applied Epic, HawkSoft, and most agency management systems.",
            "The average agency loses $200K+/year to missed renewals. How much is {company_name} leaving on the table?",
            "No contracts — if the ROI isn't there in 30 days, you pay nothing.",
            "We specialize in insurance agencies, so the automations are pre-built for your exact workflows.",
        ],
        "automations": [
            "automated quote follow-up sequences",
            "policy renewal reminder campaigns",
            "AI chatbot for coverage questions",
            "smart lead routing by policy type",
            "claims status update automation",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for insurance agencies (limited spots)",
                "{company_name} — what if you never missed another renewal?",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

I'll cut right to it — we built an AI system specifically for insurance agencies like {company_name}, and the results have been too good not to share.

It's called the AI Growth Engine, and here's what it does:

→ Follows up on every quote automatically (never lose a prospect to slow response)
→ Sends renewal reminders 60 days out (so you never lose a policy)
→ Answers coverage questions 24/7 via AI chatbot
→ Routes hot leads to the right agent instantly

One agency closed 30% more policies — same lead volume, zero extra work.

🛡️ If you don't save at least 15 hours/week OR generate $5K in new pipeline within 30 days, we refund every penny.

We're only taking on 5 new clients this month.

See the full offer: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

Best,
{sender_name}
{sender_company}

P.S. Founding client rates — $7,500 for what others charge $15-50K. Prices go up when our roster fills.""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # REAL ESTATE
    # ═══════════════════════════════════════════════════════════════════
    "real estate": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, your Zillow leads are going cold",
                "How top agents in {location} are closing 40% more deals",
                "{company_name} — what happens to leads at 10pm?",
                "The 5-minute rule is killing your conversions, {first_name}",
                "{first_name}, AI is changing real estate lead follow-up",
            ],
            "body": """Hi {first_name},

Here's a stat that might hit home: 78% of real estate deals go to the agent who responds first. But most leads come in at night and on weekends — when no one's answering.

I help real estate teams like {company_name} set up AI systems that:

→ Respond to every lead within 60 seconds (Zillow, Realtor.com, your website — all of them)
→ Qualify buyers automatically (budget, timeline, location preferences)
→ Book showings directly into your calendar
→ Nurture cold leads with personalized follow-up until they're ready to move

One team in {location} went from converting 4% of their online leads to 11% — same ad spend, same leads, just faster and smarter follow-up.

Would 15 minutes be worth exploring how this could work for {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Lead response time at {company_name}",
                "{first_name} — real estate AI case study",
                "Quick win for your lead pipeline",
            ],
            "body": """Hi {first_name},

Quick follow-up on my note about AI for {company_name}.

A real estate team we work with was spending 3 hours/day manually following up with leads from Zillow and their website. Most leads went cold because response time averaged 6+ hours.

We set up:
• Instant AI response to every new lead (60 seconds, 24/7)
• Automated buyer qualification (budget, timeline, area)
• Smart drip campaigns for leads not ready to buy yet
• Showing scheduler synced to agent calendars

They went from 4% to 11% conversion rate. That's almost 3x more deals from the same lead spend.

If your team at {company_name} deals with lead follow-up delays, this is worth a 15-minute look.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Last note — {company_name} leads",
                "{first_name}, one more thing on lead conversion",
            ],
            "body": """Hi {first_name},

I'll keep this short — I know the market keeps you busy.

If {company_name} ever struggles with:
❌ Leads going cold because response time is too slow
❌ Agents spending hours on follow-up instead of showings
❌ No system to nurture long-term prospects

We solve all three with AI built specifically for real estate teams.

If the timing's right: {calendar_link}

If not, all good. Wishing you a strong quarter.

{sender_name}""",
        },
        "case_studies": [
            "A real estate team went from 4% to 11% online lead conversion by responding to every lead within 60 seconds via AI — same ad spend, nearly 3x more deals.",
            "One brokerage automated lead nurturing for 2,000+ cold leads. 14% re-engaged and booked showings within 90 days.",
            "We helped a solo agent save 20 hours/week on follow-up — she closed 8 more deals that quarter without working more hours.",
        ],
        "ps_lines": [
            "We integrate with Follow Up Boss, KvCORE, BoomTown, and most real estate CRMs.",
            "The average real estate lead costs $15-50 to acquire. How many are you losing to slow follow-up?",
            "No contracts — if you don't see more booked showings in 30 days, you pay nothing.",
            "We only work with real estate teams, so everything is pre-built for your exact workflow.",
        ],
        "automations": [
            "instant AI lead response (Zillow, Realtor.com, website)",
            "automated buyer qualification",
            "showing scheduling automation",
            "long-term lead nurture drip campaigns",
            "listing description generation",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for real estate teams (limited spots)",
                "{company_name} — 3x more deals from the same leads?",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

I'll cut right to it — we built an AI system specifically for real estate teams like {company_name}, and the results speak for themselves.

It's called the AI Growth Engine:

→ Responds to every lead within 60 seconds (Zillow, Realtor.com, your site — all of them)
→ Qualifies buyers automatically (budget, timeline, preferences)
→ Books showings directly into your calendar
→ Nurtures cold leads until they're ready to move

One team went from 4% to 11% conversion — nearly 3x more deals, same ad spend.

🛡️ If you don't save at least 15 hours/week OR generate $5K in new pipeline within 30 days, we refund every penny.

Only 5 spots this month.

See the full offer: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

Best,
{sender_name}
{sender_company}

P.S. Founding client rates — $7,500 for what others charge $15-50K.""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # LAW FIRMS
    # ═══════════════════════════════════════════════════════════════════
    "law firm": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, how many client calls does {company_name} miss per week?",
                "Law firms using AI intake are signing 40% more clients",
                "{company_name} — your intake process might be costing you cases",
                "{first_name}, the #1 reason potential clients don't hire you",
                "What happens when someone calls {company_name} after 6pm?",
            ],
            "body": """Hi {first_name},

When a potential client needs a lawyer, they call 2-3 firms. The first one that actually talks to them usually gets the case.

But most law firms send new callers to voicemail after hours — and 72% of those callers never call back. They just hire whoever answered first.

We build AI intake systems specifically for law firms that:

→ Answer every call 24/7 and conduct initial intake
→ Screen for case type, conflict checks, and urgency
→ Book consultations directly into your calendar
→ Send intake forms and engagement letters automatically

A personal injury firm we work with added $30K/month in new cases — simply by capturing the after-hours calls they were losing to voicemail.

Worth a 15-minute conversation to see how this applies to {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Client intake at {company_name}",
                "{first_name} — law firm AI case study",
                "How a firm like yours added $30K/month",
            ],
            "body": """Hi {first_name},

Following up on my note about AI intake for {company_name}.

Here's what happened with a firm similar to yours: they were missing 30+ potential client calls per month after hours. Their receptionist was also spending 2 hours/day on intake screening — asking the same qualifying questions over and over.

We set up:
• AI phone answering for after-hours calls (sounds like a real intake coordinator)
• Automated case screening and conflict checks
• Instant consultation booking + intake form delivery
• Follow-up sequences for leads who didn't book immediately

Result: 40% more signed cases, and their paralegals got 10 hours/week back.

If client intake is a bottleneck at {company_name}, this is worth a quick 15-minute look.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Final note — {company_name} intake",
                "{first_name}, closing the loop",
            ],
            "body": """Hi {first_name},

I'll be brief — if {company_name} deals with:
❌ Potential clients going to voicemail after hours
❌ Intake screening eating up paralegal/staff time
❌ Consultation no-shows

We solve all three with AI built specifically for law firms. No disruption to your practice.

If now's the time: {calendar_link}

If not, no pressure at all. Best to the team at {company_name}.

{sender_name}""",
        },
        "case_studies": [
            "A personal injury firm captured 30+ after-hours calls/month with AI intake — adding $30K/month in new signed cases.",
            "We automated intake screening for a family law firm. Paralegals got 10 hours/week back, and they signed 40% more clients.",
            "One law firm set up AI follow-up for consultation no-shows. They recovered 25% of lost prospects and converted them to paying clients.",
        ],
        "ps_lines": [
            "We integrate with Clio, MyCase, PracticePanther, and most legal practice management tools.",
            "The average law firm loses 6-8 potential clients per month to missed calls. How many is {company_name} losing?",
            "We build with attorney-client privilege in mind — all data is secure and compliant.",
            "No contracts — if you don't sign more cases in 30 days, you don't pay.",
        ],
        "automations": [
            "24/7 AI phone intake and case screening",
            "automated consultation booking",
            "client intake form automation",
            "follow-up sequences for unconverted consultations",
            "document request and collection automation",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for law firms (limited spots)",
                "{company_name} — stop losing clients to voicemail",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

I'll cut right to it — we built an AI intake system specifically for law firms like {company_name}.

It's called the AI Growth Engine:

→ Answers every call 24/7 and conducts initial intake
→ Screens for case type, conflict checks, and urgency
→ Books consultations directly into your calendar
→ Follows up on unconverted consultations automatically

One PI firm added $30K/month in new signed cases — simply by capturing calls they used to miss.

🛡️ If you don't save at least 15 hours/week OR generate $5K in new pipeline within 30 days, we refund every penny.

Only 5 spots this month.

See the full offer: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

Best,
{sender_name}
{sender_company}

P.S. Founding client rates — $7,500 for what others charge $15-50K.""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # ACCOUNTING FIRMS
    # ═══════════════════════════════════════════════════════════════════
    "accounting": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, tax season doesn't have to mean 80-hour weeks",
                "How {company_name} could process documents 10x faster",
                "{company_name} — still manually entering client data?",
                "Accounting firms are automating this (and keeping their sanity)",
                "{first_name}, what if your bookkeepers never touched data entry again?",
            ],
            "body": """Hi {first_name},

Every accounting firm I talk to has the same problem: brilliant CPAs spending hours on data entry, document chasing, and email follow-up instead of advisory work.

We build AI systems specifically for accounting firms that:

→ Extract data from receipts, invoices, and bank statements automatically
→ Chase clients for missing documents (so your team doesn't have to)
→ Categorize and reconcile transactions with 95%+ accuracy
→ Generate draft financial reports and tax workpapers

One firm we work with cut their document processing time by 80% — their team now handles 40% more clients during tax season without burning out.

Would 15 minutes be worth exploring how this could help {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Data entry at {company_name}",
                "{first_name} — accounting automation case study",
                "How firms like yours handle 40% more clients",
            ],
            "body": """Hi {first_name},

Quick follow-up — wanted to share a specific result relevant to {company_name}:

An accounting firm with 12 staff was drowning in document processing. Their bookkeepers spent 60% of their time on data entry and chasing clients for missing receipts.

We automated:
• Receipt and invoice data extraction (AI reads and categorizes everything)
• Client document collection (automated reminders until they send everything)
• Transaction categorization and reconciliation
• Monthly report drafts

Result: 80% faster document processing, 40% more client capacity, and their CPAs finally have time for advisory work.

If your team at {company_name} is buried in manual processing, this is worth a quick look.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Last note — {company_name} efficiency",
                "{first_name}, one more thought",
            ],
            "body": """Hi {first_name},

I'll keep it short — if {company_name} deals with:
❌ Bookkeepers spending most of their time on data entry
❌ Constantly chasing clients for missing documents
❌ Tax season burnout from manual workload

We solve all three with AI automation built for accounting firms.

If now's the right time: {calendar_link}

If not, no worries. Wishing you a smooth tax season.

{sender_name}""",
        },
        "case_studies": [
            "An accounting firm cut document processing time by 80% — their team now handles 40% more clients during tax season without the burnout.",
            "We automated client document collection for a CPA firm. The constant back-and-forth emails dropped by 90%, and they got documents 2 weeks earlier on average.",
            "One firm's bookkeepers went from 60% data entry to 10% — freeing them up for reconciliation and advisory work that actually grows the practice.",
        ],
        "ps_lines": [
            "We integrate with QuickBooks, Xero, FreshBooks, and most accounting platforms.",
            "Tax season is coming — wouldn't it be nice to handle 40% more clients without 80-hour weeks?",
            "No contracts — if your team doesn't save at least 15 hours/week in 30 days, you don't pay.",
            "We only work with accounting firms, so everything is pre-built for your exact workflow.",
        ],
        "automations": [
            "receipt and invoice data extraction",
            "automated client document collection",
            "transaction categorization and reconciliation",
            "tax workpaper preparation",
            "client communication and follow-up automation",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for accounting firms (limited spots)",
                "{company_name} — handle 40% more clients without burning out",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

I'll cut right to it — we built an AI system specifically for accounting firms like {company_name}.

It's called the AI Growth Engine:

→ Extracts data from receipts, invoices, and bank statements automatically
→ Chases clients for missing documents (so your team doesn't have to)
→ Categorizes and reconciles transactions with 95%+ accuracy
→ Generates draft financial reports and workpapers

One firm cut document processing by 80% and handles 40% more clients — same team.

🛡️ If you don't save at least 15 hours/week OR generate $5K in new pipeline within 30 days, we refund every penny.

Only 5 spots this month.

See the full offer: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

Best,
{sender_name}
{sender_company}

P.S. Founding client rates — $7,500 for what others charge $15-50K.""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # MEDICAL CLINICS
    # ═══════════════════════════════════════════════════════════════════
    "medical": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, patients are waiting too long to hear back from {company_name}",
                "How clinics in {location} are reducing no-shows by 45%",
                "{company_name} — your front desk shouldn't be a bottleneck",
                "{first_name}, what if every patient question got answered instantly?",
                "The AI tool saving medical practices 25 hours/week",
            ],
            "body": """Hi {first_name},

Your clinical staff didn't go to school to answer phones and fill out forms — but that's what most medical practices look like today. Front desk overwhelmed, patients on hold, no-shows eating into revenue.

We build AI systems specifically for medical practices that:

→ Answer patient calls 24/7 (scheduling, prescription refill requests, basic questions)
→ Send smart appointment reminders that reduce no-shows by 45%
→ Automate patient intake forms before they even walk in
→ Handle insurance pre-authorization inquiries

One clinic we work with freed up 25 hours/week of staff time and reduced no-shows from 18% to 8% — that's thousands in recovered revenue every month.

Worth a 15-minute chat to see if this could help {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Patient no-shows at {company_name}",
                "{first_name} — medical practice AI case study",
                "How clinics like yours recover lost revenue",
            ],
            "body": """Hi {first_name},

Following up on my note about AI for {company_name}.

A medical practice we work with had two big problems: 18% no-show rate and their front desk was constantly overwhelmed with phone calls — scheduling, refill requests, insurance questions.

We set up:
• AI phone answering for after-hours and overflow calls
• Smart appointment reminders (SMS + voice, timed perfectly)
• Digital patient intake (forms completed before arrival)
• Automated prescription refill request handling

Result: No-shows dropped to 8%, front desk handles 3x more patients, and staff actually have time to focus on in-office care.

If {company_name} deals with any of this, 15 minutes could save you a lot of headaches.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Final thought — {company_name}",
                "{first_name}, last note on practice efficiency",
            ],
            "body": """Hi {first_name},

Quick last note — if {company_name} deals with:
❌ High no-show rates eating into revenue
❌ Front desk drowning in phone calls
❌ Staff spending hours on paperwork instead of patient care

We fix all three with AI built specifically for medical practices. HIPAA-compliant, no disruption.

If now's the time: {calendar_link}

If not, no worries. Wishing your team a great month.

{sender_name}""",
        },
        "case_studies": [
            "A medical clinic reduced no-shows from 18% to 8% with AI appointment reminders — recovering thousands in monthly revenue.",
            "We automated patient intake for a multi-provider practice. Patients complete forms before arrival, saving 15 minutes per appointment.",
            "One clinic's front desk went from overwhelmed to efficient — AI handles 70% of incoming calls, and staff focus on in-office patient care.",
        ],
        "ps_lines": [
            "Fully HIPAA-compliant — we take patient data security seriously.",
            "We integrate with Epic, Athenahealth, DrChrono, and most EHR systems.",
            "No contracts — if your no-show rate doesn't improve in 30 days, you don't pay.",
            "Every no-show costs the average practice $200. How many is {company_name} losing per month?",
        ],
        "automations": [
            "24/7 patient call answering",
            "smart appointment reminders (SMS + voice)",
            "digital patient intake forms",
            "prescription refill request automation",
            "insurance pre-authorization handling",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for medical practices (limited spots)",
                "{company_name} — reduce no-shows by 45% with AI",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

I'll cut right to it — we built an AI system specifically for medical practices like {company_name}.

It's called the AI Growth Engine:

→ Answers patient calls 24/7 (scheduling, refills, basic questions)
→ Sends smart reminders that reduce no-shows by 45%
→ Automates patient intake forms before they walk in
→ Handles insurance pre-authorization inquiries

One clinic freed up 25 hours/week and reduced no-shows from 18% to 8%.

🛡️ If you don't save at least 15 hours/week OR generate $5K in new pipeline within 30 days, we refund every penny.

Only 5 spots this month.

See the full offer: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

Best,
{sender_name}
{sender_company}

P.S. HIPAA-compliant. Founding rates — $7,500 for what others charge $15-50K.""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # MARKETING AGENCIES
    # ═══════════════════════════════════════════════════════════════════
    "marketing": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, your team is doing work AI should handle",
                "How agencies like {company_name} are scaling without hiring",
                "{company_name} — still building client reports manually?",
                "{first_name}, what if AI handled 60% of your agency's busywork?",
                "The agencies winning right now aren't hiring — they're automating",
            ],
            "body": """Hi {first_name},

Here's what I see at most marketing agencies: talented strategists spending half their day pulling data, building reports, scheduling posts, and doing admin work that adds zero creative value.

We build AI systems for agencies that:

→ Auto-generate client reports from analytics data (monthly reports in 5 minutes, not 5 hours)
→ Create first-draft content at scale (blog posts, social copy, ad variations)
→ Automate social media scheduling and cross-posting
→ Handle client communication follow-ups and status updates

One agency we work with scaled from 15 to 40 clients without hiring a single new team member — AI handles the repetitive work, humans handle strategy and creativity.

Would 15 minutes be worth exploring how this could apply to {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Scaling {company_name} with AI",
                "{first_name} — agency automation case study",
                "How an agency went from 15 to 40 clients (same team)",
            ],
            "body": """Hi {first_name},

Quick follow-up — here's a specific result from an agency similar to {company_name}:

They were spending 8+ hours/week per client on reporting alone. Their strategists were glorified spreadsheet jockeys. Client satisfaction was fine, but margins were thin because everything was manual.

We automated:
• Client reporting (pulls data from GA, ads platforms, social — generates branded reports)
• Content first drafts (blog outlines, social captions, email copy)
• Social scheduling and cross-platform posting
• Client status updates and communication

Result: They scaled from 15 to 40 clients with the same 6-person team. Margins went from 25% to 50%.

If {company_name} is spending too much time on execution vs. strategy, this is worth a look.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Final thought — {company_name} efficiency",
                "{first_name}, one more idea",
            ],
            "body": """Hi {first_name},

If {company_name} deals with:
❌ Team spending hours on client reports
❌ Content creation bottlenecks
❌ Wanting to scale but can't hire fast enough

We help agencies automate the repetitive work so your team can focus on strategy and creativity.

If the timing's right: {calendar_link}

If not, no worries. Best of luck scaling {company_name}.

{sender_name}""",
        },
        "case_studies": [
            "A marketing agency scaled from 15 to 40 clients without hiring — AI handles reporting, content drafts, and scheduling while humans handle strategy.",
            "We automated client reporting for a digital agency. Monthly reports went from 5 hours to 5 minutes per client. Margins doubled.",
            "One agency automated social media management for 20 clients — cross-platform scheduling, hashtag research, and performance tracking, all on autopilot.",
        ],
        "ps_lines": [
            "We integrate with Google Analytics, Meta Ads, HubSpot, and 50+ marketing tools.",
            "Your competitors are already automating this — the question is whether {company_name} will too.",
            "No contracts — if your team doesn't save 20+ hours/week in 30 days, you don't pay.",
            "We built our own agency on AI automation — we practice what we preach.",
        ],
        "automations": [
            "automated client reporting and dashboards",
            "AI content generation (blogs, social, ads)",
            "social media scheduling automation",
            "client communication and status updates",
            "lead scoring and qualification",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for agencies (limited spots)",
                "{company_name} — scale to 40 clients without hiring",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

Built something for agencies like {company_name} — the AI Growth Engine:

→ Auto-generates client reports in 5 minutes (not 5 hours)
→ Creates first-draft content at scale (blogs, social, ads)
→ Automates scheduling and cross-posting
→ Handles client communication follow-ups

One agency scaled from 15 to 40 clients — same 6-person team. Margins went from 25% to 50%.

🛡️ 30-Day ROI Guarantee: save 15 hrs/week or $5K in pipeline, or full refund.

Only 5 spots this month: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

{sender_name}
{sender_company}""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # RECRUITING AGENCIES
    # ═══════════════════════════════════════════════════════════════════
    "recruiting": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, your recruiters are spending 60% of their time NOT recruiting",
                "How {company_name} could screen 10x more candidates",
                "{company_name} — AI is changing how top agencies recruit",
                "{first_name}, what if resume screening took minutes, not hours?",
                "The recruiting agencies filling roles 50% faster",
            ],
            "body": """Hi {first_name},

Your recruiters probably spend more time on admin — screening resumes, scheduling interviews, sending status updates — than actually talking to great candidates. That's the norm, and it's also why placements take so long.

We build AI systems for recruiting agencies that:

→ Screen and rank resumes against job requirements in seconds (not hours)
→ Conduct initial candidate outreach and scheduling automatically
→ Keep candidates warm with personalized status updates
→ Generate job descriptions and candidate summaries instantly

One agency we work with cut their time-to-fill by 50% and their recruiters now spend 80% of their day on what matters — building relationships and closing placements.

Worth a 15-minute chat to see if this fits {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Recruiting efficiency at {company_name}",
                "{first_name} — staffing agency AI case study",
                "How agencies are filling roles 50% faster",
            ],
            "body": """Hi {first_name},

Wanted to share a quick win from an agency like {company_name}:

Their recruiters were manually reviewing 200+ resumes per role and spending 3-4 hours/day scheduling interviews. Candidates were ghosting because the process was too slow.

We set up:
• AI resume screening (ranks candidates by fit in seconds)
• Automated interview scheduling (synced to recruiter calendars)
• Candidate nurture sequences (keeps top talent engaged)
• Instant job description generation from intake calls

Result: Time-to-fill dropped 50%, and candidate experience scores went through the roof.

If {company_name}'s team is buried in admin, 15 minutes could change the game.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Last note — {company_name} placements",
                "{first_name}, final thought on recruiting AI",
            ],
            "body": """Hi {first_name},

If {company_name} deals with:
❌ Recruiters drowning in resume screening
❌ Slow time-to-fill losing you placements
❌ Candidate ghosting from slow communication

We fix all three with AI built for recruiting agencies.

If the timing's right: {calendar_link}

If not, no worries. Hope you're having a strong quarter.

{sender_name}""",
        },
        "case_studies": [
            "A recruiting agency cut time-to-fill by 50% — AI screens resumes in seconds and schedules interviews automatically.",
            "We helped a staffing firm reduce candidate ghosting by 60% with automated status updates and engagement sequences.",
            "One agency's recruiters went from 40% admin time to 20% — they now fill 30% more roles per quarter.",
        ],
        "ps_lines": [
            "We integrate with Bullhorn, JobAdder, Greenhouse, and most ATS platforms.",
            "Every day a role stays open costs your client money — and costs you reputation. Speed wins.",
            "No contracts — if your team doesn't fill roles faster in 30 days, you don't pay.",
            "We only work with recruiting agencies, so everything is pre-built for your workflows.",
        ],
        "automations": [
            "AI resume screening and ranking",
            "automated interview scheduling",
            "candidate nurture and status updates",
            "job description generation",
            "client intake and requirement matching",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for recruiting agencies (limited spots)",
                "{company_name} — fill roles 50% faster with AI",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

Built something for agencies like {company_name} — the AI Growth Engine:

→ Screens and ranks resumes in seconds (not hours)
→ Automates candidate outreach and interview scheduling
→ Keeps candidates warm with personalized updates
→ Generates job descriptions and candidate summaries instantly

One agency cut time-to-fill by 50%. Recruiters spend 80% of their day on relationships, not admin.

🛡️ 30-Day ROI Guarantee: save 15 hrs/week or $5K in pipeline, or full refund.

Only 5 spots this month: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

{sender_name}
{sender_company}""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # E-COMMERCE
    # ═══════════════════════════════════════════════════════════════════
    "e-commerce": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, your abandoned carts are leaving money on the table",
                "How {company_name} could recover 30% more sales automatically",
                "{company_name} — still answering 'where's my order?' manually?",
                "{first_name}, e-commerce brands automating this are winning",
                "What if {company_name}'s customer support ran itself?",
            ],
            "body": """Hi {first_name},

Quick stat: 70% of online shopping carts are abandoned. Most e-commerce brands recover maybe 5-10% of those with basic emails. The ones using AI? They're recovering 25-30%.

We build AI systems for e-commerce brands like {company_name} that:

→ Recover abandoned carts with personalized, perfectly-timed sequences
→ Handle customer support automatically (order status, returns, product questions)
→ Generate product descriptions and marketing copy at scale
→ Personalize product recommendations based on browsing behavior

One brand we work with recovered $45K/month in abandoned cart revenue and cut their customer support tickets by 70% — all with AI.

Worth a 15-minute chat to see how this could work for {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Cart recovery at {company_name}",
                "{first_name} — e-commerce AI case study",
                "How a brand recovered $45K/month in lost sales",
            ],
            "body": """Hi {first_name},

Following up — wanted to share a specific result:

An e-commerce brand similar to {company_name} was losing $60K+/month to abandoned carts and their 3-person support team was overwhelmed with repetitive questions.

We set up:
• AI abandoned cart recovery (personalized messages, perfect timing)
• Automated customer support (order tracking, returns, FAQs — 24/7)
• Product description generation for their full catalog
• Personalized upsell recommendations post-purchase

Result: $45K/month recovered from carts, 70% fewer support tickets, and their team focuses on growth instead of putting out fires.

If {company_name} wants to recapture lost revenue, this is worth a quick look.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Last thought — {company_name} revenue",
                "{first_name}, closing the loop",
            ],
            "body": """Hi {first_name},

If {company_name} deals with:
❌ Abandoned carts draining revenue
❌ Support team overwhelmed with repetitive questions
❌ Product page content that doesn't convert

We fix all three with AI built for e-commerce brands.

If now's the time: {calendar_link}

If not, no pressure. Wishing {company_name} strong sales this quarter.

{sender_name}""",
        },
        "case_studies": [
            "An e-commerce brand recovered $45K/month in abandoned cart revenue with AI-powered recovery sequences.",
            "We cut customer support tickets by 70% for an online retailer — AI handles order tracking, returns, and FAQs 24/7.",
            "One brand used AI to generate product descriptions for 500+ SKUs in a weekend. Conversion rate jumped 15%.",
        ],
        "ps_lines": [
            "We integrate with Shopify, WooCommerce, BigCommerce, and most e-commerce platforms.",
            "The average cart abandonment rate is 70%. Even recovering 10% more could mean thousands for {company_name}.",
            "No contracts — if you don't see measurable revenue recovery in 30 days, you don't pay.",
            "We built this specifically for e-commerce — not a generic chatbot, but a revenue machine.",
        ],
        "automations": [
            "AI abandoned cart recovery sequences",
            "automated customer support (24/7)",
            "product description generation at scale",
            "personalized product recommendations",
            "post-purchase upsell automation",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for e-commerce brands (limited spots)",
                "{company_name} — recover $45K/month in abandoned carts?",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

Built something for brands like {company_name} — the AI Growth Engine:

→ Recovers abandoned carts with AI-powered sequences
→ Handles 80% of customer support automatically (24/7)
→ Generates product descriptions at scale
→ Personalizes recommendations based on browsing behavior

One brand recovered $45K/month in cart revenue and cut support tickets by 70%.

🛡️ 30-Day ROI Guarantee: save 15 hrs/week or $5K in pipeline, or full refund.

Only 5 spots this month: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

{sender_name}
{sender_company}""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # HOME SERVICES (Plumbers, HVAC, Electricians, Landscaping, etc.)
    # ═══════════════════════════════════════════════════════════════════
    "home services": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, how many emergency calls does {company_name} miss at night?",
                "Home service companies using AI are booking 40% more jobs",
                "{company_name} — customers are calling your competitors when you don't answer",
                "{first_name}, the easiest way to book more jobs without more marketing",
                "What if every call to {company_name} was answered instantly?",
            ],
            "body": """Hi {first_name},

When a homeowner has a plumbing emergency at 9pm, they're calling every company on Google until someone picks up. If {company_name} sends them to voicemail, they're calling your competitor next.

We build AI systems for home service companies that:

→ Answer every call 24/7 (captures emergencies, books estimates, handles questions)
→ Send automatic appointment reminders (reduce no-shows by 50%)
→ Follow up on estimates that haven't closed yet
→ Request Google reviews automatically after completed jobs

One HVAC company we work with went from missing 25+ calls/week to zero — and booked $18K/month in jobs they used to lose.

Worth a 15-minute chat to see if this could help {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Missed calls at {company_name}",
                "{first_name} — home services AI case study",
                "How companies like yours book 40% more jobs",
            ],
            "body": """Hi {first_name},

Quick follow-up — an HVAC company similar to {company_name} was losing 25+ calls/week to voicemail. Every missed call was a missed job.

We set up:
• AI phone answering (24/7, books appointments, captures emergencies)
• Automated estimate follow-up (converts more quotes to jobs)
• Appointment reminders (cut no-shows in half)
• Google review requests after every completed job

Result: $18K/month in new bookings they were previously losing, and their Google rating went from 4.1 to 4.7 stars.

If {company_name} misses calls or loses estimates, this is worth 15 minutes.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Last note — {company_name} bookings",
                "{first_name}, one more idea",
            ],
            "body": """Hi {first_name},

If {company_name} deals with:
❌ Missing calls when your crew is out on jobs
❌ Estimates going cold because nobody follows up
❌ Not enough Google reviews to stand out

We fix all three with AI built for home service companies.

If the timing's right: {calendar_link}

If not, all good. Keep up the great work.

{sender_name}""",
        },
        "case_studies": [
            "An HVAC company recovered $18K/month in lost bookings by answering every call with AI — even at 2am.",
            "We automated estimate follow-up for a plumbing company. Their close rate went from 35% to 55% without any extra sales effort.",
            "One landscaping company went from 3.8 to 4.8 Google stars in 90 days with automated review requests after every job.",
        ],
        "ps_lines": [
            "We integrate with ServiceTitan, Housecall Pro, Jobber, and most field service tools.",
            "Every missed call is a missed job — and your competitor just picked up the phone.",
            "No contracts — if you don't book more jobs in 30 days, you don't pay.",
            "We built this for service companies — it works whether you're a 3-person crew or a 50-truck operation.",
        ],
        "automations": [
            "24/7 AI phone answering and dispatch",
            "automated estimate follow-up",
            "appointment reminders",
            "Google review request automation",
            "seasonal maintenance campaign automation",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for home service companies (limited spots)",
                "{company_name} — stop losing jobs to missed calls",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

Built something for companies like {company_name} — the AI Growth Engine:

→ Answers every call 24/7 (captures emergencies, books estimates)
→ Follows up on estimates that haven't closed
→ Sends appointment reminders (cuts no-shows in half)
→ Requests Google reviews after every completed job

One HVAC company booked $18K/month in jobs they used to lose to voicemail.

🛡️ 30-Day ROI Guarantee: save 15 hrs/week or $5K in pipeline, or full refund.

Only 5 spots this month: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

{sender_name}
{sender_company}""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # PROPERTY MANAGEMENT
    # ═══════════════════════════════════════════════════════════════════
    "property management": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, your tenants shouldn't have to wait for maintenance",
                "How property managers are cutting response time by 80%",
                "{company_name} — AI can handle tenant requests while you sleep",
                "{first_name}, managing {company_name}'s properties just got easier",
                "The property managers keeping tenants happy (with less staff)",
            ],
            "body": """Hi {first_name},

Managing properties means managing a constant stream of tenant requests — maintenance, lease questions, noise complaints, lockouts. Most of it happens after hours, and most of it is repetitive.

We build AI systems for property management companies that:

→ Handle tenant requests 24/7 (maintenance tickets, common questions, emergency routing)
→ Automate lease renewal reminders and follow-ups
→ Screen prospective tenant inquiries and schedule showings
→ Send rent reminders and handle payment-related questions

One property management firm we work with manages 40% more units with the same team — AI handles the tenant communication, they handle the strategy.

Worth a 15-minute chat to see how this could work for {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Tenant management at {company_name}",
                "{first_name} — property management AI win",
            ],
            "body": """Hi {first_name},

Following up — a property management company like {company_name} was drowning in tenant calls. Maintenance requests, lease questions, lockouts — all handled manually by a 4-person team.

We automated:
• Tenant request intake and maintenance ticket creation (24/7)
• Lease renewal reminders (60-day, 30-day, 15-day sequences)
• Showing scheduling for vacant units
• Rent payment reminders and late notice follow-up

Result: They manage 40% more units without hiring, and tenant satisfaction scores jumped 25%.

If tenant communication is eating your team's time, 15 minutes could help.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Final note — {company_name}",
                "{first_name}, closing the loop on property AI",
            ],
            "body": """Hi {first_name},

If {company_name} deals with:
❌ After-hours tenant requests piling up
❌ Lease renewals falling through the cracks
❌ Staff stretched thin across too many units

We solve all three with AI built for property management.

If now's the time: {calendar_link}

If not, no worries at all. Best to the team.

{sender_name}""",
        },
        "case_studies": [
            "A property management firm manages 40% more units with the same team — AI handles tenant requests, maintenance tickets, and lease renewals.",
            "We automated showing scheduling for a PM company with 50+ vacant units. Occupancy rate improved from 88% to 96%.",
            "One firm reduced after-hours calls to staff by 85% — AI handles tenant requests and only escalates true emergencies.",
        ],
        "ps_lines": [
            "We integrate with AppFolio, Buildium, Yardi, and most property management platforms.",
            "Every vacant day costs money. Faster tenant response = higher occupancy = more revenue.",
            "No contracts — if you don't manage more efficiently in 30 days, you don't pay.",
        ],
        "automations": [
            "24/7 tenant request handling",
            "maintenance ticket automation",
            "lease renewal reminder sequences",
            "showing scheduling for vacant units",
            "rent reminder and late notice automation",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for property managers (limited spots)",
                "{company_name} — manage 40% more units without hiring",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

Built something for property management companies like {company_name} — the AI Growth Engine:

→ Handles tenant requests 24/7 (maintenance, questions, emergencies)
→ Automates lease renewal reminders and follow-ups
→ Screens prospective tenant inquiries and schedules showings
→ Sends rent reminders and handles payment questions

One PM firm manages 40% more units with the same team.

🛡️ 30-Day ROI Guarantee: save 15 hrs/week or $5K in pipeline, or full refund.

Only 5 spots this month: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

{sender_name}
{sender_company}""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # FINANCIAL ADVISORS
    # ═══════════════════════════════════════════════════════════════════
    "financial advisor": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, your best prospects need more than a quarterly email",
                "How advisors like you are nurturing 3x more prospects",
                "{company_name} — AI can handle the follow-up you don't have time for",
                "{first_name}, the advisors growing fastest aren't working harder",
                "What if {company_name}'s client communication ran itself?",
            ],
            "body": """Hi {first_name},

Most financial advisors I talk to have the same challenge: great at managing money, but no time to consistently follow up with prospects, nurture referrals, or stay in touch with every client.

We build AI systems for financial advisory practices that:

→ Nurture prospects with personalized, compliant content sequences
→ Automate client birthday/milestone outreach (the personal touches that build loyalty)
→ Schedule review meetings and send prep materials automatically
→ Generate compliant social content and newsletters

One advisor we work with grew their AUM by 25% in a year — not from more cold calls, but from consistently staying in front of their existing network with AI.

Worth a 15-minute conversation to see if this fits {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Client nurturing at {company_name}",
                "{first_name} — advisor AI case study",
            ],
            "body": """Hi {first_name},

Quick follow-up — an advisor like you was sitting on 300+ prospects and 150 clients but only had time to meaningfully communicate with maybe 50.

We set up:
• Automated prospect nurture (educational content, market updates, meeting invites)
• Client milestone outreach (birthdays, anniversaries, life events)
• Review meeting scheduling with auto-generated prep packets
• Compliant newsletter and social content generation

Result: 25% AUM growth in 12 months, all from better communication with existing relationships.

If {company_name} could stay in front of more people without more hours, this is worth a look.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Last thought — {company_name} growth",
                "{first_name}, final note",
            ],
            "body": """Hi {first_name},

If {company_name} struggles with:
❌ Too many prospects, not enough follow-up time
❌ Clients feeling forgotten between review meetings
❌ No consistent content or communication cadence

We solve all three with AI built for financial advisors — fully compliant.

If now's the time: {calendar_link}

If not, no pressure. Wishing you a great quarter.

{sender_name}""",
        },
        "case_studies": [
            "An advisor grew AUM by 25% in 12 months — AI nurtured 300+ prospects he didn't have time to contact manually.",
            "We automated client milestone outreach for an RIA. Client retention went from 92% to 98% — the personal touches matter.",
            "One advisory firm generates weekly compliant newsletters and social posts with AI. Their referral rate doubled.",
        ],
        "ps_lines": [
            "We build with compliance in mind — all content can be reviewed before sending.",
            "We integrate with Wealthbox, Redtail, Salesforce Financial, and most advisor CRMs.",
            "Your best growth opportunity isn't more leads — it's better communication with the 300+ people already in your network.",
            "No contracts — if you don't see measurable pipeline growth in 60 days, you don't pay.",
        ],
        "automations": [
            "automated prospect nurture sequences",
            "client milestone and birthday outreach",
            "review meeting scheduling and prep",
            "compliant content and newsletter generation",
            "referral request automation",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for financial advisors (limited spots)",
                "{company_name} — grow AUM 25% without more cold calls",
                "{first_name}, this AI offer pays for itself in 60 days (or it's free)",
            ],
            "body": """Hi {first_name},

Built something for advisory practices like {company_name} — the AI Growth Engine:

→ Nurtures prospects with personalized, compliant content sequences
→ Automates client birthday/milestone outreach
→ Schedules review meetings and sends prep materials automatically
→ Generates compliant social content and newsletters

One advisor grew AUM by 25% in a year — just from consistently staying in front of their network with AI.

🛡️ 30-Day ROI Guarantee: save 15 hrs/week or $5K in pipeline, or full refund.

Only 5 spots this month: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

{sender_name}
{sender_company}""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # AUTO DEALERSHIPS
    # ═══════════════════════════════════════════════════════════════════
    "auto dealer": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, your website leads are going cold in minutes",
                "How dealerships in {location} are selling 30% more cars",
                "{company_name} — what happens to a lead at 11pm on Saturday?",
                "{first_name}, the dealerships winning aren't spending more on ads",
                "Your internet leads need a response in 5 minutes. Are you hitting that?",
            ],
            "body": """Hi {first_name},

You probably spend a fortune driving traffic to {company_name}'s website. But here's the problem: most dealership leads come in after hours, and by morning, those buyers have already talked to 3 other dealerships.

We build AI systems for auto dealerships that:

→ Respond to every web lead within 2 minutes, 24/7
→ Answer vehicle availability, pricing, and trade-in questions instantly
→ Book test drives and showroom appointments automatically
→ Follow up on unsold leads with personalized sequences

One dealership we work with went from 12% internet lead conversion to 28% — same ad spend, same traffic, just faster and smarter follow-up.

Worth a 15-minute chat to see how this could work for {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Internet leads at {company_name}",
                "{first_name} — dealership AI case study",
                "How a dealership more than doubled their lead conversion",
            ],
            "body": """Hi {first_name},

Quick follow-up — a dealership like {company_name} was converting 12% of their internet leads. Most leads waited 4+ hours for a response, and by then they'd already visited another lot.

We set up:
• Instant AI response to every web lead (2 minutes, not 2 hours)
• Automated vehicle matching based on buyer preferences
• Test drive and appointment scheduling (synced to sales team calendars)
• 90-day follow-up sequences for leads not ready to buy yet

Result: Internet lead conversion went from 12% to 28%. That's 16 extra sales/month from the same ad budget.

If {company_name}'s internet leads aren't converting, 15 minutes could change the math.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Last note — {company_name} lead conversion",
                "{first_name}, final thought",
            ],
            "body": """Hi {first_name},

If {company_name} deals with:
❌ Internet leads going cold before sales calls them back
❌ Weekend/evening leads getting no response until Monday
❌ Sales team spending hours on tire-kickers instead of buyers

We fix all three with AI built for dealerships.

If now's the time: {calendar_link}

If not, no pressure. Hope you have a strong month on the lot.

{sender_name}""",
        },
        "case_studies": [
            "A dealership went from 12% to 28% internet lead conversion — AI responds to every lead in under 2 minutes, 24/7.",
            "We automated test drive scheduling for a multi-location dealer. They booked 40% more test drives without adding BDC staff.",
            "One dealer's 90-day AI follow-up sequence converts 8% of 'dead' leads into showroom visits. That's found money.",
        ],
        "ps_lines": [
            "We integrate with DealerSocket, VinSolutions, CDK, and most dealer CRMs.",
            "Every hour you wait to respond to an internet lead, your close rate drops by 50%. AI responds in 2 minutes.",
            "No contracts — if you don't sell more cars in 30 days, you don't pay.",
            "This isn't a chatbot — it's a digital BDC agent that works 24/7/365.",
        ],
        "automations": [
            "instant internet lead response (24/7)",
            "vehicle matching and availability checking",
            "test drive and appointment scheduling",
            "long-term lead nurture sequences",
            "service department follow-up and upsell",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for dealerships (limited spots)",
                "{company_name} — double your internet lead conversion",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

Built something for dealerships like {company_name} — the AI Growth Engine:

→ Responds to every web lead within 2 minutes, 24/7
→ Answers vehicle availability, pricing, and trade-in questions instantly
→ Books test drives and showroom appointments automatically
→ Follows up on unsold leads for 90 days

One dealership went from 12% to 28% internet lead conversion — same ad spend.

🛡️ 30-Day ROI Guarantee: save 15 hrs/week or $5K in pipeline, or full refund.

Only 5 spots this month: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

{sender_name}
{sender_company}""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # LOGISTICS / FREIGHT / TRUCKING
    # ═══════════════════════════════════════════════════════════════════
    "logistics": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, your dispatchers are doing work AI should handle",
                "How logistics companies are cutting admin time by 60%",
                "{company_name} — still tracking shipments manually?",
                "{first_name}, the logistics companies scaling fastest are automating this",
                "What if {company_name}'s customer updates sent themselves?",
            ],
            "body": """Hi {first_name},

In logistics, speed is everything — but most companies are still bogged down by manual tracking updates, dispatch coordination, and customer "where's my shipment?" calls.

We build AI systems for logistics companies that:

→ Send automatic shipment status updates to customers (they stop calling)
→ Automate dispatch coordination and route optimization
→ Process BOLs and shipping documents with AI data extraction
→ Handle carrier communication and rate quote requests

One logistics company we work with cut their customer service calls by 65% and their dispatch team handles 50% more loads per day — all with AI.

Worth a 15-minute chat to see how this applies to {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Operations at {company_name}",
                "{first_name} — logistics AI case study",
            ],
            "body": """Hi {first_name},

Quick follow-up — a logistics company like {company_name} was spending 40% of their team's time on customer status update calls and manual document processing.

We automated:
• Real-time shipment status updates to customers (automated notifications)
• BOL and document data extraction (AI reads and files everything)
• Carrier rate quote processing
• Dispatch coordination and load board management

Result: 65% fewer inbound calls, dispatch handles 50% more loads/day, and document processing went from hours to minutes.

If {company_name}'s team is buried in admin, this is worth a quick look.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Final note — {company_name} operations",
                "{first_name}, last thought",
            ],
            "body": """Hi {first_name},

If {company_name} deals with:
❌ Constant "where's my shipment?" calls
❌ Manual document processing eating up hours
❌ Dispatch overwhelmed with coordination

We fix all three with AI built for logistics.

If now's the time: {calendar_link}

If not, no pressure. Keep things moving.

{sender_name}""",
        },
        "case_studies": [
            "A logistics company cut customer service calls by 65% — AI sends automatic shipment status updates so customers stop calling.",
            "We automated document processing for a freight broker. BOLs and rate confirmations that took 20 minutes now take 2.",
            "One trucking company's dispatch team handles 50% more loads per day with AI coordination — same staff, more capacity.",
        ],
        "ps_lines": [
            "We integrate with most TMS platforms, load boards, and shipping APIs.",
            "Every customer call about shipment status costs you $5-15 in staff time. AI eliminates 65% of those calls.",
            "No contracts — if your operations aren't more efficient in 30 days, you don't pay.",
        ],
        "automations": [
            "automated shipment status updates",
            "BOL and document data extraction",
            "dispatch coordination automation",
            "carrier rate quote processing",
            "customer communication automation",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for logistics companies (limited spots)",
                "{company_name} — cut customer service calls by 65%",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

Built something for logistics companies like {company_name} — the AI Growth Engine:

→ Sends automatic shipment status updates (customers stop calling)
→ Automates dispatch coordination and route optimization
→ Processes BOLs and shipping documents with AI
→ Handles carrier communication and rate quotes

One company cut customer service calls by 65% and dispatch handles 50% more loads/day.

🛡️ 30-Day ROI Guarantee: save 15 hrs/week or $5K in pipeline, or full refund.

Only 5 spots this month: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

{sender_name}
{sender_company}""",
        },
    },

    # ═══════════════════════════════════════════════════════════════════
    # SAAS STARTUPS
    # ═══════════════════════════════════════════════════════════════════
    "saas": {
        "cold_intro": {
            "subject_lines": [
                "{first_name}, your support team is your biggest bottleneck",
                "How SaaS companies are scaling support without scaling headcount",
                "{company_name} — AI can handle 80% of your support tickets",
                "{first_name}, the SaaS companies growing fastest automate this",
                "What if {company_name}'s onboarding ran itself?",
            ],
            "body": """Hi {first_name},

Scaling a SaaS product is exciting until your support tickets scale with it. Most growing SaaS companies hit a wall where they're hiring support agents just to keep up with "how do I...?" questions.

We build AI systems for SaaS companies that:

→ Handle 80% of support tickets automatically (how-to's, billing, account issues)
→ Onboard new users with personalized AI-guided walkthroughs
→ Identify churn signals and trigger retention workflows automatically
→ Generate help docs and knowledge base articles from support patterns

One SaaS company we work with scaled from 1,000 to 10,000 users without adding a single support hire — AI handles the volume, humans handle the complex stuff.

Worth a 15-minute chat to see if this fits {company_name}?

{calendar_link}

Best,
{sender_name}
{sender_company}

P.S. {ps_line}""",
        },
        "follow_up_1": {
            "subject_lines": [
                "Re: Support scaling at {company_name}",
                "{first_name} — SaaS AI case study",
                "How a SaaS scaled 10x without hiring support",
            ],
            "body": """Hi {first_name},

Quick follow-up — a SaaS company like {company_name} was getting 500+ support tickets/week and their 3-person team couldn't keep up. Response times were slipping, and churn was climbing.

We set up:
• AI support agent (handles how-to's, billing, account questions — 80% of volume)
• Automated user onboarding (personalized walkthroughs based on use case)
• Churn prediction and automated retention triggers
• Auto-generated knowledge base from common support patterns

Result: 10x user growth, same support team, 95% customer satisfaction score.

If {company_name} is scaling and support is becoming a bottleneck, this is worth 15 minutes.

{calendar_link}

{sender_name}""",
        },
        "follow_up_2": {
            "subject_lines": [
                "Last note — {company_name} support",
                "{first_name}, final thought on scaling",
            ],
            "body": """Hi {first_name},

If {company_name} deals with:
❌ Support tickets growing faster than your team
❌ Users churning because onboarding is confusing
❌ Repetitive questions eating up engineering time

We fix all three with AI built for SaaS.

If now's the time: {calendar_link}

If not, no pressure. Keep building.

{sender_name}""",
        },
        "case_studies": [
            "A SaaS company scaled from 1,000 to 10,000 users without adding support staff — AI handles 80% of tickets automatically.",
            "We reduced churn by 30% for a B2B SaaS by identifying at-risk users and triggering automated retention workflows.",
            "One SaaS startup's onboarding completion rate went from 45% to 85% with AI-guided walkthroughs — activation skyrocketed.",
        ],
        "ps_lines": [
            "We integrate with Intercom, Zendesk, Freshdesk, and most support platforms.",
            "Every support ticket costs $15-25 to resolve manually. AI brings that to near-zero for 80% of your volume.",
            "No contracts — if your support metrics don't improve in 30 days, you don't pay.",
            "We built this because we're a SaaS company too — we know the scaling pain.",
        ],
        "automations": [
            "AI support ticket resolution",
            "automated user onboarding",
            "churn prediction and retention workflows",
            "knowledge base generation",
            "usage analytics and health scoring",
        ],
        "killer_offer": {
            "subject_lines": [
                "{first_name}, we're guaranteeing results for SaaS companies (limited spots)",
                "{company_name} — scale 10x without scaling support",
                "{first_name}, this AI offer pays for itself in 30 days (or it's free)",
            ],
            "body": """Hi {first_name},

Built something for SaaS companies like {company_name} — the AI Growth Engine:

→ Handles 80% of support tickets automatically
→ Onboards new users with personalized AI walkthroughs
→ Identifies churn signals and triggers retention workflows
→ Generates help docs from support patterns

One SaaS scaled from 1,000 to 10,000 users without adding a single support hire.

🛡️ 30-Day ROI Guarantee: save 15 hrs/week or $5K in pipeline, or full refund.

Only 5 spots this month: https://sm-marketing-tau.vercel.app/offer

Or grab 15 minutes: {calendar_link}

{sender_name}
{sender_company}""",
        },
    },
}


# ─── INDUSTRY MATCHING ─────────────────────────────────────────────────────────

INDUSTRY_KEYWORDS = {
    "dental": ["dental", "dentist", "orthodont", "oral surgery", "periodon"],
    "insurance": ["insurance", "underwrite", "brokerage", "indemnity"],
    "real estate": ["real estate", "realty", "realtor", "property sale", "brokerage house"],
    "law firm": ["law firm", "attorney", "lawyer", "legal", "solicitor", "barrister"],
    "accounting": ["accounting", "accountant", "cpa", "bookkeep", "tax prep", "audit firm"],
    "medical": ["medical", "clinic", "healthcare", "physician", "doctor", "hospital", "urgent care", "family practice"],
    "marketing": ["marketing agency", "digital agency", "advertising agency", "media agency", "creative agency", "pr agency"],
    "recruiting": ["recruiting", "staffing", "talent", "headhunt", "employment agency", "hr consulting"],
    "e-commerce": ["e-commerce", "ecommerce", "online store", "online retail", "shopify", "amazon seller"],
    "home services": ["plumb", "hvac", "electric", "landscap", "roofing", "cleaning", "pest control", "painting", "handyman", "contractor", "remodel"],
    "property management": ["property management", "apartment management", "rental management", "hoa management"],
    "financial advisor": ["financial advisor", "financial planner", "wealth management", "investment advisor", "ria", "cfp"],
    "auto dealer": ["auto dealer", "car dealer", "dealership", "motor", "automotive sales"],
    "logistics": ["logistics", "freight", "trucking", "shipping", "warehousing", "supply chain", "courier", "delivery"],
    "saas": ["saas", "software as a service", "cloud software", "tech startup", "b2b software"],
}


def match_industry(industry_text):
    """
    Match a lead's industry text to our template library.
    Returns the template key or None if no match.
    """
    if not industry_text:
        return None

    industry_lower = industry_text.lower()

    # Direct key match first
    for key in INDUSTRY_TEMPLATES:
        if key in industry_lower:
            return key

    # Keyword matching
    for key, keywords in INDUSTRY_KEYWORDS.items():
        for kw in keywords:
            if kw in industry_lower:
                return key

    return None


def get_industry_template(industry_text, template_type="cold_intro"):
    """
    Get the right industry-specific template for a lead.
    For cold_intro: uses v2 short templates (higher conversion).
    For follow-ups: uses original templates.
    Falls back to generic if no match found.
    """
    matched = match_industry(industry_text)

    if matched:
        # For cold_intro, prefer v2 short templates
        if template_type == "cold_intro":
            try:
                from modules.email_templates_v2 import INDUSTRY_TEMPLATES_V2
                if matched in INDUSTRY_TEMPLATES_V2:
                    v2_data = INDUSTRY_TEMPLATES_V2[matched]
                    v2_template = v2_data.get(template_type)
                    if v2_template:
                        # Get supporting data from original templates
                        orig_data = INDUSTRY_TEMPLATES.get(matched, {})
                        return {
                            "template": v2_template,
                            "case_studies": orig_data.get("case_studies", []),
                            "ps_lines": orig_data.get("ps_lines", []),
                            "automations": orig_data.get("automations", []),
                            "matched_industry": matched + "_v2",
                        }
            except ImportError:
                pass  # Fall through to original

        # Use original templates for follow-ups or if v2 not available
        if matched in INDUSTRY_TEMPLATES:
            industry_data = INDUSTRY_TEMPLATES[matched]
            template = industry_data.get(template_type)
            if template:
                return {
                    "template": template,
                    "case_studies": industry_data.get("case_studies", []),
                    "ps_lines": industry_data.get("ps_lines", []),
                    "automations": industry_data.get("automations", []),
                    "matched_industry": matched,
                }

    # No match — return None to fall back to generic
    return None


# ─── BREAKUP TEMPLATE (universal) ──────────────────────────────────────────────

BREAKUP_TEMPLATE = {
    "subject_lines": [
        "Closing the loop — {company_name}",
        "{first_name}, should I close your file?",
    ],
    "body": """Hi {first_name},

I've reached out a couple of times about AI automation for {company_name} and haven't heard back — totally understand if the timing isn't right.

I'll close your file for now, but if you ever want to explore how AI could save {company_name} time and money, just reply to this email.

All the best,
{sender_name}
{sender_company}""",
}
