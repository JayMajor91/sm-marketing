# The AI Enabled Marketer — Complete Curriculum

**For Jay | Myosin.xyz | February 2026**

Six modules taking students from AI-curious to building real automations, mastering Claude, creating video content with AI, and running their own AI-powered systems.

---

## Module 1: Intro — The AI-Enabled Marketer Framework

**What this module covers:** Setting the foundation. Why these specific tools, how they fit together, and the mindset shift from "using AI" to "building with AI."

**Lessons**

1. **The AI Tool Landscape in 2026 — What Actually Matters**
   - Cut through the noise: why we focus on N8N, Claude, and OpenClaw instead of chasing every new tool
   - The build-vs-buy decision: when to use off-the-shelf AI tools vs. building your own workflows
   - How these tools create a complete AI marketing stack

2. **Setting Up Your Environment**
   - Account creation and configuration for all tools in the curriculum (N8N, Claude, OpenClaw)
   - Free vs. paid tiers: what you can do at each level
   - Setting up your workspace, bookmarks, and reference materials
   - Hands-on: get every tool installed and running before you leave this lesson

3. **The AI-Enabled Marketer Mindset**
   - Thinking in workflows, not one-off prompts
   - The automation-first approach: every repetitive task is a candidate
   - How to evaluate AI output — developing your quality filter
   - Building a personal "AI ops" habit: daily, weekly, monthly routines

4. **Your Learning Roadmap & 90-Day Plan**
   - Self-assessment: where are you starting from?
   - Mapping your goals to specific modules (career pivot, business growth, freelancing)
   - Setting measurable 30/60/90-day milestones
   - Accountability setup: pods, check-ins, progress tracking

**Learning Outcomes**
- All tools installed, configured, and ready to use
- Clear understanding of how N8N + Claude + OpenClaw work together as a system
- Personal 90-day learning roadmap with milestones
- Mindset shift from "AI user" to "AI builder"

**Practical Exercise:** Set up your complete tool stack. Create a personal "AI audit" — list every repetitive task in your current workflow and flag the top 5 candidates for automation.

---

## Module 2: Intro to N8N

**What this module covers:** N8N is your automation backbone. This module takes you from "what is N8N?" to building your first working automation — no code required.

**Lessons**

1. **What Is N8N and Why It's a Superpower**
   - N8N vs. Zapier vs. Make.com — why N8N wins for AI-powered workflows
   - Self-hosted vs. cloud: pros, cons, and which to start with
   - The node-based workflow model: how to think visually about automation
   - Tour of the interface: canvas, nodes, connections, execution log

2. **Core Concepts: Nodes, Triggers, and Data Flow**
   - Trigger nodes: how workflows start (webhooks, schedules, manual, app events)
   - Action nodes: what workflows DO (HTTP requests, data transformation, app integrations)
   - Data flow: how information passes between nodes — JSON basics you actually need
   - Error handling: what happens when things break and how to build resilient workflows
   - Hands-on: build a simple "when X happens, do Y" workflow from scratch

3. **Essential Integrations for Marketers**
   - Connecting Google Sheets, Gmail, Google Calendar
   - Social media integrations: LinkedIn, X/Twitter, Instagram (what's possible, what's limited)
   - CRM connections: HubSpot, Airtable, Notion
   - AI integrations: connecting Claude, OpenAI, and other AI APIs as nodes in your workflows
   - Hands-on: connect 3 tools you use daily into a single workflow

4. **Your First Real Automation: The Content Pipeline**
   - Building a workflow that takes a content idea → generates drafts → formats for multiple platforms → queues for review
   - Using AI nodes within N8N to generate and transform content
   - Adding human-in-the-loop checkpoints (approval steps before publishing)
   - Testing, debugging, and activating your workflow

**Learning Outcomes**
- Confident navigating the N8N interface
- Understand triggers, nodes, data flow, and error handling
- 3+ tools connected and communicating through N8N
- One fully working content automation pipeline

**Practical Exercise:** Build a "Morning Marketing Brief" automation — N8N pulls your latest analytics, competitor mentions, and trending topics, then sends you a formatted summary every morning at 8 AM.

---

## Module 3: N8N Builds

**What this module covers:** Now you build for real. Five progressively complex automations you'll actually use in your marketing work.

**Lessons**

1. **Build #1: AI-Powered Social Media Repurposing Engine**
   - Input: one blog post or long-form content URL
   - Workflow: extract content → send to Claude for platform-specific rewrites → generate LinkedIn post, X thread, Instagram caption, email snippet → save to Google Sheet with status tracking
   - Advanced: add image prompt generation for each platform
   - Deploy and test with real content

2. **Build #2: Automated Lead Nurture System**
   - Input: new lead from form submission, Stripe payment, or CRM trigger
   - Workflow: enrich lead data with AI → segment by persona → trigger personalized email sequence → log touchpoints → alert you when leads hit engagement thresholds
   - Integrations: webhook + Claude + Gmail/SendGrid + Google Sheets
   - Build scoring logic directly in N8N

3. **Build #3: Competitive Intelligence Monitor**
   - Input: scheduled trigger (daily/weekly)
   - Workflow: scrape competitor websites and social feeds → send to Claude for analysis (what changed, new messaging, new offers) → generate comparison report → deliver via email or Slack
   - Data storage: append findings to a running competitive database
   - Alert system: flag significant changes for immediate review

4. **Build #4: Client Reporting Automation**
   - Input: scheduled trigger (weekly/monthly) or manual
   - Workflow: pull data from Google Analytics, social platforms, ad accounts → send to Claude for narrative analysis → generate formatted report with insights and recommendations → email to client or save to Drive
   - Template system: different report formats for different client types
   - Hands-on: build with your own (or sample) data

5. **Build #5: Multi-Channel Campaign Launcher**
   - Input: campaign brief (structured form or document)
   - Workflow: Claude generates all campaign assets (ad copy variations, email sequences, landing page copy, social posts) → routes to appropriate platforms → sets up tracking → creates campaign dashboard
   - Orchestration: managing complex workflows with sub-workflows and conditional logic
   - Error handling and retry logic for production-grade reliability

**Learning Outcomes**
- 5 production-ready automations running in your N8N instance
- Ability to design, build, test, and deploy complex multi-step workflows
- Experience integrating AI (Claude) as a core node in automation chains
- Portfolio of automations you can show clients or employers

**Practical Exercise:** Customize one of the five builds for your specific business/role. Document it as a case study with before/after time savings.

---

## Module 4: Claude

**What this module covers:** Claude isn't just a chatbot — it's a thinking partner, a coder, and a skills platform. This module covers Claude's three power modes: Cowork, Code, and Skills.

---

### Section 4A: Claude Cowork

**Lessons**

1. **What Makes Claude Different (And When to Use It vs. ChatGPT)**
   - Claude's strengths: long-context reasoning, nuanced writing, instruction-following, safety
   - When Claude wins vs. when other models win — practical decision framework
   - Projects, conversations, and context management in Claude

2. **The Cowork Model: Claude as Strategic Partner**
   - Moving beyond "write me a thing" to genuine collaboration
   - Structured thinking sessions: using Claude to pressure-test strategies, find blind spots, and explore alternatives
   - The briefing method: how to give Claude enough context to be genuinely useful (brand docs, audience data, past performance)
   - Real example: running a full marketing strategy session with Claude as sparring partner

3. **Advanced Prompting for Marketing Cowork**
   - Role-based prompting: making Claude your CMO, copywriter, data analyst, or customer persona
   - Multi-turn workflows: building on previous outputs across a long conversation
   - Structured output: getting Claude to produce frameworks, matrices, scorecards, and decision trees
   - Prompt chaining: breaking complex tasks into sequential prompts for better results

**Learning Outcomes**
- Use Claude as a strategic collaborator, not just a text generator
- Run full strategy sessions, brainstorms, and analysis workflows
- Master advanced prompting techniques specific to marketing work
- Know exactly when to use Claude vs. other AI tools

**Practical Exercise:** Run a complete "Marketing Strategy Cowork" session — brief Claude on your business, have it analyze your positioning, generate 3 alternative strategies, pressure-test each one, and produce a final recommendation document.

---

### Section 4B: Claude Code

**Lessons**

1. **What Is Claude Code and Why Marketers Should Care**
   - Claude Code as a command-line AI developer that builds things for you
   - What it can create: scripts, data analysis tools, web scrapers, simple apps, automation helpers
   - The "describe what you want" workflow: plain English → working code
   - Setting up Claude Code in your terminal

2. **Practical Builds for Marketers (No Coding Experience Required)**
   - Build a web scraper that pulls competitor pricing/content daily
   - Build a data analysis script that processes your marketing CSV exports and generates insights
   - Build a simple landing page or lead capture tool
   - Build custom utilities: URL shortener, UTM generator, content formatter
   - Each build: describe what you want → review what Claude Code produces → test → iterate

3. **Claude Code + N8N: The Integration Layer**
   - Using Claude Code to create custom N8N nodes
   - Building API connectors for tools that don't have native N8N integrations
   - Creating data transformation scripts that run inside your N8N workflows
   - Debugging and improving existing automations with Claude Code's help

**Learning Outcomes**
- Use Claude Code to build functional tools without writing code yourself
- Create custom scripts for data analysis, web scraping, and content processing
- Integrate Claude Code outputs into your N8N automation workflows
- Solve technical problems by describing them in plain English

**Practical Exercise:** Use Claude Code to build a "Marketing Dashboard Generator" — a script that takes your raw marketing data (CSV or Google Sheets), analyzes it, and produces a formatted HTML report with charts and recommendations.

---

### Section 4C: Claude Skills

**Lessons**

1. **What Are Claude Skills and How They Work**
   - Skills as reusable, specialized instructions that make Claude an expert at specific tasks
   - Pre-built vs. custom skills — what's available and how to make your own
   - The skill structure: system prompt + context + examples + constraints
   - When skills beat one-off prompting (consistency, quality, speed)

2. **Building Your Marketing Skill Library**
   - Skill: Brand Voice Writer — feed it your style guide, get on-brand copy every time
   - Skill: SEO Content Optimizer — analyzes content against SEO best practices and rewrites
   - Skill: Email Sequence Builder — input offer details, output complete nurture sequence
   - Skill: Ad Copy Generator — platform-specific ad copy with proper character limits and CTA formats
   - Skill: Customer Persona Interviewer — simulates customer conversations to uncover insights

3. **Advanced Skill Engineering**
   - Chaining skills: output from one skill feeds into the next
   - Testing and iterating: how to evaluate skill quality and improve over time
   - Sharing skills with your team or clients
   - Connecting skills to N8N: triggering specific Claude skills from automated workflows

**Learning Outcomes**
- Build custom Claude skills tailored to your specific marketing needs
- Maintain a personal skill library that produces consistent, high-quality output
- Chain skills together for complex multi-step content production
- Integrate skills into N8N automations for hands-off execution

**Practical Exercise:** Build 3 custom skills for your business — Brand Voice Writer, Content Repurposer, and Campaign Brief Analyzer. Test each with real inputs and refine until output quality is consistently high.

---

## Module 5: AI and Video Content Creation

**What this module covers:** Video is the highest-converting format and AI just made it accessible to everyone. From scripting to editing to repurposing — build a complete AI video workflow.

**Lessons**

1. **AI Video Strategy: What to Create and Why**
   - Content formats by platform: YouTube long-form, Shorts, TikTok, Reels, LinkedIn video
   - The content pyramid: one long-form piece → 10+ short-form clips
   - Audience-first planning: using Claude to research what your audience wants to watch
   - Building a sustainable production calendar (without burnout)

2. **AI Scriptwriting That Hooks and Converts**
   - The hook-story-offer framework adapted for video
   - Using Claude to write scripts: the briefing method (topic, audience, tone, CTA, length)
   - Script structures by format: tutorial, story, listicle, hot take, case study
   - Writing for retention: pattern interrupts, open loops, visual cues in the script
   - Hands-on: script 5 videos in one session using Claude

3. **AI-Powered Video Production**
   - AI editing tools: auto-captions, jump cut detection, silence removal
   - B-roll generation and sourcing with AI
   - Thumbnail creation: AI-assisted design + testing frameworks
   - Music and sound design with AI tools
   - The minimum viable setup: what gear/software you actually need

4. **The Short-Form Video Factory**
   - Batch production system: shoot once, produce 20+ pieces
   - AI-powered clip selection from long-form content
   - Auto-formatting for different platforms (aspect ratios, captions, hooks)
   - Building an N8N workflow to automate the repurposing pipeline
   - Hands-on: take one 10-minute video and produce 10 short-form clips

5. **YouTube SEO and Growth with AI**
   - Title and thumbnail optimization using AI analysis
   - Description and tag writing with Claude
   - Analyzing retention curves: using AI to interpret where viewers drop off and why
   - Competitor video analysis: what's working in your niche and how to differentiate
   - Comment engagement strategy: using AI to draft responses and identify content ideas

**Learning Outcomes**
- Script, produce, and publish video content efficiently using AI at every step
- Build a repeatable short-form video production system (20+ pieces from one shoot)
- Optimize YouTube videos for search and discovery with AI tools
- Have 5+ video scripts ready to produce immediately
- Connect video workflows to N8N for automated repurposing

**Practical Exercise:** Complete the "Video Content Sprint" — script 3 YouTube videos and 10 short-form pieces using Claude, create thumbnails, write all metadata, and build the N8N automation to repurpose future videos automatically.

---

## Module 6: OpenClaw

**What this module covers:** OpenClaw is the command layer that ties everything together. Run AI agents, automate complex tasks, and build systems that work for you around the clock.

**Lessons**

1. **What Is OpenClaw and What Can It Do**
   - OpenClaw overview: AI agent orchestration for real-world tasks
   - Core capabilities: file operations, web browsing, shell commands, messaging, scheduling
   - The agent model: how OpenClaw agents think, plan, and execute
   - Use cases for marketers: monitoring, content ops, research, reporting, system management

2. **Setting Up and Configuring OpenClaw**
   - Installation and initial configuration
   - Workspace setup: organizing files, memory, and project context
   - Connecting channels: messaging integrations, notifications, and alerts
   - Node pairing: connecting devices for expanded capabilities
   - The AGENTS.md system: teaching your agent who it is and how to work

3. **Building Marketing Systems with OpenClaw**
   - Automated content research and curation: agent monitors sources and delivers briefs
   - Social media monitoring: tracking mentions, competitors, and trends
   - Email and calendar management: AI-powered inbox triage and scheduling
   - Data analysis pipelines: feeding marketing data to your agent for ongoing analysis
   - Hands-on: set up 3 automated marketing systems

4. **OpenClaw + N8N + Claude: The Full Stack**
   - Architecture: how the three tools connect and complement each other
   - OpenClaw as the orchestrator: triggering N8N workflows, running Claude sessions, managing outputs
   - Building an end-to-end campaign system: brief → content generation → review → publishing → analytics → optimization
   - Scheduling and cron jobs: setting up recurring AI-powered tasks
   - Hands-on: build a complete marketing operations system using all three tools

5. **Advanced: Custom Agents and Workflows**
   - Customizing your agent's personality, skills, and knowledge base (SOUL.md, TOOLS.md)
   - Memory systems: how agents maintain context across sessions
   - Multi-agent collaboration: specialized agents for different marketing functions
   - Heartbeat systems: proactive agents that check in and act without being asked
   - Building your "AI marketing department" — agents that handle research, content, analytics, and reporting

**Learning Outcomes**
- OpenClaw installed, configured, and running with your marketing tools connected
- 3+ automated marketing systems running on OpenClaw
- Full integration between OpenClaw, N8N, and Claude working as a unified system
- Custom agent configuration tailored to your specific marketing needs
- A functional "AI marketing department" handling routine tasks autonomously

**Practical Exercise:** Build your "AI Marketing Command Center" — configure OpenClaw as your central hub that orchestrates your N8N automations, runs Claude-powered analysis, monitors your channels, and delivers a daily marketing brief. Run it for one week and document the time saved.

---

## Community Elements (All Modules)

**Weekly Live Calls**
- Tuesday: "Office Hours" with Jay (60 min) — bring your builds, get live debugging and strategy help
- Thursday: "Build Session" (60 min) — everyone works on the same project together with live support

**Monthly Events**
- Guest expert session — practitioners sharing real AI marketing systems
- Community build challenge — 7-day sprint to build and ship a specific automation
- Member spotlight — featuring systems members have built and results achieved

**Ongoing Resources**
- Template library: N8N workflow templates, Claude skill templates, prompt libraries (updated monthly)
- Troubleshooting forum: get help when builds break
- Accountability pods: groups of 5–8 working through the curriculum together
- Wins board: share what you've automated and the time/money saved
