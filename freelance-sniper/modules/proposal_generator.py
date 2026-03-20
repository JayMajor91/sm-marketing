"""
Proposal Generator Module — Creates personalized proposals for each gig
"""
import json
import os
import re
from datetime import datetime
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import PROFILE, PROPOSAL_TEMPLATES, TARGET_SKILLS, PROPOSALS_LOG, OUTPUT_DIR


def ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def detect_category(gig):
    """Detect which proposal template to use based on gig content"""
    text = f"{gig.get('title', '')} {gig.get('description', '')}".lower()
    
    if any(w in text for w in ["chatbot", "chat bot", "conversational", "bot development"]):
        return "chatbot"
    elif any(w in text for w in ["lead gen", "lead generation", "outbound", "cold email", "prospecting"]):
        return "lead_gen"
    elif any(w in text for w in ["consulting", "consultant", "strategy", "advice", "audit"]):
        return "ai_consulting"
    elif any(w in text for w in ["automat", "workflow", "zapier", "make.com", "n8n", "integration"]):
        return "automation"
    else:
        return "general"


def extract_client_needs(gig):
    """Extract specific needs from the gig description"""
    text = f"{gig.get('title', '')} {gig.get('description', '')}".lower()
    needs = []
    
    need_patterns = {
        "chatbot": ["AI chatbot", "customer support bot", "conversational AI"],
        "automation": ["workflow automation", "process automation", "task automation"],
        "integration": ["API integration", "system integration", "tool integration"],
        "lead_gen": ["lead generation", "prospect finding", "outbound system"],
        "voice_ai": ["voice AI", "voice agent", "phone bot", "IVR"],
        "scraping": ["web scraping", "data extraction", "data collection"],
        "email": ["email automation", "email marketing", "email system"],
        "crm": ["CRM setup", "CRM automation", "CRM integration"],
    }
    
    for category, keywords in need_patterns.items():
        for keyword in keywords:
            if keyword.lower() in text:
                needs.append(keyword)
                break
    
    return needs[:3] if needs else ["AI automation solution"]


def generate_proposal(gig):
    """Generate a personalized proposal for a gig"""
    category = detect_category(gig)
    template = PROPOSAL_TEMPLATES.get(category, PROPOSAL_TEMPLATES["general"])
    needs = extract_client_needs(gig)
    
    # Personalize the hook
    hook = template["hook"]
    hook = hook.replace("{type}", needs[0] if needs else "AI")
    hook = hook.replace("{count}", "20")
    
    # Build the full proposal
    proposal = f"""Hi there! 👋

{hook}

{template["proof"]}

Here's what I'd bring to this project:

✅ **Relevant Experience:** I run SM Marketing ({PROFILE['website']}), an AI automation agency. We specialize in building custom AI solutions that deliver measurable ROI.

✅ **Proven Results:** Our clients typically see 40% cost reduction and 20+ hours saved per week after implementing our solutions.

✅ **Fast Delivery:** I can start immediately and deliver a working solution within 5-10 business days, depending on complexity.

{template["offer"]}

📅 Book a free consultation: {PROFILE['calendly']}

Looking forward to discussing your project!

Best,
{PROFILE['name']}
{PROFILE['agency']} | {PROFILE['title']}"""

    return proposal.strip()


def generate_proposals_for_top_gigs(gigs, max_proposals=10):
    """Generate proposals for the top-scored unprocessed gigs"""
    ensure_output_dir()
    
    # Filter to new gigs that haven't been processed
    eligible = [g for g in gigs if g.get("status") == "new" and g.get("score", 0) >= 40]
    eligible.sort(key=lambda g: g["score"], reverse=True)
    
    proposals = []
    for gig in eligible[:max_proposals]:
        proposal_text = generate_proposal(gig)
        category = detect_category(gig)
        
        proposal = {
            "gig_id": gig["id"],
            "gig_title": gig["title"],
            "platform": gig["platform"],
            "url": gig["url"],
            "score": gig["score"],
            "budget": gig.get("budget", 0),
            "category": category,
            "proposal_text": proposal_text,
            "generated_at": datetime.utcnow().isoformat(),
            "status": "draft",  # draft → ready → sent → responded
        }
        proposals.append(proposal)
        
        # Update gig status
        gig["status"] = "proposal_generated"
        gig["proposal_text"] = proposal_text
    
    # Save proposals log
    existing_proposals = []
    if os.path.exists(PROPOSALS_LOG):
        try:
            with open(PROPOSALS_LOG, "r") as f:
                existing_proposals = json.load(f)
        except:
            pass
    
    existing_proposals.extend(proposals)
    with open(PROPOSALS_LOG, "w") as f:
        json.dump(existing_proposals, f, indent=2, default=str)
    
    # Print summary
    print(f"\n📝 PROPOSALS GENERATED: {len(proposals)}")
    for p in proposals:
        budget_str = f"${p['budget']:,}" if p['budget'] > 0 else "TBD"
        print(f"  • [{p['score']}pts] {p['gig_title'][:50]}...")
        print(f"    💰 {budget_str} | 📂 {p['category']} | 🌐 {p['platform']}")
    
    return proposals


def get_daily_report(gigs, proposals):
    """Generate a daily summary report"""
    today = datetime.utcnow().strftime("%Y-%m-%d")
    
    new_today = [g for g in gigs if g.get("found_at", "").startswith(today)]
    proposals_today = [p for p in proposals if p.get("generated_at", "").startswith(today)]
    
    high_value = [g for g in new_today if g.get("budget", 0) >= 1000]
    
    report = f"""# 🎯 Freelance Sniper — Daily Report
## {today}

### Summary
- **New gigs found:** {len(new_today)}
- **Proposals generated:** {len(proposals_today)}
- **High-value gigs (>$1K):** {len(high_value)}
- **Total gigs in database:** {len(gigs)}

### Top Opportunities
"""
    
    for g in sorted(new_today, key=lambda x: x.get("score", 0), reverse=True)[:5]:
        budget_str = f"${g['budget']:,}" if g.get('budget', 0) > 0 else "TBD"
        report += f"- [{g['score']}pts] **{g['title'][:60]}** — {budget_str} ({g['platform']})\n"
    
    if high_value:
        report += "\n### 💰 High-Value Gigs\n"
        for g in high_value:
            report += f"- **{g['title'][:60]}** — ${g['budget']:,} ({g['platform']})\n"
            report += f"  🔗 {g.get('url', 'N/A')}\n"
    
    return report


if __name__ == "__main__":
    # Test with sample gig
    test_gig = {
        "id": "test123",
        "title": "Need AI chatbot for customer support",
        "description": "We need a chatbot that can handle customer queries, book appointments, and integrate with our CRM. Budget $2000-5000.",
        "platform": "upwork",
        "url": "https://example.com",
        "budget": 3500,
        "score": 75,
        "status": "new",
    }
    
    proposal = generate_proposal(test_gig)
    print(proposal)
