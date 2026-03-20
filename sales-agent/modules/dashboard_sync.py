#!/usr/bin/env python3
"""
Dashboard Sync Module
=====================
Pushes sales agent stats to Upstash Redis for the Ryan Serhant dashboard.
Called after each pipeline run to keep the live dashboard updated.
"""

import json
import os
import sys
from datetime import datetime, timezone

import requests

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

UPSTASH_URL = 'https://still-chigger-54615.upstash.io'
UPSTASH_TOKEN = 'AdVXAAIncDI2ZjJjMTg0MDJjOTM0YzQ1OGExM2QyYTY2MjYzNmMxOXAyNTQ2MTU'


def push_stats_to_dashboard(leads_db, outreach_log):
    """Push current stats to Redis for the live dashboard."""
    from modules.email_templates import match_industry

    now = datetime.now(timezone.utc)
    today = now.strftime('%Y-%m-%d')

    total = len(leads_db)
    with_email = len([l for l in leads_db if l.get('primary_email')])
    hot = len([l for l in leads_db if l.get('score_tier') == '🔥 HOT'])
    warm = len([l for l in leads_db if l.get('score_tier') == '🟡 WARM'])
    cool = total - hot - warm
    contacted = len([l for l in leads_db if l.get('status') == 'contacted'])
    replied = len([l for l in leads_db if l.get('status') in ('responded', 'hot_lead')])
    meetings = len([l for l in leads_db if l.get('status') == 'meeting_booked'])
    closed = len([l for l in leads_db if l.get('status') == 'converted'])

    # Industry breakdown (contacted)
    industries = {}
    for l in leads_db:
        if l.get('status') == 'contacted':
            ind = match_industry(l.get('industry', '')) or 'other'
            industries[ind] = industries.get(ind, 0) + 1

    # Outreach stats
    total_sent = len([o for o in outreach_log if o.get('result', {}).get('sent')])
    today_sent = len([
        o for o in outreach_log
        if o.get('result', {}).get('sent') and o.get('timestamp', '')[:10] == today
    ])

    # Recent activity
    activity = []
    for entry in sorted(outreach_log, key=lambda x: x.get('timestamp', ''), reverse=True)[:20]:
        activity.append({
            'type': 'sent',
            'text': f"Email sent to {entry.get('lead_name', 'Unknown')}",
            'time': entry.get('timestamp', '')[:19].replace('T', ' ') + ' UTC',
        })

    # Add reply activity if any
    for l in leads_db:
        if l.get('status') in ('responded', 'hot_lead'):
            activity.insert(0, {
                'type': 'reply',
                'text': f"Reply from {l.get('name', 'Unknown')}!",
                'time': l.get('last_response', now.isoformat())[:19].replace('T', ' ') + ' UTC',
            })

    stats = {
        'lastUpdated': now.isoformat(),
        'pipeline': {
            'totalLeads': total,
            'leadsWithEmail': with_email,
            'hot': hot,
            'warm': warm,
            'cool': cool,
            'contacted': contacted,
            'replied': replied,
            'meetings': meetings,
            'closed': closed,
        },
        'outreach': {
            'totalSent': total_sent,
            'todaySent': today_sent,
            'rejected': 0,
            'openRate': 0,
            'replyRate': round((replied / max(contacted, 1)) * 100, 1),
        },
        'revenue': {
            'target': 1000000,
            'closed': 0,
            'pipeline': 0,
        },
        'industries': industries,
        'recentActivity': activity[:20],
    }

    try:
        resp = requests.post(
            f'{UPSTASH_URL}/set/ryan:stats',
            headers={
                'Authorization': f'Bearer {UPSTASH_TOKEN}',
                'Content-Type': 'application/json',
            },
            data=json.dumps(json.dumps(stats)),
            timeout=10,
        )
        if resp.status_code == 200:
            print(f"📊 Dashboard synced: {total} leads, {contacted} contacted, {total_sent} sent")
        else:
            print(f"⚠️  Dashboard sync failed: {resp.status_code}")
    except Exception as e:
        print(f"⚠️  Dashboard sync error: {e}")


if __name__ == '__main__':
    from daily_runner import load_json
    import config

    leads_db = load_json(config.LEADS_DB)
    outreach_log = load_json(config.OUTREACH_LOG)
    push_stats_to_dashboard(leads_db, outreach_log)
