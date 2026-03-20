#!/usr/bin/env python3
"""
Agent Feedback Bus
==================
Shared data layer for agent-to-agent feedback loops.
Pushes and pulls feedback data from Upstash Redis so every agent
can learn from every other agent's results.
"""

import json
import os
import sys
from datetime import datetime, timezone
from collections import Counter

import requests

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

UPSTASH_URL = 'https://still-chigger-54615.upstash.io'
UPSTASH_TOKEN = 'AdVXAAIncDI2ZjJjMTg0MDJjOTM0YzQ1OGExM2QyYTY2MjYzNmMxOXAyNTQ2MTU'


def redis_set(key, value):
    """Push data to Redis."""
    try:
        resp = requests.post(
            f'{UPSTASH_URL}/set/{key}',
            headers={'Authorization': f'Bearer {UPSTASH_TOKEN}', 'Content-Type': 'application/json'},
            data=json.dumps(json.dumps(value)),
            timeout=10,
        )
        return resp.status_code == 200
    except:
        return False


def redis_get(key):
    """Pull data from Redis."""
    try:
        resp = requests.get(
            f'{UPSTASH_URL}/get/{key}',
            headers={'Authorization': f'Bearer {UPSTASH_TOKEN}'},
            timeout=10,
        )
        data = resp.json()
        if not data.get('result'):
            return None
        parsed = data['result']
        if isinstance(parsed, str):
            try: parsed = json.parse(parsed)
            except: pass
        if isinstance(parsed, str):
            try: parsed = json.loads(parsed)
            except: pass
        return parsed
    except:
        return None


# ═══════════════════════════════════════════════════════════════════
# LOOP 1: Ryan → Gary (Sales Performance → Copy Optimization)
# ═══════════════════════════════════════════════════════════════════

def push_email_performance(leads_db, outreach_log):
    """
    Analyze email performance and push insights for Gary to optimize copy.
    Called after each outreach run.
    """
    from modules.email_templates import match_industry

    # Subject line performance (will be richer once we have open tracking)
    subject_lines_used = Counter()
    industries_contacted = Counter()
    industries_replied = Counter()

    for entry in outreach_log:
        subject = entry.get('subject', '')
        subject_lines_used[subject] += 1

    for lead in leads_db:
        if lead.get('status') == 'contacted':
            ind = match_industry(lead.get('industry', '')) or 'other'
            industries_contacted[ind] += 1
        if lead.get('status') in ('responded', 'hot_lead'):
            ind = match_industry(lead.get('industry', '')) or 'other'
            industries_replied[ind] += 1

    # Calculate reply rates by industry
    industry_performance = {}
    for ind, contacted in industries_contacted.items():
        replied = industries_replied.get(ind, 0)
        rate = round((replied / max(contacted, 1)) * 100, 1)
        industry_performance[ind] = {
            'contacted': contacted,
            'replied': replied,
            'reply_rate': rate,
        }

    feedback = {
        'updated': datetime.now(timezone.utc).isoformat(),
        'total_sent': len(outreach_log),
        'industry_performance': industry_performance,
        'top_subject_lines': subject_lines_used.most_common(20),
        'recommendations': [],
    }

    # Generate auto-recommendations
    best_industry = max(industry_performance.items(), key=lambda x: x[1]['reply_rate'], default=None)
    worst_industry = min(industry_performance.items(), key=lambda x: x[1]['reply_rate'], default=None)

    if best_industry and best_industry[1]['reply_rate'] > 0:
        feedback['recommendations'].append(
            f"DOUBLE DOWN: {best_industry[0]} has {best_industry[1]['reply_rate']}% reply rate — expand outreach here"
        )
    if worst_industry and worst_industry[1]['contacted'] >= 5 and worst_industry[1]['reply_rate'] == 0:
        feedback['recommendations'].append(
            f"REWRITE NEEDED: {worst_industry[0]} has 0% reply rate from {worst_industry[1]['contacted']} emails — Gary should rewrite these templates"
        )

    redis_set('feedback:ryan_to_gary', feedback)
    print(f"🔄 Feedback pushed: Ryan → Gary (email performance)")
    return feedback


# ═══════════════════════════════════════════════════════════════════
# LOOP 2: Ryan → Ann (Lead Intel → Content Ideas)
# ═══════════════════════════════════════════════════════════════════

def push_content_intelligence(leads_db):
    """
    Extract industry pain points and market intel for Ann's content.
    Called after discovery runs.
    """
    from modules.email_templates import match_industry

    industry_pain_points = {}
    industry_counts = Counter()
    locations_covered = Counter()

    for lead in leads_db:
        ind = match_industry(lead.get('industry', '')) or 'other'
        industry_counts[ind] += 1
        locations_covered[lead.get('location', 'unknown')] += 1

        pains = lead.get('pain_points', [])
        if ind not in industry_pain_points:
            industry_pain_points[ind] = Counter()
        for pain in pains:
            industry_pain_points[ind][pain] += 1

    # Generate content suggestions
    content_ideas = []
    for ind, pains in industry_pain_points.items():
        top_pain = pains.most_common(1)
        if top_pain:
            content_ideas.append({
                'industry': ind,
                'pain_point': top_pain[0][0],
                'frequency': top_pain[0][1],
                'suggested_title': f"Why {industry_counts[ind]} {ind.title()} Businesses Are Struggling With {top_pain[0][0].split('(')[0].strip()}",
                'newsletter_angle': f"Real data from {industry_counts[ind]} {ind} businesses we've analyzed",
            })

    feedback = {
        'updated': datetime.now(timezone.utc).isoformat(),
        'total_leads_analyzed': len(leads_db),
        'industries': dict(industry_counts.most_common()),
        'locations': dict(locations_covered.most_common(10)),
        'top_pain_points': {
            ind: dict(pains.most_common(5))
            for ind, pains in industry_pain_points.items()
        },
        'content_ideas': content_ideas[:10],
    }

    redis_set('feedback:ryan_to_ann', feedback)
    print(f"🔄 Feedback pushed: Ryan → Ann (content intelligence)")
    return feedback


# ═══════════════════════════════════════════════════════════════════
# LOOP 5: Alex Strategy (Cross-Channel Performance)
# ═══════════════════════════════════════════════════════════════════

def push_strategy_data(leads_db, outreach_log):
    """
    Push cross-channel performance data for Alex's strategy decisions.
    """
    from modules.email_templates import match_industry

    # Industry ranking by potential (contacted × reply rate × avg_score)
    industry_data = {}
    for lead in leads_db:
        ind = match_industry(lead.get('industry', '')) or 'other'
        if ind not in industry_data:
            industry_data[ind] = {'total': 0, 'with_email': 0, 'contacted': 0, 'replied': 0, 'total_score': 0}
        industry_data[ind]['total'] += 1
        industry_data[ind]['total_score'] += lead.get('ai_score', 0)
        if lead.get('primary_email'):
            industry_data[ind]['with_email'] += 1
        if lead.get('status') == 'contacted':
            industry_data[ind]['contacted'] += 1
        if lead.get('status') in ('responded', 'hot_lead'):
            industry_data[ind]['replied'] += 1

    # Rank industries
    rankings = []
    for ind, data in industry_data.items():
        avg_score = data['total_score'] / max(data['total'], 1)
        reply_rate = (data['replied'] / max(data['contacted'], 1)) * 100
        email_rate = (data['with_email'] / max(data['total'], 1)) * 100
        rankings.append({
            'industry': ind,
            'total_leads': data['total'],
            'email_coverage': round(email_rate, 1),
            'contacted': data['contacted'],
            'reply_rate': round(reply_rate, 1),
            'avg_score': round(avg_score, 1),
            'potential_score': round(avg_score * (email_rate / 100) * max(reply_rate, 1), 1),
        })

    rankings.sort(key=lambda x: -x['potential_score'])

    feedback = {
        'updated': datetime.now(timezone.utc).isoformat(),
        'industry_rankings': rankings,
        'recommended_focus': [r['industry'] for r in rankings[:3]],
        'recommended_deprioritize': [r['industry'] for r in rankings[-3:] if r['total_leads'] >= 5],
    }

    redis_set('feedback:alex_strategy', feedback)
    print(f"🔄 Feedback pushed: Alex Strategy (industry rankings)")
    return feedback


# ═══════════════════════════════════════════════════════════════════
# MASTER: Run All Feedback Loops
# ═══════════════════════════════════════════════════════════════════

def run_all_feedback_loops(leads_db, outreach_log):
    """Run all feedback loops after a pipeline run."""
    print("\n🔄 RUNNING FEEDBACK LOOPS...")
    print("=" * 50)

    results = {}
    results['ryan_to_gary'] = push_email_performance(leads_db, outreach_log)
    results['ryan_to_ann'] = push_content_intelligence(leads_db)
    results['alex_strategy'] = push_strategy_data(leads_db, outreach_log)

    print("=" * 50)
    print("✅ All feedback loops updated")
    return results


if __name__ == '__main__':
    from daily_runner import load_json
    import config

    leads_db = load_json(config.LEADS_DB)
    outreach_log = load_json(config.OUTREACH_LOG)
    results = run_all_feedback_loops(leads_db, outreach_log)

    # Print summary
    print("\n📊 FEEDBACK SUMMARY:")
    gary = results.get('ryan_to_gary', {})
    for rec in gary.get('recommendations', []):
        print(f"  💡 {rec}")

    ann = results.get('ryan_to_ann', {})
    for idea in ann.get('content_ideas', [])[:3]:
        print(f"  📝 Content idea: {idea['suggested_title']}")

    alex = results.get('alex_strategy', {})
    focus = alex.get('recommended_focus', [])
    if focus:
        print(f"  🎯 Focus industries: {', '.join(focus)}")
