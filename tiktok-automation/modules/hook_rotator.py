#!/usr/bin/env python3
"""
Hook Rotator — Manages hook testing, rotation, and optimization.
Kills underperforming hooks, doubles down on winners.
"""

import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).parent.parent
HOOKS_PATH = BASE_DIR / "hooks" / "hook_library.json"


def load_hooks():
    with open(HOOKS_PATH) as f:
        return json.load(f)


def save_hooks(data):
    with open(HOOKS_PATH, "w") as f:
        json.dump(data, f, indent=2)


def update_hook_performance(hook_id, views, likes, shares, comments, saves=0):
    """Update a hook's performance metrics after a post runs."""
    data = load_hooks()
    
    for hook in data["hooks"]:
        if hook["id"] == hook_id:
            engagement = likes + shares * 3 + comments * 2 + saves * 1.5
            engagement_rate = (engagement / views * 100) if views > 0 else 0
            
            hook["total_views"] += views
            hook["avg_engagement"] = (
                (hook["avg_engagement"] * (hook["uses"] - 1) + engagement_rate)
                / hook["uses"]
                if hook["uses"] > 0
                else engagement_rate
            )
            
            # Store detailed performance
            if "performance_log" not in hook:
                hook["performance_log"] = []
            hook["performance_log"].append({
                "date": datetime.now().isoformat(),
                "views": views,
                "likes": likes,
                "shares": shares,
                "comments": comments,
                "saves": saves,
                "engagement_rate": round(engagement_rate, 2),
            })
            break
    
    save_hooks(data)


def evaluate_hooks(min_uses=3):
    """Evaluate all hooks and kill/boost based on performance."""
    data = load_hooks()
    rules = data["rotation_rules"]
    
    # Only evaluate hooks with enough data
    evaluated = [h for h in data["hooks"] if h["uses"] >= min_uses and h["status"] == "active"]
    
    if len(evaluated) < 4:
        print(f"Not enough data yet — only {len(evaluated)} hooks have {min_uses}+ uses")
        return {"killed": [], "boosted": [], "neutral": []}
    
    # Sort by engagement
    evaluated.sort(key=lambda h: h["avg_engagement"])
    
    # Calculate percentile thresholds
    kill_idx = max(0, int(len(evaluated) * rules["kill_below_percentile"] / 100))
    boost_idx = int(len(evaluated) * rules["boost_above_percentile"] / 100)
    
    killed = []
    boosted = []
    neutral = []
    
    for i, hook in enumerate(evaluated):
        if i < kill_idx:
            hook["status"] = "killed"
            killed.append(hook["template"])
        elif i >= boost_idx:
            hook["status"] = "boosted"
            boosted.append(hook["template"])
        else:
            neutral.append(hook["template"])
    
    save_hooks(data)
    
    results = {
        "killed": killed,
        "boosted": boosted,
        "neutral": neutral,
        "evaluated_at": datetime.now().isoformat(),
    }
    
    print(f"\n📊 Hook Evaluation Results:")
    print(f"  🔴 Killed ({len(killed)}): {', '.join(killed[:3])}")
    print(f"  🟢 Boosted ({len(boosted)}): {', '.join(boosted[:3])}")
    print(f"  ⚪ Neutral ({len(neutral)})")
    
    return results


def get_hook_report():
    """Generate a summary report of all hooks."""
    data = load_hooks()
    
    report = []
    for hook in sorted(data["hooks"], key=lambda h: h["avg_engagement"], reverse=True):
        report.append({
            "id": hook["id"],
            "template": hook["template"],
            "category": hook["category"],
            "uses": hook["uses"],
            "total_views": hook["total_views"],
            "avg_engagement": round(hook["avg_engagement"], 2),
            "status": hook["status"],
        })
    
    return report


def add_new_hook(template, category):
    """Add a new hook to the library."""
    data = load_hooks()
    
    max_id = max(h["id"] for h in data["hooks"]) if data["hooks"] else 0
    
    new_hook = {
        "id": max_id + 1,
        "category": category,
        "template": template,
        "uses": 0,
        "total_views": 0,
        "avg_engagement": 0,
        "status": "active",
    }
    
    data["hooks"].append(new_hook)
    save_hooks(data)
    
    print(f"✅ Added hook #{new_hook['id']}: {template}")
    return new_hook


if __name__ == "__main__":
    report = get_hook_report()
    print("📊 Hook Performance Report")
    print("=" * 60)
    for h in report:
        status_emoji = {"active": "🟢", "killed": "🔴", "boosted": "⭐"}.get(
            h["status"], "⚪"
        )
        print(
            f"{status_emoji} [{h['id']:2d}] {h['template'][:45]:45s} | "
            f"Uses: {h['uses']:2d} | Views: {h['total_views']:>8,} | "
            f"Eng: {h['avg_engagement']:.1f}%"
        )
