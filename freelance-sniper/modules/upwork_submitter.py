#!/usr/bin/env python3
"""
Upwork & Freelancer Proposal Submitter

Two modes:
1. AUTO (Freelancer API) — submit bids programmatically via API token
2. SEMI-AUTO (Upwork/Freelancer) — generates ready-to-paste proposals with direct apply links

For Upwork: No public API for bid submission exists without OAuth app approval.
We generate click-to-apply links + clipboard-ready proposals.

For Freelancer: OAuth token enables full auto-submission via API.
"""

import json
import os
import sys
import time
import re
from datetime import datetime, timedelta
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import PROFILE, OUTPUT_DIR, PROPOSALS_LOG, LEADS_DB

# ─── Config ─────────────────────────────────────────────────
SUBMISSION_LOG = os.path.join(OUTPUT_DIR, "submissions.json")
READY_PROPOSALS_DIR = os.path.join(OUTPUT_DIR, "ready_proposals")
MAX_SUBMISSIONS_PER_RUN = 10
FREELANCER_TOKEN = os.environ.get("FREELANCER_TOKEN", "")

# Bid pricing strategy
BID_STRATEGY = {
    "min_hourly": 35,       # Minimum hourly rate ($)
    "max_hourly": 85,       # Maximum hourly rate ($)
    "sweet_spot_hourly": 55, # Default hourly rate ($)
    "fixed_margin": 0.85,   # Bid 85% of max budget on fixed projects
    "min_fixed": 300,       # Minimum fixed bid ($)
}


def ensure_dirs():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(READY_PROPOSALS_DIR, exist_ok=True)


def load_json(path):
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_json(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(data, f, indent=2, default=str)
    os.replace(tmp, path)


def load_submissions():
    return load_json(SUBMISSION_LOG)


def save_submissions(subs):
    save_json(SUBMISSION_LOG, subs)


def calculate_bid_amount(gig):
    """Calculate optimal bid amount based on project budget and type"""
    budget_min = gig.get("budget_min", 0) or 0
    budget_max = gig.get("budget_max", 0) or gig.get("budget", 0) or 0
    gig_type = gig.get("type", "fixed")

    if gig_type == "hourly":
        if budget_max > 0:
            # Bid within their range, closer to the middle-high
            bid = min(BID_STRATEGY["max_hourly"], max(BID_STRATEGY["min_hourly"], budget_max * 0.7))
        else:
            bid = BID_STRATEGY["sweet_spot_hourly"]
        return round(bid, 2), "hourly"
    else:
        # Fixed price
        if budget_max > 0:
            bid = max(BID_STRATEGY["min_fixed"], budget_max * BID_STRATEGY["fixed_margin"])
        elif budget_min > 0:
            bid = max(BID_STRATEGY["min_fixed"], budget_min * 1.2)
        else:
            bid = 500  # Default when no budget listed
        return round(bid, 2), "fixed"


def shorten_proposal(proposal_text, max_chars=2000):
    """Shorten proposal to fit platform limits"""
    if len(proposal_text) <= max_chars:
        return proposal_text
    # Cut at last paragraph break before limit
    cut = proposal_text[:max_chars]
    last_para = cut.rfind("\n\n")
    if last_para > max_chars * 0.6:
        cut = cut[:last_para]
    return cut.strip()


# ─── Freelancer API Submission ──────────────────────────────

def get_freelancer_user_id():
    """Get the authenticated user's ID"""
    if not FREELANCER_TOKEN:
        return None
    try:
        req = Request("https://www.freelancer.com/api/users/0.1/self/", headers={
            "freelancer-oauth-v1": FREELANCER_TOKEN,
        })
        with urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode())
            return data.get("result", {}).get("id")
    except:
        return None


# Cache user ID
_FREELANCER_USER_ID = None

def freelancer_user_id():
    global _FREELANCER_USER_ID
    if _FREELANCER_USER_ID is None:
        _FREELANCER_USER_ID = get_freelancer_user_id()
    return _FREELANCER_USER_ID


def freelancer_submit_bid(project_id, bid_amount, period_days, proposal_text, milestone_pct=100):
    """Submit a bid on Freelancer.com via API"""
    if not FREELANCER_TOKEN:
        return {"success": False, "error": "No Freelancer API token configured"}

    bidder_id = freelancer_user_id()
    if not bidder_id:
        return {"success": False, "error": "Could not determine bidder ID"}

    url = "https://www.freelancer.com/api/projects/0.1/bids/"

    payload = {
        "project_id": int(project_id),
        "bidder_id": int(bidder_id),
        "amount": float(bid_amount),
        "period": int(period_days),
        "milestone_percentage": int(milestone_pct),
        "description": proposal_text[:4000],
    }

    try:
        data = json.dumps(payload).encode("utf-8")
        req = Request(url, data=data, method="POST", headers={
            "Content-Type": "application/json",
            "freelancer-oauth-v1": FREELANCER_TOKEN,
        })
        with urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read().decode())
            if result.get("status") == "success":
                return {"success": True, "bid_id": result.get("result", {}).get("id")}
            else:
                return {"success": False, "error": result.get("message", "Unknown error")}
    except HTTPError as e:
        try:
            error_body = json.loads(e.read().decode())
            return {"success": False, "error": error_body.get("message", str(e))}
        except:
            return {"success": False, "error": str(e)}
    except Exception as e:
        return {"success": False, "error": str(e)}


def extract_freelancer_seo_url(url):
    """Extract SEO URL slug from Freelancer project URL"""
    # URL format: https://www.freelancer.com/projects/category/project-title
    match = re.search(r'freelancer\.com/projects/(.+?)(?:\?|#|$)', url)
    if match:
        return match.group(1).rstrip('/')
    return None


def resolve_freelancer_project_id(url):
    """Resolve a Freelancer project URL to its numeric project ID via API"""
    seo_url = extract_freelancer_seo_url(url)
    if not seo_url:
        return None

    if not FREELANCER_TOKEN:
        return None

    try:
        from urllib.parse import quote
        api_url = f"https://www.freelancer.com/api/projects/0.1/projects/?seo_urls[]={quote(seo_url, safe='/')}&compact=true"
        req = Request(api_url, headers={
            "freelancer-oauth-v1": FREELANCER_TOKEN,
            "Content-Type": "application/json",
        })
        with urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode())
            projects = data.get("result", {}).get("projects", [])
            if projects:
                return str(projects[0]["id"])
    except Exception as e:
        print(f"  ⚠️  Failed to resolve project ID for {seo_url}: {e}")

    return None


def extract_freelancer_project_id(url):
    """Extract project ID from Freelancer URL — try numeric first, then API lookup"""
    # Try direct numeric ID in URL
    match = re.search(r'/projects/(\d{7,10})(?:/|$|\?)', url)
    if match:
        return match.group(1)

    # Fall back to API resolution via SEO URL
    return resolve_freelancer_project_id(url)


# ─── Generate Ready-to-Submit Files ────────────────────────

def generate_submission_file(proposal, gig, index):
    """Generate a ready-to-paste proposal file with apply link"""
    ensure_dirs()

    bid_amount, bid_type = calculate_bid_amount(gig)
    platform = gig.get("platform", "unknown")
    title = gig.get("title", "Unknown Project")
    url = gig.get("url", "")
    budget = gig.get("budget", 0) or gig.get("budget_max", 0) or 0

    # Build the submission file
    content = f"""# 🎯 PROPOSAL #{index} — Ready to Submit
## Generated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}

---

## Project Details
- **Title:** {title}
- **Platform:** {platform.upper()}
- **Budget:** ${budget:,.0f}
- **Score:** {gig.get('score', 0)} points
- **URL:** {url}

## 💰 Recommended Bid
- **Amount:** ${bid_amount:,.2f} ({bid_type})
- **Delivery:** 7-10 business days

## 📋 APPLY LINK (click to open):
{url}

---

## 📝 PROPOSAL TEXT (copy & paste):

{proposal.get('proposal_text', 'No proposal text generated')}

---

## ⚡ Quick Stats
- Category: {proposal.get('category', 'general')}
- Platform: {platform}
- Generated: {proposal.get('generated_at', 'unknown')}
"""

    filename = f"proposal_{index:03d}_{platform}_{gig.get('id', 'unknown')[:8]}.md"
    filepath = os.path.join(READY_PROPOSALS_DIR, filename)
    with open(filepath, "w") as f:
        f.write(content)

    return filepath


# ─── Batch Processing ──────────────────────────────────────

def get_submittable_proposals(min_score=50, platforms=None):
    """Get proposals that are ready to submit, sorted by score"""
    proposals = load_json(PROPOSALS_LOG)
    gigs = load_json(LEADS_DB)
    submissions = load_submissions()

    # Build lookup maps
    gig_map = {g["id"]: g for g in gigs}
    submitted_ids = {s["gig_id"] for s in submissions}

    submittable = []
    for p in proposals:
        gig_id = p.get("gig_id", "")
        if gig_id in submitted_ids:
            continue
        if p.get("score", 0) < min_score:
            continue
        if platforms and p.get("platform", "").lower() not in [pl.lower() for pl in platforms]:
            continue

        gig = gig_map.get(gig_id, {})
        if not gig.get("url"):
            continue

        submittable.append((p, gig))

    # Sort by score descending
    submittable.sort(key=lambda x: x[0].get("score", 0), reverse=True)
    return submittable


def auto_submit_freelancer(max_bids=5):
    """Auto-submit bids on Freelancer.com using API token"""
    if not FREELANCER_TOKEN:
        print("⚠️  No FREELANCER_TOKEN set. Run with FREELANCER_TOKEN=<token> or set in environment.")
        print("   Get your token at: https://accounts.freelancer.com/settings/develop")
        return []

    submittable = get_submittable_proposals(min_score=50, platforms=["freelancer"])
    submissions = load_submissions()
    results = []

    print(f"\n🚀 AUTO-SUBMITTING to Freelancer.com ({min(max_bids, len(submittable))} bids)")
    print("=" * 60)

    for i, (proposal, gig) in enumerate(submittable[:max_bids]):
        project_id = gig.get("freelancer_id") or extract_freelancer_project_id(gig.get("url", ""))
        if not project_id:
            print(f"  ⚠️  Skip: Can't extract project ID from {gig.get('url', 'no url')}")
            continue

        bid_amount, bid_type = calculate_bid_amount(gig)
        proposal_text = shorten_proposal(proposal.get("proposal_text", ""), 4000)

        print(f"\n  📝 Bid #{i+1}: {gig['title'][:50]}...")
        print(f"     💰 ${bid_amount:,.2f} ({bid_type}) | Score: {gig.get('score', 0)}")

        result = freelancer_submit_bid(
            project_id=project_id,
            bid_amount=bid_amount,
            period_days=10,
            proposal_text=proposal_text,
        )

        submission = {
            "gig_id": gig["id"],
            "platform": "freelancer",
            "project_id": project_id,
            "title": gig["title"],
            "url": gig.get("url", ""),
            "bid_amount": bid_amount,
            "bid_type": bid_type,
            "score": gig.get("score", 0),
            "submitted_at": datetime.utcnow().isoformat(),
            "success": result["success"],
            "error": result.get("error"),
            "bid_id": result.get("bid_id"),
        }
        submissions.append(submission)
        results.append(submission)

        if result["success"]:
            print(f"     ✅ Submitted! Bid ID: {result.get('bid_id')}")
        else:
            print(f"     ❌ Failed: {result.get('error')}")

        time.sleep(3)  # Rate limit

    save_submissions(submissions)
    succeeded = sum(1 for r in results if r["success"])
    print(f"\n{'='*60}")
    print(f"✅ {succeeded}/{len(results)} bids submitted successfully")
    return results


def generate_ready_proposals(max_count=20, min_score=40):
    """Generate ready-to-paste proposal files for manual submission"""
    ensure_dirs()
    submittable = get_submittable_proposals(min_score=min_score)
    submissions = load_submissions()
    submitted_gig_ids = {s["gig_id"] for s in submissions}

    # Filter out already-generated ones
    existing_files = set(os.listdir(READY_PROPOSALS_DIR)) if os.path.exists(READY_PROPOSALS_DIR) else set()

    generated = []
    for i, (proposal, gig) in enumerate(submittable[:max_count]):
        if gig["id"] in submitted_gig_ids:
            continue
        filepath = generate_submission_file(proposal, gig, i + 1)
        generated.append({
            "file": filepath,
            "title": gig["title"],
            "platform": gig["platform"],
            "score": gig.get("score", 0),
            "url": gig.get("url", ""),
            "budget": gig.get("budget", 0),
        })

    print(f"\n📦 READY-TO-SUBMIT PROPOSALS")
    print("=" * 60)
    print(f"Generated {len(generated)} proposal files in {READY_PROPOSALS_DIR}/")
    print()

    for g in generated:
        budget_str = f"${g['budget']:,}" if g['budget'] > 0 else "TBD"
        print(f"  📝 [{g['score']}pts] {g['title'][:50]}")
        print(f"     💰 {budget_str} | 🌐 {g['platform']} | 🔗 {g['url'][:50]}")
        print(f"     📄 {os.path.basename(g['file'])}")
        print()

    return generated


def get_submission_report():
    """Get a summary of all submissions"""
    submissions = load_submissions()
    if not submissions:
        return "No submissions yet."

    total = len(submissions)
    succeeded = sum(1 for s in submissions if s.get("success"))
    failed = total - succeeded
    total_bid_value = sum(s.get("bid_amount", 0) for s in submissions if s.get("success"))

    report = f"""# 📊 Submission Report
- **Total submissions:** {total}
- **Successful:** {succeeded}
- **Failed:** {failed}
- **Total bid value:** ${total_bid_value:,.2f}
- **Platforms:** {', '.join(set(s.get('platform','?') for s in submissions))}
"""

    recent = sorted(submissions, key=lambda s: s.get("submitted_at", ""), reverse=True)[:10]
    report += "\n## Recent Submissions\n"
    for s in recent:
        status = "✅" if s.get("success") else "❌"
        report += f"- {status} [{s.get('score',0)}pts] {s.get('title','?')[:50]} — ${s.get('bid_amount',0):,.2f}\n"

    return report


# ─── Main Entry Points ─────────────────────────────────────

def run_auto_submit():
    """Try auto-submit on Freelancer, generate files for everything else"""
    print("\n🎯 FREELANCE SNIPER — Proposal Submission Run")
    print(f"📅 {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}")
    print("=" * 60)

    # Step 1: Auto-submit to Freelancer if token available
    if FREELANCER_TOKEN:
        print("\n🤖 Mode: AUTO-SUBMIT (Freelancer API)")
        auto_submit_freelancer(max_bids=MAX_SUBMISSIONS_PER_RUN)
    else:
        print("\n📋 Mode: SEMI-AUTO (manual submission files)")
        print("   Set FREELANCER_TOKEN for auto-submission")

    # Step 2: Generate ready-to-paste files for all platforms
    print("\n📝 Generating ready-to-submit proposal files...")
    generated = generate_ready_proposals(max_count=20, min_score=40)

    return generated


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Submit freelance proposals")
    parser.add_argument("--auto", action="store_true", help="Auto-submit to Freelancer.com")
    parser.add_argument("--generate", action="store_true", help="Generate ready-to-paste files")
    parser.add_argument("--report", action="store_true", help="Show submission report")
    parser.add_argument("--max", type=int, default=10, help="Max submissions per run")
    args = parser.parse_args()

    if args.report:
        print(get_submission_report())
    elif args.auto:
        MAX_SUBMISSIONS_PER_RUN = args.max
        auto_submit_freelancer(max_bids=args.max)
    elif args.generate:
        generate_ready_proposals(max_count=args.max)
    else:
        run_auto_submit()
