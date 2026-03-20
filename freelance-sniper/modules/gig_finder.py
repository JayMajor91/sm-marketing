"""
Gig Finder Module — Scrapes freelance platforms for matching gigs
Uses search pages + JSON APIs where available
"""
import json
import os
import re
import time
import hashlib
from datetime import datetime, timedelta
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import TARGET_SKILLS, SEARCH_QUERIES, MIN_BUDGET, SCORING, OUTPUT_DIR, LEADS_DB


def ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    if not os.path.exists(LEADS_DB):
        with open(LEADS_DB, "w") as f:
            json.dump([], f)


def load_existing_gigs():
    ensure_output_dir()
    try:
        with open(LEADS_DB, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_gigs(gigs):
    ensure_output_dir()
    with open(LEADS_DB, "w") as f:
        json.dump(gigs, f, indent=2, default=str)


def gig_id(title, platform):
    raw = f"{title.lower().strip()}_{platform}"
    return hashlib.md5(raw.encode()).hexdigest()[:12]


def fetch_url(url, timeout=15):
    try:
        req = Request(url, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
        })
        with urlopen(req, timeout=timeout) as response:
            return response.read().decode("utf-8", errors="ignore")
    except (URLError, HTTPError, Exception) as e:
        print(f"  ⚠️ Fetch error for {url[:60]}...: {e}")
        return None


def fetch_json(url, timeout=15):
    try:
        req = Request(url, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "application/json",
        })
        with urlopen(req, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8", errors="ignore"))
    except Exception as e:
        print(f"  ⚠️ JSON fetch error: {e}")
        return None


def extract_budget(text):
    patterns = [
        r'\$[\d,]+(?:\s*[-–]\s*\$[\d,]+)?',
        r'budget[:\s]*\$?[\d,]+',
        r'[\d,]+\s*(?:usd|dollars)',
    ]
    for pattern in patterns:
        match = re.search(pattern, text.lower())
        if match:
            numbers = re.findall(r'[\d,]+', match.group())
            if numbers:
                amounts = [int(n.replace(",", "")) for n in numbers if int(n.replace(",", "")) > 50]
                if amounts:
                    return max(amounts)
    return 0


def calculate_score(gig):
    score = 0
    title_desc = f"{gig.get('title', '')} {gig.get('description', '')}".lower()
    
    matched_skills = sum(1 for skill in TARGET_SKILLS if skill.lower() in title_desc)
    score += min(30, (matched_skills / 3) * 30)
    
    budget = gig.get("budget", 0)
    if budget >= 2000: score += 25
    elif budget >= 1000: score += 20
    elif budget >= 500: score += 15
    elif budget >= MIN_BUDGET: score += 10
    elif budget == 0: score += 5
    
    desc_len = len(gig.get("description", ""))
    if desc_len > 500: score += 20
    elif desc_len > 200: score += 15
    elif desc_len > 100: score += 10
    else: score += 5
    
    score += 10  # Recency bonus (all fresh)
    score += 5   # Default client rating
    
    return round(score)


# ─── Platform Scrapers ──────────────────────────────────────

def scrape_upwork_search():
    """Scrape Upwork search results pages"""
    print("🔍 Scanning Upwork...")
    gigs = []
    
    queries = ["AI automation", "chatbot developer", "workflow automation", "AI agent", "marketing automation"]
    
    for query in queries:
        url = f"https://www.upwork.com/nx/search/jobs/?q={query.replace(' ', '%20')}&sort=recency"
        content = fetch_url(url)
        if not content:
            continue
        
        # Upwork embeds job data in script tags as JSON
        # Look for job listings in the HTML
        title_pattern = r'<a[^>]*data-test="job-tile-title-link"[^>]*href="([^"]*)"[^>]*>([^<]*)</a>'
        matches = re.findall(title_pattern, content)
        
        if not matches:
            # Try alternative pattern
            title_pattern = r'"title"\s*:\s*"([^"]+)"[^}]*"ciphertext"\s*:\s*"([^"]+)"'
            matches_alt = re.findall(title_pattern, content)
            for title, cipher in matches_alt[:10]:
                gig = {
                    "id": gig_id(title, "upwork"),
                    "platform": "upwork",
                    "title": title,
                    "description": "",
                    "url": f"https://www.upwork.com/jobs/{cipher}",
                    "budget": 0,
                    "posted_date": datetime.utcnow().isoformat(),
                    "client_rating": 0,
                    "found_at": datetime.utcnow().isoformat(),
                    "status": "new",
                    "score": 0,
                    "proposal_sent": False,
                }
                gigs.append(gig)
        else:
            for link, title in matches[:10]:
                full_url = f"https://www.upwork.com{link}" if link.startswith("/") else link
                gig = {
                    "id": gig_id(title.strip(), "upwork"),
                    "platform": "upwork",
                    "title": title.strip(),
                    "description": "",
                    "url": full_url,
                    "budget": 0,
                    "posted_date": datetime.utcnow().isoformat(),
                    "client_rating": 0,
                    "found_at": datetime.utcnow().isoformat(),
                    "status": "new",
                    "score": 0,
                    "proposal_sent": False,
                }
                gigs.append(gig)
        
        time.sleep(2)
    
    print(f"  📦 Found {len(gigs)} Upwork gigs")
    return gigs


def scrape_freelancer_api():
    """Use Freelancer's public API to find projects"""
    print("🔍 Scanning Freelancer.com API...")
    gigs = []
    
    queries = ["ai+automation", "chatbot", "workflow+automation", "marketing+automation", "ai+agent"]
    
    for query in queries:
        url = (f"https://www.freelancer.com/api/projects/0.1/projects/active/"
               f"?query={query}&count=10&compact=true"
               f"&job_details=true&full_description=false")
        
        data = fetch_json(url)
        if not data or "result" not in data:
            continue
        
        projects = data.get("result", {}).get("projects", [])
        for proj in projects:
            title = proj.get("title", "").strip()
            if not title:
                continue
            
            description = proj.get("preview_description", "") or proj.get("description", "")
            budget_min = proj.get("budget", {}).get("minimum", 0)
            budget_max = proj.get("budget", {}).get("maximum", 0)
            budget = budget_max if budget_max else budget_min
            
            seo_url = proj.get("seo_url", "")
            proj_url = f"https://www.freelancer.com/projects/{seo_url}" if seo_url else ""
            
            gig = {
                "id": gig_id(title, "freelancer"),
                "platform": "freelancer",
                "title": title,
                "description": description[:1000],
                "url": proj_url,
                "budget": int(budget) if budget else 0,
                "currency": proj.get("currency", {}).get("code", "USD"),
                "posted_date": datetime.utcnow().isoformat(),
                "client_rating": 0,
                "bid_count": proj.get("bid_stats", {}).get("bid_count", 0),
                "found_at": datetime.utcnow().isoformat(),
                "status": "new",
                "score": 0,
                "proposal_sent": False,
            }
            gigs.append(gig)
        
        time.sleep(1)
    
    print(f"  📦 Found {len(gigs)} Freelancer gigs")
    return gigs


def scrape_remoteok():
    """Scrape RemoteOK for AI/automation jobs"""
    print("🔍 Scanning RemoteOK...")
    gigs = []
    
    url = "https://remoteok.com/api"
    data = fetch_json(url)
    
    if not data or not isinstance(data, list):
        return gigs
    
    keywords = ["ai", "automation", "chatbot", "machine learning", "python", "marketing"]
    
    for job in data[1:]:  # First item is metadata
        title = job.get("position", "").strip()
        company = job.get("company", "").strip()
        tags = " ".join(job.get("tags", []))
        description = job.get("description", "")
        
        combined = f"{title} {company} {tags} {description}".lower()
        
        if any(kw in combined for kw in keywords):
            salary_min = job.get("salary_min", 0)
            salary_max = job.get("salary_max", 0)
            
            gig = {
                "id": gig_id(f"{title}_{company}", "remoteok"),
                "platform": "remoteok",
                "title": f"{title} at {company}" if company else title,
                "description": description[:1000] if description else tags,
                "url": job.get("url", ""),
                "budget": salary_max or salary_min or 0,
                "posted_date": job.get("date", ""),
                "client_rating": 0,
                "found_at": datetime.utcnow().isoformat(),
                "status": "new",
                "score": 0,
                "proposal_sent": False,
                "company": company,
                "tags": job.get("tags", []),
            }
            gigs.append(gig)
    
    print(f"  📦 Found {len(gigs)} RemoteOK gigs")
    return gigs


def scrape_github_jobs():
    """Scrape job boards aggregated on GitHub"""
    print("🔍 Scanning additional job APIs...")
    gigs = []
    
    # Arbeitnow free API
    url = "https://www.arbeitnow.com/api/job-board-api"
    data = fetch_json(url)
    
    if data and "data" in data:
        keywords = ["ai", "automation", "chatbot", "machine learning", "marketing"]
        for job in data["data"]:
            title = job.get("title", "").strip()
            desc = job.get("description", "")
            combined = f"{title} {desc}".lower()
            
            if any(kw in combined for kw in keywords):
                gig = {
                    "id": gig_id(title, "arbeitnow"),
                    "platform": "arbeitnow",
                    "title": title,
                    "description": re.sub(r'<[^>]+>', '', desc)[:1000],
                    "url": job.get("url", ""),
                    "budget": 0,
                    "posted_date": job.get("created_at", ""),
                    "client_rating": 0,
                    "found_at": datetime.utcnow().isoformat(),
                    "status": "new",
                    "score": 0,
                    "proposal_sent": False,
                    "company": job.get("company_name", ""),
                    "location": job.get("location", ""),
                    "remote": job.get("remote", False),
                }
                gigs.append(gig)
    
    print(f"  📦 Found {len(gigs)} additional gigs")
    return gigs


# ─── Main Discovery Function ───────────────────────────────

def discover_gigs():
    """Run all scrapers, dedupe, score, and save"""
    print("=" * 60)
    print("🎯 FREELANCE SNIPER — Gig Discovery Run")
    print(f"📅 {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}")
    print("=" * 60)
    
    existing = load_existing_gigs()
    existing_ids = {g["id"] for g in existing}
    print(f"📂 {len(existing)} existing gigs in database")
    
    # Run all scrapers
    all_new = []
    all_new.extend(scrape_upwork_search())
    all_new.extend(scrape_freelancer_api())
    all_new.extend(scrape_remoteok())
    all_new.extend(scrape_github_jobs())
    
    # Deduplicate
    new_gigs = []
    for gig in all_new:
        if gig["id"] not in existing_ids:
            gig["score"] = calculate_score(gig)
            new_gigs.append(gig)
            existing_ids.add(gig["id"])
    
    # Sort by score
    new_gigs.sort(key=lambda g: g["score"], reverse=True)
    
    # Merge with existing
    all_gigs = existing + new_gigs
    save_gigs(all_gigs)
    
    # Report
    print("\n" + "=" * 60)
    print(f"✅ {len(new_gigs)} NEW gigs found | {len(all_gigs)} total in database")
    
    if new_gigs:
        print("\n🏆 TOP NEW GIGS:")
        for i, gig in enumerate(new_gigs[:10]):
            budget_str = f"${gig['budget']:,}" if gig['budget'] > 0 else "TBD"
            print(f"  {i+1}. [{gig['score']}pts] {gig['title'][:60]}")
            print(f"     💰 {budget_str} | 🌐 {gig['platform']} | 🔗 {gig.get('url', 'N/A')[:50]}")
    
    print("=" * 60)
    return new_gigs


if __name__ == "__main__":
    discover_gigs()
