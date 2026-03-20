#!/usr/bin/env python3
"""
Freelance Sniper Agent — Main Runner
Finds high-value freelance gigs and generates personalized proposals

Usage:
  python3 run_sniper.py               # Full run: discover + generate proposals
  python3 run_sniper.py --discover     # Only discover new gigs
  python3 run_sniper.py --proposals    # Only generate proposals for existing gigs
  python3 run_sniper.py --report       # Generate daily report
  python3 run_sniper.py --top          # Show top 10 opportunities
"""

import sys
import os
import json
from datetime import datetime

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modules.gig_finder import discover_gigs, load_existing_gigs, save_gigs
from modules.proposal_generator import generate_proposals_for_top_gigs, get_daily_report
from modules.upwork_submitter import run_auto_submit, generate_ready_proposals, get_submission_report
from config import OUTPUT_DIR, LEADS_DB, PROPOSALS_LOG, DAILY_REPORT, MAX_PROPOSALS_PER_DAY


def show_top_gigs(n=10):
    """Show top N gigs by score"""
    gigs = load_existing_gigs()
    if not gigs:
        print("No gigs in database. Run discovery first.")
        return
    
    gigs.sort(key=lambda g: g.get("score", 0), reverse=True)
    
    print("\n🏆 TOP OPPORTUNITIES:")
    print("=" * 70)
    for i, gig in enumerate(gigs[:n]):
        budget_str = f"${gig['budget']:,}" if gig.get('budget', 0) > 0 else "TBD"
        status_emoji = {"new": "🆕", "proposal_generated": "📝", "sent": "📬", "responded": "💬"}.get(gig.get("status"), "❓")
        print(f"\n  {i+1}. {status_emoji} [{gig['score']}pts] {gig['title'][:60]}")
        print(f"     💰 {budget_str} | 🌐 {gig['platform']} | Status: {gig.get('status', 'unknown')}")
        if gig.get('url'):
            print(f"     🔗 {gig['url'][:70]}")
    print("\n" + "=" * 70)


def full_run():
    """Complete pipeline: discover → score → generate proposals → report"""
    print("\n🎯 FREELANCE SNIPER — FULL PIPELINE RUN")
    print(f"📅 {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}")
    print("=" * 60)
    
    # Step 1: Discover gigs
    print("\n📡 STEP 1: Discovering new gigs...")
    new_gigs = discover_gigs()
    
    # Step 2: Generate proposals for top gigs
    print("\n📝 STEP 2: Generating proposals...")
    all_gigs = load_existing_gigs()
    proposals = generate_proposals_for_top_gigs(all_gigs, max_proposals=MAX_PROPOSALS_PER_DAY)
    save_gigs(all_gigs)  # Save updated statuses
    
    # Step 3: Generate daily report
    print("\n📊 STEP 3: Generating daily report...")
    all_proposals = []
    if os.path.exists(PROPOSALS_LOG):
        try:
            with open(PROPOSALS_LOG, "r") as f:
                all_proposals = json.load(f)
        except:
            pass
    
    report = get_daily_report(all_gigs, all_proposals)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(DAILY_REPORT, "w") as f:
        f.write(report)
    print(f"  📄 Report saved to {DAILY_REPORT}")
    
    # Step 4: Generate submission-ready files
    print("\n📬 STEP 4: Preparing proposals for submission...")
    ready = generate_ready_proposals(max_count=20, min_score=40)
    
    # Summary
    print("\n" + "=" * 60)
    print("🎯 FREELANCE SNIPER — RUN COMPLETE")
    print(f"  🔍 New gigs found: {len(new_gigs)}")
    print(f"  📝 Proposals generated: {len(proposals)}")
    print(f"  📬 Ready to submit: {len(ready)}")
    print(f"  📦 Total gigs in database: {len(all_gigs)}")
    
    eligible = [g for g in all_gigs if g.get("score", 0) >= 60]
    print(f"  🏆 High-scoring gigs (60+): {len(eligible)}")
    
    total_pipeline_value = sum(g.get("budget", 0) for g in all_gigs if g.get("budget", 0) > 0)
    print(f"  💰 Total pipeline value: ${total_pipeline_value:,}")
    print("=" * 60)
    
    return {
        "new_gigs": len(new_gigs),
        "proposals": len(proposals),
        "ready_to_submit": len(ready),
        "total_gigs": len(all_gigs),
        "pipeline_value": total_pipeline_value,
    }


def main():
    args = sys.argv[1:] if len(sys.argv) > 1 else []
    
    if "--discover" in args:
        discover_gigs()
    elif "--proposals" in args:
        gigs = load_existing_gigs()
        proposals = generate_proposals_for_top_gigs(gigs, max_proposals=MAX_PROPOSALS_PER_DAY)
        save_gigs(gigs)
    elif "--submit" in args:
        run_auto_submit()
    elif "--submit-report" in args:
        print(get_submission_report())
    elif "--report" in args:
        gigs = load_existing_gigs()
        proposals = []
        if os.path.exists(PROPOSALS_LOG):
            with open(PROPOSALS_LOG, "r") as f:
                proposals = json.load(f)
        report = get_daily_report(gigs, proposals)
        print(report)
    elif "--top" in args:
        show_top_gigs()
    else:
        full_run()


if __name__ == "__main__":
    main()
