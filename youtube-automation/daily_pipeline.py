#!/usr/bin/env python3
"""
BeginnerAI — Daily Video Pipeline
Generates, assembles, and uploads 1 video + 2 shorts daily.
Run via cron or manually.
"""

import os
import sys
import json
import datetime

# Add parent to path
sys.path.insert(0, os.path.dirname(__file__))

from generate_script import generate_script
from create_video import assemble_video
from upload_video import upload_from_script, get_channel_stats

UPLOAD_LOG = os.path.join(os.path.dirname(__file__), "upload_log.json")


def get_todays_uploads():
    """Check what's already been uploaded today."""
    today = datetime.datetime.utcnow().strftime("%Y-%m-%d")
    if not os.path.exists(UPLOAD_LOG):
        return []
    with open(UPLOAD_LOG) as f:
        log = json.load(f)
    return [e for e in log if e.get("uploaded_at", "").startswith(today)]


def run_daily_pipeline(dry_run=False):
    """Run the full daily content pipeline."""
    print("=" * 60)
    print(f"🎬 BeginnerAI Daily Pipeline — {datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}")
    print("=" * 60)

    todays = get_todays_uploads()
    videos_today = [e for e in todays if e["type"] == "video"]
    shorts_today = [e for e in todays if e["type"] == "short"]

    results = {
        "videos_created": [],
        "shorts_created": [],
        "videos_uploaded": [],
        "shorts_uploaded": [],
        "errors": [],
    }

    # Generate and upload 1 full video if none today
    if len(videos_today) == 0:
        print("\n📹 Creating daily video...")
        try:
            script_path, script_data = generate_script()
            print(f"   Script: {script_data['title']}")

            video_path = assemble_video(script_path)
            if video_path:
                results["videos_created"].append(video_path)

                if not dry_run:
                    vid_id, vid_url = upload_from_script(script_path, video_path)
                    results["videos_uploaded"].append({"id": vid_id, "url": vid_url, "title": script_data["title"]})
                    print(f"   ✅ Video live: {vid_url}")
                else:
                    print(f"   🔸 Dry run — would upload: {script_data['title']}")
            else:
                results["errors"].append(f"Video assembly failed for: {script_data['title']}")
        except Exception as e:
            results["errors"].append(f"Video pipeline error: {str(e)}")
            print(f"   ❌ Error: {e}")
    else:
        print(f"\n📹 Video already uploaded today: {videos_today[0].get('title', 'unknown')}")

    # Generate and upload 2 shorts if fewer than 2 today
    shorts_needed = 2 - len(shorts_today)
    if shorts_needed > 0:
        for i in range(shorts_needed):
            print(f"\n📱 Creating short #{len(shorts_today) + i + 1}...")
            try:
                script_path, script_data = generate_script(is_short=True)
                print(f"   Script: {script_data['title']}")

                video_path = assemble_video(script_path)
                if video_path:
                    results["shorts_created"].append(video_path)

                    if not dry_run:
                        vid_id, vid_url = upload_from_script(script_path, video_path)
                        results["shorts_uploaded"].append({"id": vid_id, "url": vid_url, "title": script_data["title"]})
                        print(f"   ✅ Short live: {vid_url}")
                    else:
                        print(f"   🔸 Dry run — would upload: {script_data['title']}")
                else:
                    results["errors"].append(f"Short assembly failed for: {script_data['title']}")
            except Exception as e:
                results["errors"].append(f"Short pipeline error: {str(e)}")
                print(f"   ❌ Error: {e}")
    else:
        print(f"\n📱 Shorts already uploaded today ({len(shorts_today)}/2)")

    # Summary
    print("\n" + "=" * 60)
    print("📊 DAILY PIPELINE SUMMARY")
    print("=" * 60)
    print(f"Videos created: {len(results['videos_created'])}")
    print(f"Videos uploaded: {len(results['videos_uploaded'])}")
    print(f"Shorts created: {len(results['shorts_created'])}")
    print(f"Shorts uploaded: {len(results['shorts_uploaded'])}")
    if results["errors"]:
        print(f"Errors: {len(results['errors'])}")
        for err in results["errors"]:
            print(f"  ⚠️  {err}")

    # Channel stats
    try:
        stats = get_channel_stats()
        if stats:
            print(f"\n📺 Channel: {stats['name']} | {stats['subscribers']} subs | {stats['videos']} videos | {stats['views']} views")
    except Exception:
        pass

    return results


if __name__ == "__main__":
    dry_run = "--dry-run" in sys.argv
    if dry_run:
        print("🔸 DRY RUN MODE — no uploads will occur\n")
    run_daily_pipeline(dry_run=dry_run)
