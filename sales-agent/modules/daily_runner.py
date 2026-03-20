#!/usr/bin/env python3
"""
Daily Runner Module
===================
Orchestrates the full autonomous sales pipeline.
Runs daily: find leads → score → outreach → handle responses → report.
"""

import json
import os
import sys
from datetime import datetime, timedelta

_modules_dir = os.path.dirname(os.path.abspath(__file__))
_parent_dir = os.path.dirname(_modules_dir)
if _parent_dir not in sys.path:
    sys.path.insert(0, _parent_dir)
if _modules_dir not in sys.path:
    sys.path.insert(0, _modules_dir)
import config

# Use v2 lead finder (OpenStreetMap-based, no IP blocking)
try:
    from lead_finder_v2 import find_leads
except ImportError:
    from lead_finder import find_leads
from lead_scorer import score_all_leads
from outreach_engine import run_outreach, generate_email


def load_json(filepath):
    """Load JSON file or return empty structure."""
    if os.path.exists(filepath):
        with open(filepath, "r") as f:
            return json.load(f)
    return []


def save_json(filepath, data):
    """Save data to JSON file (atomic write to prevent corruption on kill)."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    tmp_path = filepath + ".tmp"
    try:
        with open(tmp_path, "w") as f:
            json.dump(data, f, indent=2, default=str)
        os.replace(tmp_path, filepath)
    except Exception:
        # Fallback to direct write if atomic fails
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2, default=str)


def merge_leads(existing, new_leads):
    """Merge new leads into existing database, avoiding duplicates."""
    existing_domains = {l.get("domain", "") for l in existing}
    added = 0

    for lead in new_leads:
        if lead.get("domain") not in existing_domains:
            existing.append(lead)
            existing_domains.add(lead.get("domain", ""))
            added += 1

    return existing, added


def get_leads_for_outreach(leads_db, daily_limit, min_score=0):
    """
    Select leads for today's outreach.
    Priority: HOT leads first, then WARM, then new leads.
    Skip: already contacted today, maxed out, removed, below min_score.

    CRITICAL: Uses outreach_log as source of truth for send counts and
    cooldowns — NOT the lead object (which can be stale across cron runs).
    """
    today = datetime.now().date().isoformat()

    # Build authoritative send history from outreach log (source of truth)
    import config as _cfg
    from collections import defaultdict
    _outreach_log = []
    try:
        with open(_cfg.OUTREACH_LOG) as _f:
            _outreach_log = json.load(_f)
    except (FileNotFoundError, json.JSONDecodeError):
        pass

    # Track per-email: total sends and most recent send timestamp
    _email_send_counts = defaultdict(int)
    _email_last_sent = {}  # email -> latest ISO timestamp
    for r in _outreach_log:
        if not r.get("result", {}).get("sent"):
            continue
        _email = (r.get("email_to") or r.get("email", "")).strip().lower()
        if not _email:
            continue
        _email_send_counts[_email] += 1
        _ts = r.get("timestamp", "")
        if _ts > _email_last_sent.get(_email, ""):
            _email_last_sent[_email] = _ts

    MAX_EMAILS_PER_CONTACT = 3    # cold_intro + 2 follow-ups max
    COOLDOWN_HOURS = 72           # minimum 3 days between emails to same contact

    eligible = []
    skipped = {"no_email": 0, "low_score": 0, "contacted_today": 0, "maxed_out": 0, "too_recent": 0, "removed": 0, "email_already_sent": 0}

    for lead in leads_db:
        # Skip removed/unsubscribed
        if lead.get("status") in ("removed", "converted", "lost"):
            skipped["removed"] += 1
            continue

        # Skip if no email
        if not lead.get("primary_email"):
            skipped["no_email"] += 1
            continue

        _lead_email = lead.get("primary_email", "").strip().lower()

        # === HARD CAP: max emails per contact (from outreach log, not lead obj) ===
        actual_send_count = _email_send_counts.get(_lead_email, 0)
        if actual_send_count >= MAX_EMAILS_PER_CONTACT:
            skipped["maxed_out"] += 1
            continue

        # === COOLDOWN: skip if emailed within last 72 hours (from outreach log) ===
        last_sent_ts = _email_last_sent.get(_lead_email, "")
        if last_sent_ts:
            try:
                last_dt = datetime.fromisoformat(last_sent_ts)
                hours_since = (datetime.now() - last_dt).total_seconds() / 3600
                if hours_since < COOLDOWN_HOURS:
                    skipped["too_recent"] += 1
                    continue
            except ValueError:
                pass

        # Skip if this email was already sent to (via a different lead entry)
        # and this lead has never been outreached (cross-lead dedup)
        if _lead_email in _email_send_counts and lead.get("outreach_count", 0) == 0 and actual_send_count > 0:
            skipped["email_already_sent"] += 1
            continue

        # Skip below minimum score
        if lead.get("ai_score", 0) < min_score:
            skipped["low_score"] += 1
            continue

        eligible.append(lead)

    # Deduplicate by email address — prevent sending to same email via different lead entries
    seen_emails = set()
    deduped = []
    for lead in eligible:
        email = lead.get("primary_email", "").strip().lower()
        if email in seen_emails:
            continue
        seen_emails.add(email)
        deduped.append(lead)
    if len(deduped) < len(eligible):
        print(f"      Deduped (same email): {len(eligible) - len(deduped)}")
    eligible = deduped

    # Sort by score (highest first), then by outreach count (new leads first)
    eligible.sort(key=lambda x: (-x.get("ai_score", 0), x.get("outreach_count", 0)))

    # Log selection details
    print(f"   📋 Selection breakdown:")
    print(f"      Total in DB: {len(leads_db)}")
    print(f"      Eligible: {len(eligible)}")
    for reason, count in skipped.items():
        if count > 0:
            print(f"      Skipped ({reason}): {count}")

    return eligible[:daily_limit]


def generate_daily_report(leads_db, outreach_results, new_leads_count):
    """Generate a markdown daily report."""
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")

    # Stats
    total_leads = len(leads_db)
    with_email = len([l for l in leads_db if l.get("primary_email")])
    hot = len([l for l in leads_db if l.get("score_tier") == "🔥 HOT"])
    warm = len([l for l in leads_db if l.get("score_tier") == "🟡 WARM"])
    contacted = len([l for l in leads_db if l.get("status") == "contacted"])
    hot_leads = len([l for l in leads_db if l.get("status") == "hot_lead"])
    responded = len([l for l in leads_db if l.get("status") in ("responded", "hot_lead", "referral")])

    emails_sent = len([r for r in outreach_results if r.get("result", {}).get("sent")])
    emails_queued = len(outreach_results) - emails_sent

    report = f"""# 📊 Sales Agent Daily Report — {date_str}

## Pipeline Summary
| Metric | Count |
|--------|-------|
| Total Leads | {total_leads} |
| Leads with Email | {with_email} |
| 🔥 HOT Leads | {hot} |
| 🟡 WARM Leads | {warm} |
| Contacted | {contacted} |
| Responded | {responded} |
| 🔥 Hot Responses | {hot_leads} |

## Today's Activity
- **New leads discovered:** {new_leads_count}
- **Emails sent:** {emails_sent}
- **Emails queued:** {emails_queued}
- **Total outreach actions:** {len(outreach_results)}

## Top Leads (by AI Score)
"""
    top_leads = sorted(leads_db, key=lambda x: -x.get("ai_score", 0))[:10]
    for i, lead in enumerate(top_leads, 1):
        score = lead.get("ai_score", 0)
        tier = lead.get("score_tier", "N/A")
        status = lead.get("status", "new")
        report += f"{i}. **{lead.get('name', 'Unknown')}** — Score: {score}/100 {tier} | Status: {status}\n"

    report += f"""
## Today's Outreach Detail
"""
    for result in outreach_results[:20]:
        sent = "✅ Sent" if result.get("result", {}).get("sent") else "📋 Queued"
        report += f"- {sent} → {result.get('lead_name', 'Unknown')} ({result.get('template', 'N/A')})\n"

    report += f"""
## Leads Needing Follow-Up
"""
    followups = [l for l in leads_db if l.get("status") == "responded" and l.get("outreach_count", 0) < 4]
    for lead in followups[:10]:
        report += f"- **{lead.get('name', 'Unknown')}** — Last contacted: {lead.get('last_outreach', 'N/A')[:10]}\n"

    report += f"""
---
*Generated by Sales Agent at {now.strftime('%H:%M:%S UTC')}*
*Next run scheduled for tomorrow at {config.RUN_HOUR:02d}:{config.RUN_MINUTE:02d} {config.TIMEZONE}*
"""

    return report


def run_daily_pipeline(
    discover_new=True,
    industries=None,
    locations=None,
    max_new_leads=30,
    dry_run=True,
    min_score=35,
):
    """
    Full autonomous sales pipeline.

    Steps:
    1. Load existing lead database
    2. Discover new leads (optional)
    3. Score all unscored leads
    4. Select top leads for outreach
    5. Generate & send personalized emails
    6. Generate daily report
    7. Save everything
    """
    print("\n" + "=" * 70)
    print("🤖 RYAN SERHANT — AUTONOMOUS SALES PIPELINE")
    print(f"   Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print(f"   Mode: {'DRY RUN' if dry_run else '🔴 LIVE'}")
    print("=" * 70)

    # Step 1: Load existing leads
    leads_db = load_json(config.LEADS_DB)
    print(f"\n📂 Loaded {len(leads_db)} existing leads from database")

    # Step 2: Discover new leads (with rotation across industries/locations)
    new_leads_count = 0
    if discover_new:
        # Rotation: pick different industries/locations each run
        rotation_file = os.path.join(os.path.dirname(config.LEADS_DB), "discovery_rotation.json")
        rotation = {}
        if os.path.exists(rotation_file):
            try:
                with open(rotation_file) as rf:
                    rotation = json.load(rf)
            except:
                rotation = {}
        
        ind_offset = rotation.get("industry_offset", 0)
        loc_offset = rotation.get("location_offset", 0)
        
        all_industries = config.TARGET_INDUSTRIES
        all_locations = config.TARGET_LOCATIONS
        
        # Pick 3 industries and 2 locations, rotating each run
        selected_industries = industries or [
            all_industries[(ind_offset + i) % len(all_industries)]
            for i in range(3)
        ]
        selected_locations = locations or [
            all_locations[(loc_offset + j) % len(all_locations)]
            for j in range(2)
        ]
        
        # Save next rotation offset
        rotation["industry_offset"] = (ind_offset + 3) % len(all_industries)
        rotation["location_offset"] = (loc_offset + 2) % len(all_locations)
        rotation["last_run"] = datetime.now().isoformat()
        rotation["last_industries"] = selected_industries
        rotation["last_locations"] = selected_locations
        save_json(rotation_file, rotation)
        
        print(f"\n🔄 Rotation: {selected_industries} × {[l.split(',')[0] for l in selected_locations]}")
        
        new_leads = find_leads(
            industries=selected_industries,
            locations=selected_locations,
            max_per_combo=max_new_leads // 6 + 1,  # Spread across combos
        )
        leads_db, new_leads_count = merge_leads(leads_db, new_leads)
        print(f"\n✅ Added {new_leads_count} new leads (total: {len(leads_db)})")

    # Step 3: Score unscored leads
    unscored = [l for l in leads_db if l.get("ai_score", 0) == 0]
    if unscored:
        print(f"\n📊 Scoring {len(unscored)} unscored leads...")
        scored = score_all_leads(unscored, min_score=0)

        # Update in main database
        scored_by_id = {l["id"]: l for l in scored}
        for i, lead in enumerate(leads_db):
            if lead["id"] in scored_by_id:
                leads_db[i] = scored_by_id[lead["id"]]

    # Step 3b: Re-enrich leads with websites but no email
    # Use subprocess to hard-kill if it hangs on network calls
    no_email_with_website = [l for l in leads_db if l.get("website") and not l.get("primary_email")]
    if no_email_with_website and not dry_run:
        import subprocess as _sp
        print(f"\n🔍 Re-enriching {len(no_email_with_website)} leads (subprocess, 90s timeout)...", flush=True)
        try:
            _result = _sp.run(
                [sys.executable, "-c", f"""
import sys, os
sys.path.insert(0, '{_modules_dir}')
sys.path.insert(0, '{_parent_dir}')
import socket; socket.setdefaulttimeout(8)
import config
from google_email_finder import reenrich_leads
stats = reenrich_leads(leads_db_path=config.LEADS_DB, max_leads=10, delay_range=(0.5, 1.5), save=True)
print(f"RESULT:found={{stats.get('found',0)}}")
"""],
                timeout=90, capture_output=True, text=True
            )
            print(_result.stdout[-500:] if _result.stdout else "", flush=True)
            if "RESULT:found=" in (_result.stdout or ""):
                _found = int(_result.stdout.split("RESULT:found=")[-1].split("\n")[0])
                if _found > 0:
                    leads_db = load_json(config.LEADS_DB)
                    print(f"   ✅ Found {_found} new emails via re-enrichment", flush=True)
            if _result.stderr:
                print(f"   ⚠️ stderr: {_result.stderr[-200:]}", flush=True)
        except _sp.TimeoutExpired:
            print(f"   ⏰ Re-enrichment timed out (90s) — skipping", flush=True)
        except Exception as e:
            print(f"   ⚠️ Re-enrichment skipped: {e}", flush=True)

    # Step 3c: Enhanced email discovery (scraping + Google + MX patterns)
    no_email_with_website2 = [l for l in leads_db if l.get("website") and not l.get("primary_email")]
    if no_email_with_website2 and not dry_run:
        print(f"\n🔍 Enhanced email discovery for {len(no_email_with_website2)} leads (subprocess, 120s timeout)...", flush=True)
        try:
            _result2 = _sp.run(
                [sys.executable, "-c", f"""
import sys, os
sys.path.insert(0, '{_modules_dir}')
sys.path.insert(0, '{_parent_dir}')
import socket; socket.setdefaulttimeout(6)
import config
from email_pattern_finder import enrich_leads_with_patterns
stats = enrich_leads_with_patterns(leads_db_path=config.LEADS_DB, max_leads=15, save=True)
found = stats.get('found_scrape',0) + stats.get('found_google',0) + stats.get('found_pattern',0)
print(f"RESULT:found={{found}},scrape={{stats.get('found_scrape',0)}},google={{stats.get('found_google',0)}},pattern={{stats.get('found_pattern',0)}}")
"""],
                timeout=120, capture_output=True, text=True
            )
            print(_result2.stdout[-500:] if _result2.stdout else "", flush=True)
            if "RESULT:found=" in (_result2.stdout or ""):
                _parts = _result2.stdout.split("RESULT:found=")[-1].split("\n")[0]
                _found2 = int(_parts.split(",")[0])
                if _found2 > 0:
                    leads_db = load_json(config.LEADS_DB)
                    print(f"   ✅ Found {_found2} new emails via enhanced discovery", flush=True)
            if _result2.stderr:
                print(f"   ⚠️ stderr: {_result2.stderr[-200:]}", flush=True)
        except _sp.TimeoutExpired:
            print(f"   ⏰ Enhanced email discovery timed out (120s) — skipping", flush=True)
        except Exception as e:
            print(f"   ⚠️ Enhanced email discovery skipped: {e}", flush=True)

    # Step 4: Select leads for outreach
    outreach_candidates = get_leads_for_outreach(leads_db, config.DAILY_OUTREACH_LIMIT, min_score=min_score)
    print(f"\n🎯 Selected {len(outreach_candidates)} leads for today's outreach (min_score={min_score})")

    # Step 5: Run outreach
    outreach_results = []
    if outreach_candidates:
        outreach_results = run_outreach(outreach_candidates, dry_run=dry_run)

        # Update leads in database
        for result in outreach_results:
            lead_id = result.get("lead_id", "")
            for i, lead in enumerate(leads_db):
                if lead.get("id") == lead_id:
                    leads_db[i] = next(
                        (c for c in outreach_candidates if c.get("id") == lead_id),
                        leads_db[i]
                    )
                    break

    # Step 6: Generate report
    report = generate_daily_report(leads_db, outreach_results, new_leads_count)
    report_path = config.DAILY_REPORT.format(date=datetime.now().strftime("%Y-%m-%d"))
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    with open(report_path, "w") as f:
        f.write(report)
    print(f"\n📊 Daily report saved: {report_path}")

    # Step 7: Save updated database (outreach log is flushed incrementally by outreach_engine)
    save_json(config.LEADS_DB, leads_db)
    full_outreach_log = load_json(config.OUTREACH_LOG)
    # Append any non-sent entries (dry run, rejections) that weren't flushed
    flushed_ids = {(e.get("lead_id"), e.get("timestamp")) for e in full_outreach_log}
    for entry in outreach_results:
        key = (entry.get("lead_id"), entry.get("timestamp"))
        if key not in flushed_ids:
            full_outreach_log.append(entry)
    save_json(config.OUTREACH_LOG, full_outreach_log)
    print(f"💾 Database saved: {len(leads_db)} total leads")

    # Step 8: Sync dashboard
    try:
        from dashboard_sync import push_stats_to_dashboard
        push_stats_to_dashboard(leads_db, full_outreach_log)
    except Exception as e:
        print(f"⚠️  Dashboard sync skipped: {e}")

    # Step 9: Run feedback loops (agent-to-agent data sharing)
    try:
        from feedback_bus import run_all_feedback_loops
        run_all_feedback_loops(leads_db, full_outreach_log)
    except Exception as e:
        print(f"⚠️  Feedback loops skipped: {e}")

    # Print summary
    print("\n" + "=" * 70)
    print("📊 DAILY PIPELINE COMPLETE")
    print(f"   New leads: {new_leads_count}")
    print(f"   Outreach sent: {len([r for r in outreach_results if r.get('result', {}).get('sent')])}")
    print(f"   Total in pipeline: {len(leads_db)}")
    print(f"   Report: {report_path}")
    print("=" * 70)

    return {
        "new_leads": new_leads_count,
        "total_leads": len(leads_db),
        "outreach_sent": len(outreach_results),
        "report_path": report_path,
    }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Autonomous Sales Agent - Daily Pipeline")
    parser.add_argument("--live", action="store_true", help="Actually send emails (default: dry run)")
    parser.add_argument("--no-discover", action="store_true", help="Skip lead discovery")
    parser.add_argument("--max-leads", type=int, default=30, help="Max new leads to discover")
    parser.add_argument("--min-score", type=int, default=35, help="Minimum AI score for outreach")
    parser.add_argument("--industries", nargs="*", help="Specific industries to target")
    parser.add_argument("--locations", nargs="*", help="Specific locations to target")

    args = parser.parse_args()

    run_daily_pipeline(
        discover_new=not args.no_discover,
        industries=args.industries,
        locations=args.locations,
        max_new_leads=args.max_leads,
        dry_run=not args.live,
        min_score=args.min_score,
    )
