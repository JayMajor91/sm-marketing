#!/usr/bin/env python3
"""
Auto-submit bids to all 12 Freelancer projects.
Uses Freelancer API v0.1 POST /bids/
"""

import json
import os
import sys
import time
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError

TOKEN = "1IdlpHnve2mvIGLbjlM69oQHLUB5AL"
USER_ID = 32094374

PROPOSALS_DIR = os.path.join(os.path.dirname(__file__), "output", "ready_proposals")

# Project data: (project_id, seo_url_slug, proposal_file, bid_amount, currency, period_days)
PROJECTS = [
    (40231998, "Multilingual-Voice-Agent-Conversational", "proposal_001_freelancer_ff7b272c.md", 31875, "INR", 10),
    (40228234, "Need-Multi-Tenant-Chatbot-Agent", "proposal_002_freelancer_764cb62a.md", 5100, "USD", 10),
    (40234202, "Agents-for-Marketing-Automation", "proposal_003_freelancer_f8f5a88f.md", 31875, "INR", 10),
    (40232004, "Driven-Invoicing-CRM-Automation-System", "proposal_008_freelancer_648d198c.md", 63750, "INR", 14),
    (40240854, "Agent-Development", "proposal_009_freelancer_cc16cb1b.md", 637, "INR", 7),
    (40232106, "Shopify-Automation-Expert-Gemini-API", "proposal_010_freelancer_db9218b4.md", 250, "EUR", 7),
    (40226152, "Zapier-Chatbot-Automation-Setup", "proposal_011_freelancer_e363ae2f.md", 250, "EUR", 7),
    (40232799, "Enterprise-Sales-Cold-Email-Campaign", "proposal_016_freelancer_121735e9.md", 10625, "INR", 10),
    (40232248, "Complete-Digital-Marketing-Setup-for", "proposal_017_freelancer_8d36ddfb.md", 10625, "INR", 10),
    (40233262, "Power-Automate-Workflow-Automation", "proposal_018_freelancer_bc8f7f47.md", 4250, "AUD", 7),
    (40233422, "SaaS-Landing-Page-Social-Media", "proposal_019_freelancer_238f9f97.md", 2125, "INR", 7),
    (40234009, "Integration-Product-Lifecycle-Expert", "proposal_020_freelancer_11f70803.md", 31875, "INR", 10),
]

def extract_proposal_text(filepath):
    """Extract just the proposal text from the markdown file."""
    with open(filepath, 'r') as f:
        content = f.read()
    
    # Find the proposal text section
    marker = "## 📝 PROPOSAL TEXT (copy & paste):"
    idx = content.find(marker)
    if idx == -1:
        marker = "PROPOSAL TEXT"
        idx = content.find(marker)
    
    if idx == -1:
        return None
    
    text = content[idx + len(marker):]
    
    # Remove trailing sections (Quick Stats etc)
    end_marker = "## ⚡ Quick Stats"
    end_idx = text.find(end_marker)
    if end_idx != -1:
        text = text[:end_idx]
    
    # Also check for --- separator
    end_marker2 = "\n---\n"
    end_idx2 = text.rfind(end_marker2)
    if end_idx2 != -1 and end_idx2 > len(text) // 2:
        text = text[:end_idx2]
    
    return text.strip()


def submit_bid(project_id, bid_amount, period_days, description):
    """Submit a bid via Freelancer API."""
    url = "https://www.freelancer.com/api/projects/0.1/bids/"
    
    payload = {
        "project_id": project_id,
        "bidder_id": USER_ID,
        "amount": bid_amount,
        "period": period_days,
        "milestone_percentage": 100,
        "description": description
    }
    
    data = json.dumps(payload).encode('utf-8')
    req = Request(url, data=data, method='POST')
    req.add_header('Freelancer-OAuth-V1', TOKEN)
    req.add_header('Content-Type', 'application/json')
    
    try:
        resp = urlopen(req, timeout=30)
        result = json.loads(resp.read().decode('utf-8'))
        return result
    except HTTPError as e:
        body = e.read().decode('utf-8')
        return {"status": "error", "http_code": e.code, "body": body}
    except Exception as e:
        return {"status": "error", "message": str(e)}


def main():
    results = {"submitted": [], "failed": [], "skipped": []}
    
    for project_id, slug, proposal_file, bid_amount, currency, period in PROJECTS:
        filepath = os.path.join(PROPOSALS_DIR, proposal_file)
        
        if not os.path.exists(filepath):
            print(f"⚠️  SKIP {slug}: proposal file not found")
            results["skipped"].append(slug)
            continue
        
        description = extract_proposal_text(filepath)
        if not description:
            print(f"⚠️  SKIP {slug}: couldn't extract proposal text")
            results["skipped"].append(slug)
            continue
        
        # Truncate if too long (Freelancer limit ~4000 chars)
        if len(description) > 4000:
            description = description[:3950] + "\n\n..."
        
        print(f"📤 Bidding on #{project_id} ({slug}) — {currency} {bid_amount}...")
        
        result = submit_bid(project_id, bid_amount, period, description)
        
        if result.get("status") == "success":
            bid_id = result.get("result", {}).get("id", "?")
            print(f"   ✅ BID PLACED! Bid ID: {bid_id}")
            results["submitted"].append({"project_id": project_id, "slug": slug, "bid_id": bid_id, "amount": bid_amount, "currency": currency})
        else:
            error = result.get("message") or result.get("body", str(result))
            print(f"   ❌ FAILED: {error[:200]}")
            results["failed"].append({"project_id": project_id, "slug": slug, "error": str(error)[:200]})
        
        time.sleep(2)  # Rate limit
    
    print(f"\n{'='*50}")
    print(f"✅ Submitted: {len(results['submitted'])}")
    print(f"❌ Failed: {len(results['failed'])}")
    print(f"⚠️  Skipped: {len(results['skipped'])}")
    
    # Save results
    with open(os.path.join(os.path.dirname(__file__), "output", "submission_results.json"), 'w') as f:
        json.dump(results, f, indent=2)
    
    return results

if __name__ == "__main__":
    main()
