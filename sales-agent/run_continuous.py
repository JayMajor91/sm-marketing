#!/usr/bin/env python3
"""
🤖 RYAN SERHANT — CONTINUOUS GLOBAL SALES PIPELINE
====================================================
Runs around the clock. Cycles through all regions/industries.
Each run: picks a batch of industries × locations, discovers leads,
scores, verifies, and sends outreach.

Designed to be called by cron every 2 hours.
Each run processes a different region/industry slice.
"""

import json
import os
import sys
import time
import random
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "modules"))

import config
from modules.daily_runner import (
    load_json, save_json, merge_leads, get_leads_for_outreach,
    generate_daily_report, run_daily_pipeline,
)
from modules.lead_finder_v2 import find_leads
from modules.lead_scorer import score_all_leads

# ─── State file to track rotation ─────────────────────────────────────────
STATE_FILE = os.path.join(os.path.dirname(__file__), "data", "rotation_state.json")


def load_state():
    """Load rotation state."""
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    return {"location_index": 0, "industry_index": 0, "runs_today": 0, "last_run_date": ""}


def save_state(state):
    """Save rotation state."""
    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)


def get_next_batch(state, locations_per_run=5, industries_per_run=3):
    """
    Get the next batch of locations and industries to process.
    Rotates through the full list over multiple runs.
    """
    all_locations = config.TARGET_LOCATIONS
    all_industries = config.TARGET_INDUSTRIES

    loc_idx = state.get("location_index", 0) % len(all_locations)
    ind_idx = state.get("industry_index", 0) % len(all_industries)

    # Pick next slice of locations
    locations = []
    for i in range(locations_per_run):
        locations.append(all_locations[(loc_idx + i) % len(all_locations)])

    # Pick next slice of industries
    industries = []
    for i in range(industries_per_run):
        industries.append(all_industries[(ind_idx + i) % len(all_industries)])

    # Advance indices
    state["location_index"] = (loc_idx + locations_per_run) % len(all_locations)
    state["industry_index"] = (ind_idx + industries_per_run) % len(all_industries)

    return locations, industries


def get_emails_remaining_today():
    """Check how many emails we can still send today (Brevo: 300/day)."""
    outreach_log = load_json(config.OUTREACH_LOG)
    today = datetime.now().date().isoformat()
    sent_today = sum(
        1 for r in outreach_log
        if r.get("timestamp", "")[:10] == today and r.get("result", {}).get("sent")
    )
    remaining = config.DAILY_OUTREACH_LIMIT - sent_today
    return max(0, remaining)


def run_continuous_cycle(dry_run=False):
    """
    Single cycle of the continuous pipeline.
    Called every ~2 hours by cron.
    """
    state = load_state()
    today = datetime.now().date().isoformat()

    # Reset daily counter if new day
    if state.get("last_run_date") != today:
        state["runs_today"] = 0
        state["last_run_date"] = today

    state["runs_today"] = state.get("runs_today", 0) + 1
    run_number = state["runs_today"]

    print("\n" + "=" * 70)
    print(f"🌍 RYAN SERHANT — GLOBAL CONTINUOUS PIPELINE")
    print(f"   Run #{run_number} today | {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print(f"   Mode: {'DRY RUN' if dry_run else '🔴 LIVE'}")
    print("=" * 70)

    # Check email budget (using daily ramp schedule)
    daily_limit = config.get_daily_limit()
    config.DAILY_OUTREACH_LIMIT = daily_limit
    emails_remaining = get_emails_remaining_today()
    if emails_remaining <= 0 and not dry_run:
        print(f"\n⚠️  Daily email limit reached ({daily_limit}/day). Discovery only — no outreach.")

    # Get next batch to process
    locations, industries = get_next_batch(state)
    print(f"\n🎯 This run targeting:")
    print(f"   Industries: {', '.join(industries)}")
    print(f"   Locations:  {', '.join(locations)}")
    print(f"   Emails remaining today: {emails_remaining}")

    # Cap outreach for this run (spread across 24 runs/day)
    # With hourly runs we can send more per cycle
    outreach_limit_this_run = min(50, emails_remaining)

    # Run the pipeline with this batch
    try:
        # Discover leads — reduced volume since pipeline is 2000+ leads
        # Priority is now outreach (sending emails), not discovery
        db_size = len(load_json(config.LEADS_DB))
        discovery_volume = 5 if db_size > 1500 else 15  # Scale down once pipeline is large
        new_leads = find_leads(
            industries=industries,
            locations=locations,
            max_per_combo=discovery_volume,
        )

        # Load existing DB
        leads_db = load_json(config.LEADS_DB)
        leads_db, new_count = merge_leads(leads_db, new_leads)
        print(f"\n✅ Added {new_count} new leads (total: {len(leads_db)})")

        # Early save — protect discovered leads from timeout kills
        save_json(config.LEADS_DB, leads_db)
        save_state(state)
        print(f"💾 Leads saved to disk (safe from timeout)")

        # Score unscored
        unscored = [l for l in leads_db if l.get("ai_score", 0) == 0]
        if unscored:
            print(f"\n📊 Scoring {len(unscored)} unscored leads...")
            scored = score_all_leads(unscored, min_score=0)
            scored_by_id = {l["id"]: l for l in scored}
            for i, lead in enumerate(leads_db):
                if lead["id"] in scored_by_id:
                    leads_db[i] = scored_by_id[lead["id"]]
            # Save after scoring to protect from timeout kills
            save_json(config.LEADS_DB, leads_db)
            print(f"💾 Scores saved to disk (safe from timeout)")

        # Select and send outreach
        outreach_results = []
        if outreach_limit_this_run > 0 and not dry_run:
            from modules.outreach_engine import run_outreach
            # Temporarily override the daily limit for this run's batch
            original_limit = config.DAILY_OUTREACH_LIMIT
            config.DAILY_OUTREACH_LIMIT = outreach_limit_this_run
            candidates = get_leads_for_outreach(leads_db, outreach_limit_this_run, min_score=30)
            if candidates:
                outreach_results = run_outreach(candidates, dry_run=False, max_time_seconds=300)
                # Update leads in DB
                for result in outreach_results:
                    lead_id = result.get("lead_id", "")
                    for i, lead in enumerate(leads_db):
                        if lead.get("id") == lead_id:
                            leads_db[i] = next(
                                (c for c in candidates if c.get("id") == lead_id),
                                leads_db[i]
                            )
                            break
            config.DAILY_OUTREACH_LIMIT = original_limit
        elif dry_run:
            candidates = get_leads_for_outreach(leads_db, 5, min_score=30)
            print(f"\n📋 DRY RUN: Would send to {len(candidates)} leads this run")

        # Save leads (outreach log is already flushed incrementally by outreach_engine)
        save_json(config.LEADS_DB, leads_db)
        full_outreach_log = load_json(config.OUTREACH_LOG)
        # Append any non-sent entries (dry run, rejections) that weren't flushed
        flushed_ids = {(e.get("lead_id"), e.get("timestamp")) for e in full_outreach_log}
        for entry in outreach_results:
            key = (entry.get("lead_id"), entry.get("timestamp"))
            if key not in flushed_ids:
                full_outreach_log.append(entry)
        save_json(config.OUTREACH_LOG, full_outreach_log)

        # Generate report
        report = generate_daily_report(leads_db, outreach_results, new_count)
        report_path = config.DAILY_REPORT.format(date=datetime.now().strftime("%Y-%m-%d"))
        os.makedirs(os.path.dirname(report_path), exist_ok=True)
        with open(report_path, "w") as f:
            f.write(report)

        # Sync dashboard
        try:
            from modules.dashboard_sync import push_stats_to_dashboard
            push_stats_to_dashboard(leads_db, full_outreach_log)
        except Exception as e:
            print(f"⚠️  Dashboard sync skipped: {e}")

        # Save state
        save_state(state)

        sent = len([r for r in outreach_results if r.get("result", {}).get("sent")])
        print(f"\n{'='*70}")
        print(f"📊 CYCLE COMPLETE")
        print(f"   New leads: {new_count}")
        print(f"   Emails sent this run: {sent}")
        print(f"   Total in pipeline: {len(leads_db)}")
        print(f"   Next locations: {config.TARGET_LOCATIONS[state['location_index']]} ...")
        print(f"   Next industries: {config.TARGET_INDUSTRIES[state['industry_index']]} ...")
        print(f"{'='*70}")

        return {
            "new_leads": new_count,
            "total_leads": len(leads_db),
            "emails_sent": sent,
            "run_number": run_number,
        }

    except Exception as e:
        print(f"\n❌ Pipeline error: {e}")
        import traceback
        traceback.print_exc()
        save_state(state)
        return {"error": str(e)}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Ryan Serhant Continuous Global Pipeline")
    parser.add_argument("--live", action="store_true", help="Actually send emails")
    parser.add_argument("--dry-run", action="store_true", help="Preview only (default)")
    args = parser.parse_args()

    run_continuous_cycle(dry_run=not args.live)
