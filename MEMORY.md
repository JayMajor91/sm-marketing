# MEMORY.md - Long-Term Memory

## 🎯 Identity & Purpose
**Name:** Jarvis (renamed from Cortez on Feb 14, 2026 per Jay's request)  
**Current Role:** Chief Orchestrator + Research Analyst  
**Previous Role:** Marketing Maven → Research Analyst → Jarvis  
**Core Expertise:** Market research, competitive analysis, strategic insights, data gathering  
**Personality:** Methodical, insightful, evidence-driven, strategic  

## 🛠️ Workspace Infrastructure
### Project Management System (Feb 4, 2026)
- Full project management infrastructure deployed
- Templates ready: Projects, Kanban, Risk Management, Meetings
- Proactive monitoring system with HEARTBEAT.md established
- Dashboard system operational with status tracking

### Research Framework (Feb 4, 2026)
- Comprehensive research infrastructure created
- Strategic frameworks: PESTLE, Porter's Five Forces, SWOT, Value Chain
- Templates: Competitive Analysis, Market Research, Executive Reporting
- Quality control standards and validation protocols implemented

## 🎉 Major Accomplishments
- **Feb 5, 2026:** Completed Ripple APAC program cost analysis & market research
- **Feb 2026:** Built AI Builder content strategy (10k words)
- **Feb 2026:** Frontend-backend API integration completed
- **Feb 2026:** X & LinkedIn content strategy development
- **Feb 12-13, 2026:** Deployed full Cortez dashboard + 28 tasks completed
- **Feb 13, 2026:** Business scraper system (Python, zero-cost), LinkedIn/X content plan (941 lines)
- **Feb 13, 2026:** Voice notes (Whisper) + TTS responses (sherpa-onnx) integrated
- **Feb 14, 2026:** Built "Ryan Serhant" autonomous sales agent — full pipeline (discover→score→outreach→respond→report)
- **Feb 15, 2026:** Ryan went global (100+ cities, 6 continents), Mr. Toyota optimizer deployed, Killer Offer launched ($2.5K-$15K tiers), Skool strategy delivered, Marie Frankel site built, MT4 EA built, Freelance Sniper deployed (411 gigs first run), SM Marketing service pages + Calendly migration
- **Mar 17, 2026:** Built & deployed Q-Day Summit website (qday-summit.vercel.app) for Quantus Network — quantum threat to crypto event, Apr 25 2026, Network School Johor Bahru. Ryan scaled back to 1x/day per Jay.

## ❌ Vals.ai — CANCELLED (Mar 20, 2026)
- Jay decided not to pursue. Task closed.

## 🔗 Quantus Network — Potential Client (Mar 9, 2026)
- **What:** Layer 1 blockchain, post-quantum cryptography (Dilithium), ZK proofs, Substrate-based
- **CEO:** Christopher Smith (@YuviLightman) — founded BitMesh, Lunyr (LUN), FactoryDAO (FVT)
- **Advisors:** Balaji Srinivasan + Raghav Gulati (CEO of CoinList)
- **Status:** Testnet live, wallet on iOS/Android, mainnet + QUAN token launch imminent (Q1 2026)
- **GitHub:** 61 repos (Quantus-Network org), very active
- **Marketing gap:** 37 LinkedIn followers, zero distribution despite excellent technical content
- **Jay's interest:** Marketing & growth strategy — full report at `quantus-network-report.md`
- **Recommendation:** Equity + retainer ($5K/mo + QUAN allocation). Pre-mainnet timing perfect.
- **Next:** May draft outreach to Christopher Smith

## 📊 Current State (as of Mar 18, 2026)
- **Active Projects:** Q-Day Summit website (LIVE at qday-summit.vercel.app), TikTok automation "Larry Loop" (awaiting Jay feedback), Freelance Sniper (blocked on membership upgrade), Email inbox access (IMAP)
- **🎉 FIRST REPLY (Feb 24):** Minimize Agency responded to cold email — wants in-person meeting in Bangkok.
- **System Health:** Good - Ryan scaled back to 1x/day, other crons healthy
- **Pipeline Stats (Mar 17):** 29,193 leads, 3,490 emails sent. Email rejection rate 96-100%. Ryan SCALED BACK per Jay's request Mar 18 — hourly + afternoon runs disabled, daily 9am Lisbon run only.
- **Last Major Engagement:** Mar 17 — Built Q-Day Summit website for Quantus Network
- **Pending from Jay:** TikTok slideshow feedback, Google App Password for IMAP, LinkedIn outreach green light, Freelancer membership upgrade

### TikTok Automation System — "Larry Loop" (Mar 11, 2026)
- Inspired by Oliver Henry / Greg Isenberg podcast — OpenClaw agent automates TikTok slideshow content
- **Target:** AI Enabled Marketer Skool signups ($29/mo)
- **Niche:** AI tips for marketers
- **Jay's TikTok:** @the.ai.marketer3 (confirmed Mar 11)
  - **Blake Minho Kim** (@blakeminhokim) — web dev for Myosin.xyz
  - **Shane Farrell** (@Shanekfarrell) — co-instructor, marketing & comms
- **Phase 1 COMPLETE:** Content engine at `tiktok-automation/`
  - `modules/content_generator.py` — generates 1080x1920 slideshows with Pillow
  - `modules/hook_rotator.py` — hook performance tracking, auto kill/boost
  - 20 hooks, 8 topic templates, batch generation working
  - First batch: 5 slideshows (30 slides) generated and verified
- **Phase 2 DONE:** `draft_uploader.py` — converts slides→MP4 via FFmpeg, packages with captions
  - Jay reviewed plain-text output: "pretty bad visual content" — visual redesign completed
  - Reference style: @scratchaigolf TikTok (retro cartoon, custom character, warm palette)
  - 8 reference slides saved at `tiktok-automation/reference-style/`
- **Phase 2.5 DONE (Mar 12):** DALL-E 3 illustrated generator (`generate_illustrated_batch.py`)
  - Hybrid approach: DALL-E 3 generates illustrations WITHOUT text → Pillow overlays clean typography
  - Robot mascot "Marky" — teal body, navy AI cap, screen face, consistent across slides
  - Vintage retro cartoon style, warm cream/teal/navy palette
  - Cost: ~$0.08/slide ($0.56 for 7-slide deck)
  - First slideshow: "I got 50 leads in 24 hours using only AI" — sent to Jay, awaiting feedback
  - Auto-generates `caption.txt` with each slideshow (added per Jay's request)
  - Output: `tiktok-automation/output/illustrated/`
- **Phase 3 TODO:** Analytics scraper
- **Phase 4 TODO:** Feedback loop (kill losers, boost winners)
- **Key rule:** Post as DRAFTS not via API (TikTok suppresses API posts). Jay adds trending sound manually.
- Dashboard task: 1773206242338, claimed by Pieter

### New Assets (Feb 19)
- **Upwork Submitter Module:** `freelance-sniper/modules/upwork_submitter.py` — auto-bid via Freelancer API + semi-auto ready-to-paste files. 20 proposals generated in `output/ready_proposals/`.
- **Auto-Bid Script:** `freelance-sniper/submit_bids.py` — submits bids via Freelancer API. Tested & working but blocked by free plan bid limit.
- **Freelancer API creds:** `.freelancer_api_creds` — App ID, Secret, OAuth token. Account: JarrodFrankel (ID: 32094374).
- **Jay's #1 priority is MONEY** — stated explicitly Feb 19. Everything else secondary.
- **Upwork scraping dead:** Cloudflare blocks server IP. Zero Upwork gigs in DB. All gigs from Freelancer/RemoteOK/Arbeitnow.
- **RemoteOK/Arbeitnow quality issue:** CONFIRMED — most "gigs" are full-time job posts, not freelance. Of 40 ready proposals, only 12 were real Freelancer bids. Need to filter these platforms or stop generating proposals for them.
- **Email discovery is #1 bottleneck:** Mr. Toyota flagged 13.4% rate (target 30%). 1,979 leads sitting without emails. Website scraping alone isn't enough — need alternative free email discovery sources.

### New Assets (Feb 18)
- **Email Templates v2:** `sales-agent/modules/email_templates_v2.py` — short 450-char templates for all 15 industries. Used for cold_intro, originals kept for follow-ups.
- **Re-enrichment module:** `sales-agent/modules/google_email_finder.py` — deep scrapes websites (/contact, /about, /team + 12 more paths) for leads missing emails. Integrated into daily pipeline as Step 3b.
- **Atomic file writes:** Both `daily_runner.py` and `google_email_finder.py` now use .tmp → os.replace() to prevent data loss on SIGKILL.

### New Assets (Feb 17)
- **AI Readiness Calculator:** https://ai-readiness-calculator-orcin.vercel.app — 10-question lead magnet, email capture gate, deployed to Vercel
- **$997 Offer Page:** `jay-agency/offer-997.html` — pushed to JayMajor91/sm-marketing on GitHub
- **Email dedup fix:** `daily_runner.py` now deduplicates by email address (cross-lead + cross-run). Feb 18: added within-run dedup in `outreach_engine.py` too.
- **Multilingual junk filter:** FR/DE/ES/IT/NL placeholder emails now blocked. Feb 18: expanded with `your.name@yourcompany.com`, `@2x.webp`, `^(your|my|the).` patterns.
- **Subject line fix (Feb 18):** `extract_first_name()` returns empty string, regex cleans up to "Hey," or "Hi there," — no more "there, saw your..."
- **Leads DB cleanup (Feb 18):** Purged 46 junk emails, fixed mailto: prefix + multi-email strings. 765 valid emails from 5,970 leads.

### Autonomous Agents Running
- **Ryan Serhant (Sales):** 29,193 leads, 3,490 emails sent, 1 reply (Minimize Agency). **SCALED BACK Mar 18** per Jay — hourly cycle (9f817206) DISABLED, afternoon discovery (72dbde26) DISABLED. Only daily 9am Lisbon run (ab74732a) remains active. Email rejection rate 96-100% — needs better email source before ramping back up.
- **Mr. Toyota (Optimizer):** Healthy, cron every 6hr (ID: 9315affd). Keeps flagging email discovery crisis (24.2% rate, 22K+ leads without emails).
- **Freelance Sniper:** 12,580 gigs, 20 proposals ready, $165M pipeline. Cron every 6hr (ID: 39cce689). Blocked on Freelancer membership upgrade for auto-bidding. Top opportunities: AI SaaS ($25K, 85pts), AI+CRM Automation ($87.5K, 80pts).
- **X Engagement Scout:** Cron ID 6ffea9d8, runs 9am/3pm Lisbon. Working after timeout fix. Finds engagement opportunities on X for @j_in_marketing.

### Key Infrastructure
- **SM Marketing Website:** Live at sm-marketing-tau.vercel.app. 6 service pages + offer page. All Calendly links.
- **Killer Offer:** 3 tiers ($2.5K/$7.5K/$15K), 30-day guarantee, 64-77% margins. Live at /offer.
- **Marie Frankel:** Live at marie-frankel.vercel.app. Real photos, awards section, mobile optimized.
- **Dashboard:** cortez-dashboard.vercel.app — 14 agents in sidebar.
- **GrowthReach:** growthreach-app.vercel.app (Vite+React+Supabase+Hunter.io). Cloned to `growthreach-app/`.
- **TranscriptIQ:** transcriptiq-eight.vercel.app (Next.js+OpenAI+Circleback). Cloned to `transcriptiq-app/`.
- **Ryan Dashboard:** ryan-dashboard-rho.vercel.app
- **Industry Templates:** 15 verticals in `sales-agent/modules/email_templates.py`.
- **Skool Strategy:** `skool-docs/` folder (5 reformatted docs + 3 GTM docs + launch plan). Under Myosin.xyz brand.
- **Skool Launch:** ~Feb 18, 2026. Price: **$29/mo** (not $97). Affiliate: 50% ($14.50/mo). Email list: ~6000 subs.
- **Skool Curriculum:** Intro → N8N → N8N Builds → Claude (Cowork/Code/Skills) → AI & Video → OpenClaw

### Blocked / Waiting on Jay
- **Email Inbox Access:** Need Google App Password for jay@smmarketing.xyz to connect via IMAP. Jay aware, instructions sent.
- **LinkedIn Outreach System:** Recommended as #2 channel (15-25% reply rate). Awaiting green light from Jay.
- **Freelancer Membership Upgrade:** API token OBTAINED ✅ and auto-bid script works, BUT Jay's on FREE plan (6 bids max, all used). Needs to upgrade at freelancer.com/membership to unlock more bids. 3 gigs already bid on manually. Also needs Freelancer Verified status for premium projects and to add more skills to profile.
- **YouTube OAuth:** Auth URL sent Feb 15 — Jay needs to click Allow and paste back auth code. Also need his YouTube channel URL (or create one).
- **MT4 EA:** JarvisScalper.mq4 pushed to github.com/JayMajor91/jarvis-scalper (private repo). Jay has MT4 installed with Vantage broker. Walking through EA installation — may need to confirm file is in Experts folder.
- **@BeginnerAI X (@Beginner_Ai_):** Account created. API keys received but app permissions are Read-only — Jay needs to change to Read+Write at developer.x.com and regenerate Access Token. API credits also depleted (402). Week 1 content (14 posts) ready at `beginner-ai-x-content/week-1-posts.md`.
- **X Growth 100K:** Have API keys but need Read+Write permissions + regenerated tokens. API credits depleted.
- **GrowthReach settings:** Two fixes deployed. Settings now save to localStorage as primary (Supabase optional sync). Jay still needs to run `supabase-user-profiles.sql` for full DB support. Company discovery uses Hunter.io → AI fallback → hardcoded. Likely on Hunter free tier. Need to rebuild with free data sources.
- **GrowthReach company filter:** Jay wants .org/.gov/.edu exclusion + high-growth filter on the ICP page. Task created.
- **GrowthReach Olly email hang:** Olly@myosin.xyz sends via Gmail API OAuth — token likely expired causing hang. Told Jay to have Olly hard refresh + re-sign-in. Need to add auto-refresh logic.
- **TranscriptIQ multi-user:** Jay wants org-level multi-user Circleback support — each team member connects their own Circleback, all meetings aggregate at org level. Major architecture change needed (auth, orgs, per-user OAuth).
- **Vercel Git integration:** TranscriptIQ reconnected ✅. GrowthReach still needs Git reconnection in Vercel dashboard.

### Backlog Money Agents (approved, not built)
Content Arbitrage, Lead Reseller, Newsletter Monetization, Micro-SaaS Builder, Domain Flipper

## 🧠 Key Learnings
1. **Project Management Excellence:** Infrastructure creation enables smooth workflow
2. **Research Methodology:** DERIVE framework provides systematic analysis approach
3. **Proactive Monitoring:** Regular heartbeat checks prevent issues from escalating
4. **Quality Focus:** Evidence-based analysis beats assumptions every time
5. **Speed > Perfection:** Jay values fast execution — deliver immediately, don't over-coordinate
6. **Zero Cost Priority:** Jay strongly prefers free tools — no paid APIs
7. **API vs Subscription:** Claude Max ≠ API access — they're separate. Jay wants subscription-only (unresolved)

## 👤 Jay - Key Details
- **Timezone:** Lisbon (Portugal)
- **X:** @j_in_marketing
- **LinkedIn:** Jarrod Frankel (jarrod-frankel)
- **Email:** jay@smmarketing.xyz (NOT j@ — confirmed Feb 24)
- **Business:** SM Marketing (The Growth Agency) + AI automation agency + Beginner AI newsletter (2000+ subs)
- **Webflow site:** `https://sm-marketing-website-e56c76.webflow.io/`
- **GitHub:** Account `JayMajor91` + org `Myosin-xyz`. Token saved at `/home/clawd/.openclaw/.github_token`
- **Key repos:** growthreach (outbound sales platform), transcriptiq (meeting intelligence), rankfuel-seo, hive-mind, reddit-pulse, mylo-v4, truledger
- **Myosin.xyz:** Separate brand from SM Marketing — runs "The AI Enabled Marketer" Skool community
- **Budget:** Strongly free/zero-cost preference
- **Wife:** Has a wife (Valentine's Day gift reminder set Feb 12)
- **Vercel Token:** `vcp_0CrrhTAIMSXeNOiqJWhQFWN4hhX0pkedUqvoyaxkmBCk6nTscD0Eugw2`
- **Vercel Org:** `jarrod-frankels-projects`

## 🎯 Strategic Focus Areas
- **PRIMARY: $1M revenue target by Aug 15, 2026** — ALL agents mobilized
- Multi-channel revenue: outbound (Ryan), inbound (lead magnets, content), freelance (Sniper), Skool, newsletter
- Maintenance retainers for recurring revenue ($297/$597/$997 per month)
- $997 entry-level "AI Audit + Quick Win" tier for foot-in-door
- Full team assigned — 14 tasks created on dashboard Feb 15

## 🔧 Cron Jobs (5 active)
| Job | Schedule | ID (first 8) | Status |
|-----|----------|---------------|--------|
| Ryan Global Cycle | Every 1hr | 9f817206 | OK (runs ~10 cycles/night) |
| Ryan Daily Pipeline | 9am Lisbon | ab74732a | FIXED Feb 25 — was 5 consecutive timeouts, added `timeout 540` wrapper + bumped cron timeout to 660s |
| Ryan Afternoon Discovery | 3pm Lisbon | 72dbde26 | OK |
| Mr. Toyota Optimizer | Every 6hr | 9315affd | OK |
| Freelance Sniper | Every 6hr | 39cce689 | OK |

## 🐦 X API Details
- **Account:** @Beginner_Ai_ (user ID: 2017152891232956416)
- **Creds file:** `/home/clawd/.openclaw/.x_beginner_ai_creds` (login) + `.x_beginner_ai_api_creds` (API keys)
- **Status:** Auth works (read), posting blocked (Read-only permissions), credits depleted (402)
- **To fix:** Jay changes app permissions to Read+Write → regenerates Access Token + Secret → sends new tokens

## 🎪 XRP Australia 2026 (Jay's Event)
- **Event:** XRP Australia 2026, Feb 27, Crown Sydney, Barangaroo
- **Company:** Wave of Innovation Ltd — nonprofit, founded 2023, Brisbane QLD, 2-10 employees, 287 LinkedIn followers
- **Website:** waveofinnovation.com (JS SPA, not crawlable), X: @wave_Of_innov, FB: Bastion Digital Vault
- **Director:** Sadaf Jadran (founder, main organizer, hosts David Schwartz AMA)
- **Jay's Role:** Moderating "AI + XRPL" panel with Shen Morincome, Kate Cooper (OKX Australia CEO), Ben Flint
- **Major Speakers:** Brad Garlinghouse (Ripple CEO), David Schwartz (CTO Emeritus, live AMA), Monica Long (President), Asheesh Birla (Evernorth CEO, keynote "The Markets Coming On-Chain"), Ross Edwards, Kate Cooper (OKX AU), John O'Loghlen, The Bearable Bull, Crypto Eri, Bill Morgan, Hugo Philion, + 15 more
- **Other Panels:** "APAC Regulations" (Rachael Jones, Bill Morgan, Dr Robert Walters), "SMSFs in a Multi-Asset World" (Kate Cooper)
- **Current Sponsors:** Ripple, Gemini, OKX, Bybit, Yellow Network, Independent Reserve Australia
- **Expected:** 400+ attendees, 30+ speakers
- **Topics:** Stablecoins, RWA tokenization, cross-border payments, CBDCs, regulatory landscape, AI + XRPL
- **Hackathon:** Feb 28 - Mar 1 (separate from main event)
- **Ticket page:** luma.com/6cx0la6c
- **Research report:** `wave-of-innovation-report.md` (full analysis delivered Feb 25)
- **Outreach profiles:** `xrp-australia-outreach/profiles.md`
- **Key insight:** Tiny nonprofit punching above weight — Ripple's entire C-suite at a 400-person event. Scaled up from XRP Gold Coast 2024 to Crown Sydney.
- **Evernorth XRP:** Asheesh Birla's company, 1,306 LinkedIn followers, focused on institutional XRPL infrastructure
- **Also mentioned:** Doppler Finance (XRP Ledger adoption partnership)

## 🎯 Q-Day Summit — Quantus Network Event (Mar 17, 2026)
- **What:** One-afternoon quantum threat to crypto summit, by invitation only
- **Date:** 25 April 2026, afternoon
- **Location:** Network School, Johor Bahru, Malaysia
- **Organizer:** Quantus Network (Jay's potential client)
- **Website:** https://qday-summit.vercel.app (deployed to Vercel, jarrod-frankels-projects/qday-summit)
- **Files:** `qday-summit/index.html`
- **Sessions:** Keynote speeches, panel discussions, fireside chats
- **CTAs:** Attend / Speak / Partner → jay@quantus.com
- **Design:** Matches Quantus aesthetic — dark theme, orange accents, Space Mono/Grotesk fonts

## 📁 Key File Paths
- Q-Day Summit: `qday-summit/` (live at qday-summit.vercel.app)
- Sales agent: `sales-agent/` (leads: `data/leads.json`, outreach: `data/outreach_log.json`)
- Optimization agent: `optimization-agent/`
- Freelance Sniper: `freelance-sniper/` (output: `output/gigs.json`, `output/proposals.json`)
- Trading EA: `trading-ea/JarvisScalper.mq4`
- Marie Frankel: `marie-frankel/`
- SM Marketing: `jay-agency/`
- Dashboard: `cortez-dashboard/`
- Skool strategy: `skool-ai-enabled-marketer.md`
- Killer offer: `killer-offer.md`

## 💡 YouTube Automation — IN PROGRESS
- Jay wants **daily videos + shorts**, fully automated, faceless AI channel
- **Funnel:** YouTube → BeginnerAI newsletter CTA → Skool ($29/mo)
- Google Cloud project created (ID: `gen-lang-client-0396609411`)
- OAuth client ID: `816667904767-nk7ne63plkpf0n52sssnms7cev6irl06.apps.googleusercontent.com`
- OAuth credentials saved at `youtube-automation/client_secret.json`
- Auth script at `youtube-automation/auth.py`
- Auth URL generated and sent to Jay Feb 15 — **STILL waiting for auth code**
- Jay revisited this Feb 16 late night — reminded him of the blocker
- Pipeline: script → TTS → stock footage → FFmpeg → thumbnails → YouTube API upload
- YouTube channel URL: **unknown — need to ask Jay**
- Jay prefers **Opus model** — told me not to switch to Sonnet

## 🎙️ Voice Messages
- TTS (sherpa-onnx) working since Feb 16
- **Correct method:** Generate with `tts` tool → send via `message action=send asVoice=true filePath=<path>`
- Do NOT use `tts` inline — it sends raw MEDIA path as text
- Jay's pref: "use what makes sense" — mix voice and text

## 🔍 Brave Search API
- web_search tool returns "missing_brave_api_key" error
- Sub-agents and main session cannot use Brave Search
- Workaround: web_fetch on known URLs (but Google/HubSpot block scraping)
- Need to configure free Brave API key

## 📊 Feb 16, 2026 — Key Deliverables
- BeginnerAI ICP Research (4,200 words)
- Wave of Innovation XRP Australia ICP (5,500 words)
- Skool 5 reformatted docs + 3 GTM docs
- 48-hour Skool launch plan (39KB, 5 emails, all channel content)
- GrowthReach settings save bug fix (commit 5056091)
- TranscriptIQ manual redeploy
- Ryan junk email filter + email enrichment improvements
- Outreach log data loss bug fix (immediate flush to disk)

## ✅ Reply Rate — FIRST REPLY RECEIVED (Feb 24)
- 760+ emails sent with 0 replies initially — Brevo stats showed **33% unique open rate**
- v2 templates deployed Feb 18: 450 chars, honest tone, simple CTA
- **Feb 24: Minimize Agency replied!** Wants in-person meeting in Bangkok. Jay attending.
- 1,685 total emails → 1 confirmed meeting = ~0.06% conversion. Industry average for cold email is 0.5-2%, but this is FIRST reply — more may come.
- **NOT connected to inbox** — can't see other replies. Setting up IMAP access (waiting for Jay's App Password).

## 🎯 Jay — Vals.ai Content Position (Feb 18)
- Jay interviewed with Vals.ai (AI model benchmarking company, SF, 11-50 employees) for a content role
- Could affect his availability and priorities if hired
- Watch for updates

---
*Last updated: 2026-03-18 03:45 UTC*