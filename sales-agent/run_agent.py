#!/usr/bin/env python3
"""
🤖 Autonomous Sales Agent
=========================
Main entry point. Finds companies ripe for AI automation,
scores them, and runs personalized outreach on autopilot.

Usage:
    python run_agent.py                    # Dry run (preview mode)
    python run_agent.py --live             # Actually send emails
    python run_agent.py --discover-only    # Just find leads, no outreach
    python run_agent.py --score-only       # Just score existing leads
    python run_agent.py --report           # Generate report from existing data
"""

import argparse
import json
import os
import sys

# Add modules to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "modules"))

from modules.daily_runner import run_daily_pipeline, load_json, save_json, generate_daily_report
try:
    from modules.lead_finder_v2 import find_leads
except ImportError:
    from modules.lead_finder import find_leads
from modules.lead_scorer import score_all_leads
from modules.outreach_engine import run_outreach, generate_email

import config


def discover_only(industries=None, locations=None, max_leads=30):
    """Just discover and save leads."""
    import random
    print("\n🔍 DISCOVERY MODE: Finding leads only (no outreach)")
    # Randomize industries and locations to avoid saturating the same markets
    if not industries:
        industries = random.sample(config.TARGET_INDUSTRIES, min(3, len(config.TARGET_INDUSTRIES)))
    if not locations:
        locations = random.sample(config.TARGET_LOCATIONS, min(2, len(config.TARGET_LOCATIONS)))
    print(f"   📍 Locations: {locations}")
    print(f"   🏢 Industries: {industries}")
    leads = find_leads(
        industries=industries,
        locations=locations,
        max_per_combo=max_leads // 6 + 1,
    )

    # Score them
    scored = score_all_leads(leads, min_score=0)

    # Save — dedup by ID or name+location combo
    existing = load_json(config.LEADS_DB)
    existing_ids = {l.get("id") for l in existing}
    existing_names = {f"{l.get('name','')}-{l.get('location','')}" for l in existing}
    new = [l for l in scored if l.get("id") not in existing_ids and f"{l.get('name','')}-{l.get('location','')}" not in existing_names]
    existing.extend(new)
    save_json(config.LEADS_DB, existing)

    print(f"\n✅ Discovered {len(new)} new leads. Total in database: {len(existing)}")
    print("\nTop 10 leads:")
    for i, lead in enumerate(scored[:10], 1):
        print(f"  {i}. {lead['score_tier']} {lead.get('name', 'Unknown')[:40]} — Score: {lead['ai_score']}/100")
        if lead.get("primary_email"):
            print(f"      📧 {lead['primary_email']}")


def score_only():
    """Score all unscored leads in database."""
    leads_db = load_json(config.LEADS_DB)
    unscored = [l for l in leads_db if l.get("ai_score", 0) == 0]

    if not unscored:
        print("All leads already scored!")
        return

    print(f"\n📊 Scoring {len(unscored)} unscored leads...")
    scored = score_all_leads(unscored, min_score=0)

    # Update in database
    scored_by_id = {l["id"]: l for l in scored}
    for i, lead in enumerate(leads_db):
        if lead["id"] in scored_by_id:
            leads_db[i] = scored_by_id[lead["id"]]

    save_json(config.LEADS_DB, leads_db)
    print(f"✅ Scored {len(scored)} leads. Database updated.")


def report_only():
    """Generate report from existing data."""
    leads_db = load_json(config.LEADS_DB)
    outreach_log = load_json(config.OUTREACH_LOG)

    report = generate_daily_report(leads_db, outreach_log[-50:], 0)
    report_path = config.DAILY_REPORT.format(
        date=__import__("datetime").datetime.now().strftime("%Y-%m-%d")
    )
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    with open(report_path, "w") as f:
        f.write(report)

    print(report)
    print(f"\n📄 Report saved: {report_path}")


def verify_all_emails():
    """Verify all emails in the leads database."""
    import logging
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    from modules.email_verifier import verify_leads, save_verification_report

    leads_db = load_json(config.LEADS_DB)
    leads_with_email = [l for l in leads_db if l.get("primary_email")]

    if not leads_with_email:
        print("No leads with emails in database. Run --discover-only first.")
        return

    print(f"\n🔍 VERIFYING {len(leads_with_email)} EMAILS...")
    stats = verify_leads(leads_with_email, skip_smtp=False)
    save_verification_report(stats)

    # Update leads database with verification data
    save_json(config.LEADS_DB, leads_db)

    print(f"\n✅ Verification complete!")
    print(f"   📬 Safe to send: {len(stats['safe_to_send'])}")
    print(f"   🚫 Do not send:  {len(stats['do_not_send'])}")
    print(f"\n   Report saved to: data/verification_report.json")


def preview_email(lead_index=0):
    """Preview what an email would look like for a lead."""
    leads_db = load_json(config.LEADS_DB)
    scored = sorted(leads_db, key=lambda x: -x.get("ai_score", 0))

    if not scored:
        print("No leads in database. Run --discover-only first.")
        return

    lead = scored[min(lead_index, len(scored) - 1)]
    email = generate_email(lead, "cold_intro")

    print(f"\n📧 EMAIL PREVIEW for: {lead.get('name', 'Unknown')}")
    print(f"   Score: {lead.get('ai_score', 0)}/100 ({lead.get('score_tier', 'N/A')})")
    print(f"   To: {email['to']}")
    print(f"   Subject: {email['subject']}")
    print(f"\n{'='*60}")
    print(email["body"])
    print(f"{'='*60}")


def main():
    parser = argparse.ArgumentParser(
        description="🤖 Autonomous Sales Agent — Find & sell AI automation to businesses",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python run_agent.py                         # Full dry run
    python run_agent.py --live                  # Full run, actually send emails
    python run_agent.py --discover-only         # Just find leads
    python run_agent.py --score-only            # Score existing leads
    python run_agent.py --report                # Generate pipeline report
    python run_agent.py --preview-email         # Preview an email
    python run_agent.py --industries "dental practices" "law firms" --locations "Miami, FL"
        """
    )

    # Mode selection
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--live", action="store_true", help="Send emails for real")
    mode.add_argument("--discover-only", action="store_true", help="Only discover leads")
    mode.add_argument("--score-only", action="store_true", help="Score existing leads")
    mode.add_argument("--report", action="store_true", help="Generate report")
    mode.add_argument("--preview-email", action="store_true", help="Preview email for top lead")
    mode.add_argument("--verify-emails", action="store_true", help="Verify all emails in lead database")

    # Options
    parser.add_argument("--no-discover", action="store_true", help="Skip lead discovery")
    parser.add_argument("--max-leads", type=int, default=30, help="Max new leads per run")
    parser.add_argument("--min-score", type=int, default=35, help="Min score for outreach")
    parser.add_argument("--industries", nargs="*", help="Target industries")
    parser.add_argument("--locations", nargs="*", help="Target locations")

    args = parser.parse_args()

    # Route to correct mode
    if args.verify_emails:
        verify_all_emails()
    elif args.discover_only:
        discover_only(args.industries, args.locations, args.max_leads)
    elif args.score_only:
        score_only()
    elif args.report:
        report_only()
    elif args.preview_email:
        preview_email()
    else:
        run_daily_pipeline(
            discover_new=not args.no_discover,
            industries=args.industries,
            locations=args.locations,
            max_new_leads=args.max_leads,
            dry_run=not args.live,
            min_score=args.min_score,
        )


if __name__ == "__main__":
    main()
