#!/usr/bin/env python3
"""
X Engagement Opportunity Scraper
Finds conversations on X where Jay can add value as AI Enabled Marketer.
Uses web scraping since X API credits are depleted.
"""

import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# Search queries to find engagement opportunities
# These map to different conversation types Jay can join
SEARCH_QUERIES = [
    # People asking for AI marketing help
    "AI marketing tools recommendation",
    "best AI tools for marketing 2026",
    "AI automation marketing help",
    "how to use AI for lead generation",
    "AI content creation tools",
    "ChatGPT marketing strategy",
    "AI email marketing automation",
    
    # Pain points Jay can solve
    "cold outreach automation",
    "AI replacing marketing team",
    "marketing automation overwhelmed",
    "n8n marketing workflow",
    "AI agents for business",
    
    # Crypto + AI intersection (Wave of Innovation angle)
    "AI blockchain marketing",
    "XRP ecosystem growth",
    "crypto marketing strategy",
    "Web3 marketing automation",
    
    # Skool / community building
    "AI marketing community",
    "learn AI marketing course",
    "AI marketing skool",
]

# Key accounts to monitor for reply opportunities
MONITOR_ACCOUNTS = [
    "gregisenberg",      # Startup School, community building
    "taborpompeii",      # AI marketing content
    "levelsio",          # Building in public, indie hacking
    "dannypostmaa",      # AI tools builder
    "thesamparr",        # Hustle, entrepreneurship
    "aaboringcompany",   # AI automation
    "svpino",            # AI/ML content
    "aaaboringcompany",  # AI content
    "maboroshi_ai",      # AI marketing
]

def fetch_url(url, max_chars=8000):
    """Fetch a URL and return text content."""
    try:
        result = subprocess.run(
            ["curl", "-sL", "-m", "15", 
             "-H", "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
             url],
            capture_output=True, text=True, timeout=20
        )
        if result.returncode == 0:
            return result.stdout[:max_chars]
    except:
        pass
    return None


def search_google_for_tweets(query, num_results=5):
    """Search Google for recent tweets matching a query."""
    encoded = query.replace(" ", "+")
    url = f"https://www.google.com/search?q=site:x.com+{encoded}&tbs=qdr:d"
    
    html = fetch_url(url)
    if not html:
        return []
    
    # Extract URLs from Google results
    urls = re.findall(r'https?://(?:x\.com|twitter\.com)/\w+/status/\d+', html)
    return list(set(urls))[:num_results]


def search_via_bing(query, num_results=5):
    """Search Bing for recent tweets."""
    encoded = query.replace(" ", "+")
    url = f"https://www.bing.com/search?q=site:x.com+{encoded}&filters=ex1:\"ez1\""
    
    html = fetch_url(url)
    if not html:
        return []
    
    urls = re.findall(r'https?://(?:x\.com|twitter\.com)/\w+/status/\d+', html)
    return list(set(urls))[:num_results]


def extract_tweet_info(url):
    """Try to extract basic tweet info from a URL."""
    match = re.match(r'https?://(?:x\.com|twitter\.com)/(\w+)/status/(\d+)', url)
    if match:
        return {
            "author": match.group(1),
            "tweet_id": match.group(2),
            "url": url
        }
    return None


def categorize_opportunity(text, url):
    """Categorize engagement opportunity by type."""
    text_lower = text.lower() if text else ""
    
    if any(w in text_lower for w in ["help", "recommend", "suggestion", "looking for", "anyone know"]):
        return "🎯 DIRECT ASK — Someone asking for help/recommendations"
    elif any(w in text_lower for w in ["struggle", "frustrated", "hard", "difficult", "can't figure"]):
        return "💡 PAIN POINT — Someone struggling with a problem you solve"
    elif any(w in text_lower for w in ["tool", "software", "platform", "app"]):
        return "🔧 TOOL DISCUSSION — People discussing AI/marketing tools"
    elif any(w in text_lower for w in ["crypto", "blockchain", "xrp", "web3", "defi"]):
        return "🔗 CRYPTO + AI — Wave of Innovation angle"
    elif any(w in text_lower for w in ["course", "learn", "community", "skool"]):
        return "📚 LEARNING — People looking for AI marketing education"
    else:
        return "💬 GENERAL — Relevant conversation to join"


def generate_reply_suggestions(category, author):
    """Generate reply angle suggestions based on category."""
    suggestions = {
        "🎯 DIRECT ASK": [
            f"Reply to @{author} with a specific tool recommendation + mention you teach this in AI Enabled Marketer",
            f"Share a quick personal example of how you solved this exact problem with AI"
        ],
        "💡 PAIN POINT": [
            f"Empathize with @{author}'s struggle, then share how AI automation fixed it for you",
            f"Reply with '3 things I wish I knew when I started automating this...'"
        ],
        "🔧 TOOL DISCUSSION": [
            f"Add your tool stack to the conversation — Claude, N8N, your custom agents",
            f"Share a specific result: '22,000 leads discovered using [tool]'"
        ],
        "🔗 CRYPTO + AI": [
            f"Bridge AI + crypto with your XRP Australia experience",
            f"Mention the AI + XRPL panel you moderated — adds unique credibility"
        ],
        "📚 LEARNING": [
            f"Mention AI Enabled Marketer community naturally — 'I built a community for exactly this'",
            f"Offer a free tip + link to Skool in bio"
        ],
        "💬 GENERAL": [
            f"Add value with a unique insight or personal experience",
            f"Ask a thoughtful follow-up question that shows expertise"
        ]
    }
    
    for key, vals in suggestions.items():
        if key in category:
            return vals
    return ["Add value with a genuine, helpful reply"]


def run_scraper():
    """Main scraper function."""
    print("🔍 X Engagement Opportunity Scraper")
    print("=" * 60)
    print(f"Time: {datetime.utcnow().isoformat()} UTC")
    print(f"Searching {len(SEARCH_QUERIES)} queries...")
    
    all_opportunities = []
    seen_urls = set()
    
    for i, query in enumerate(SEARCH_QUERIES):
        print(f"\n[{i+1}/{len(SEARCH_QUERIES)}] Searching: {query}")
        
        # Try Google first, then Bing
        urls = search_google_for_tweets(query)
        if not urls:
            urls = search_via_bing(query)
        
        for url in urls:
            if url in seen_urls:
                continue
            seen_urls.add(url)
            
            info = extract_tweet_info(url)
            if info:
                category = categorize_opportunity(query, url)
                suggestions = generate_reply_suggestions(category, info["author"])
                
                opportunity = {
                    "url": url,
                    "author": info["author"],
                    "tweet_id": info["tweet_id"],
                    "search_query": query,
                    "category": category,
                    "reply_suggestions": suggestions,
                    "found_at": datetime.utcnow().isoformat()
                }
                all_opportunities.append(opportunity)
                print(f"  ✅ Found: @{info['author']} — {category[:50]}")
    
    # Sort by category priority
    priority_order = ["🎯", "💡", "📚", "🔧", "🔗", "💬"]
    all_opportunities.sort(
        key=lambda x: next((i for i, p in enumerate(priority_order) if p in x["category"]), 99)
    )
    
    # Save results
    output = {
        "generated_at": datetime.utcnow().isoformat(),
        "total_found": len(all_opportunities),
        "queries_searched": len(SEARCH_QUERIES),
        "opportunities": all_opportunities
    }
    
    output_path = OUTPUT_DIR / f"opportunities_{datetime.utcnow().strftime('%Y%m%d_%H%M')}.json"
    with open(output_path, "w") as f:
        json.dump(output, f, indent=2)
    
    # Also save latest
    latest_path = OUTPUT_DIR / "latest.json"
    with open(latest_path, "w") as f:
        json.dump(output, f, indent=2)
    
    # Generate human-readable report
    report = generate_report(all_opportunities)
    report_path = OUTPUT_DIR / "latest_report.md"
    with open(report_path, "w") as f:
        f.write(report)
    
    print(f"\n{'=' * 60}")
    print(f"🏁 SCAN COMPLETE: {len(all_opportunities)} opportunities found")
    print(f"📂 Results: {output_path}")
    print(f"📄 Report: {report_path}")
    
    return output


def generate_report(opportunities):
    """Generate a human-readable engagement report."""
    now = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    
    report = f"""# 🎯 X Engagement Opportunities
**Generated:** {now}
**Total found:** {len(opportunities)}

---

"""
    if not opportunities:
        report += "No opportunities found this scan. Search engines may be rate-limiting.\n\n"
        report += "**Alternative:** Open X directly and search these hashtags:\n"
        report += "- #AImarketing\n- #marketingautomation\n- #AItools\n- #leadgeneration\n"
        report += "- #n8n\n- #buildinpublic\n\n"
        report += "**Accounts to check for reply opportunities:**\n"
        for acc in MONITOR_ACCOUNTS:
            report += f"- @{acc} → https://x.com/{acc}\n"
        return report
    
    for i, opp in enumerate(opportunities, 1):
        report += f"### {i}. {opp['category']}\n"
        report += f"**Author:** @{opp['author']}\n"
        report += f"**Link:** {opp['url']}\n"
        report += f"**Found via:** \"{opp['search_query']}\"\n\n"
        report += f"**Reply angles:**\n"
        for suggestion in opp["reply_suggestions"]:
            report += f"- {suggestion}\n"
        report += "\n---\n\n"
    
    report += "## 🔥 Quick-Win Accounts to Engage With\n\n"
    report += "These accounts frequently discuss AI + marketing. Reply to their posts:\n\n"
    for acc in MONITOR_ACCOUNTS:
        report += f"- [@{acc}](https://x.com/{acc})\n"
    
    report += "\n## #️⃣ Hashtags to Monitor\n\n"
    report += "Search these on X and reply to the top posts:\n\n"
    hashtags = ["#AImarketing", "#marketingautomation", "#AItools", "#leadgeneration",
                "#n8nautomation", "#buildinpublic", "#aiagents", "#growthhacking"]
    for tag in hashtags:
        report += f"- {tag}\n"
    
    return report


if __name__ == "__main__":
    run_scraper()
