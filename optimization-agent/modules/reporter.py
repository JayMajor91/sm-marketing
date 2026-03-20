#!/usr/bin/env python3
"""
Optimization Reporter
=====================
Generates human-readable optimization reports showing:
- Current system health
- Active optimization flows
- Before/after metrics
- Recommendations
"""

import json
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


def load_json(filepath):
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    full_path = os.path.join(base, filepath)
    if os.path.exists(full_path):
        with open(full_path, "r") as f:
            return json.load(f)
    return []


def generate_report(audit_results, flows, execution_results=None):
    """Generate a comprehensive optimization report."""
    now = datetime.now()
    report = f"""# 🔧 Optimization Agent Report
**Generated:** {now.strftime("%Y-%m-%d %H:%M:%S UTC")}

---

## 📊 System Health Overview
"""

    for sys_key, sys_data in audit_results.get("systems", {}).items():
        metrics = sys_data.get("metrics", {})
        issues = sys_data.get("issues", [])
        severity = sys_data.get("issues_by_severity", {})

        report += f"""
### {config.MONITORED_SYSTEMS.get(sys_key, {}).get('name', sys_key)}

| Metric | Value | Status |
|--------|-------|--------|
| Total Leads | {metrics.get('total_leads', 0)} | {'🟢' if metrics.get('total_leads', 0) > 100 else '🟡'} |
| Email Discovery Rate | {metrics.get('email_discovery_rate', 0):.1%} | {'🟢' if metrics.get('email_discovery_rate', 0) >= 0.3 else '🔴'} |
| HOT Leads | {metrics.get('hot_leads', 0)} ({metrics.get('hot_pct', 0):.1%}) | {'🟢' if metrics.get('hot_pct', 0) >= 0.1 else '🔴'} |
| WARM Leads | {metrics.get('warm_leads', 0)} ({metrics.get('warm_pct', 0):.1%}) | {'🟢' if metrics.get('warm_pct', 0) >= 0.3 else '🟡'} |
| Avg Lead Score | {metrics.get('avg_score', 0)}/100 | {'🟢' if metrics.get('avg_score', 0) >= 50 else '🟡'} |
| Emails Sent | {metrics.get('emails_sent', 0)} | {'🟢' if metrics.get('emails_sent', 0) > 0 else '🟡'} |
| Reply Rate | {metrics.get('reply_rate', 0):.1%} | {'🟢' if metrics.get('reply_rate', 0) >= 0.05 else '🟡'} |
| Bounce Rate | {metrics.get('bounce_rate', 0):.1%} | {'🟢' if metrics.get('bounce_rate', 0) < 0.05 else '🔴'} |
| Stale Leads | {metrics.get('stale_leads_count', 0)} | {'🟢' if metrics.get('stale_leads_count', 0) < 5 else '🟡'} |
| Industries Active | {metrics.get('industries_active', 0)} | {'🟢' if metrics.get('industries_active', 0) >= 10 else '🟡'} |
| Locations Active | {metrics.get('locations_active', 0)} | {'🟢' if metrics.get('locations_active', 0) >= 20 else '🟡'} |

"""
        if issues:
            report += "#### ⚠️ Issues Found\n\n"
            for issue in sorted(issues, key=lambda x: {"critical": 0, "high": 1, "medium": 2, "low": 3}.get(x["severity"], 4)):
                icon = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢"}.get(issue["severity"], "⚪")
                report += f"- {icon} **[{issue['severity'].upper()}]** {issue['message']}\n"
                report += f"  - 💡 *{issue['suggestion']}*\n"
            report += "\n"

    # Optimization Flows
    if flows:
        report += """
---

## 🔧 Optimization Flows

"""
        for flow in flows:
            status_icon = {"pending": "⏳", "in_progress": "🔄", "completed": "✅", "failed": "❌"}.get(flow.get("status"), "⚪")
            priority_icon = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢"}.get(flow.get("priority"), "⚪")

            report += f"""### {status_icon} {flow['name']}
**Priority:** {priority_icon} {flow.get('priority', 'N/A').upper()} | **Status:** {flow.get('status', 'unknown')} | **Area:** {flow.get('area', 'N/A')}

{flow.get('description', '')}

**Steps:**
"""
            completed_steps = set(flow.get("completed_steps", []))
            for step in flow.get("steps", []):
                done = "✅" if step["action"] in completed_steps else "⬜"
                auto = "🤖" if step.get("auto_executable") else "👤"
                report += f"  {done} {auto} {step['description']}\n"

            impact = flow.get("expected_impact", {})
            if impact:
                report += "\n**Expected Impact:**\n"
                for metric, value in impact.items():
                    report += f"  - {metric}: {value}\n"

            report += "\n"

    # Execution Results
    if execution_results:
        report += """
---

## ⚡ Execution Results

"""
        for result in execution_results:
            icon = {"completed": "✅", "failed": "❌", "recommendation": "💡", "skipped": "⏭️"}.get(result.get("status"), "⚪")
            report += f"- {icon} **{result.get('action', 'unknown')}**: {result.get('message', 'No details')}\n"

    # Recommendations
    report += """
---

## 📋 Next Steps

"""
    # Auto-generate recommendations based on findings
    for sys_key, sys_data in audit_results.get("systems", {}).items():
        metrics = sys_data.get("metrics", {})
        if metrics.get("email_discovery_rate", 0) < 0.3:
            report += "1. **🔴 CRITICAL: Improve email discovery** — Currently finding emails for only "
            report += f"{metrics.get('email_discovery_rate', 0):.0%} of leads. Target: 30%+\n"
        if metrics.get("hot_pct", 0) < 0.1:
            report += "2. **🟠 HIGH: Recalibrate lead scoring** — No HOT leads means scoring is too conservative\n"
        if metrics.get("stale_leads_count", 0) > 0:
            report += f"3. **🟡 MEDIUM: Send follow-ups** — {metrics.get('stale_leads_count', 0)} leads waiting for follow-up\n"
        if metrics.get("industries_active", 0) < 10:
            report += f"4. **🟡 MEDIUM: Expand coverage** — Only {metrics.get('industries_active', 0)} industries active\n"

    report += f"""
---
*Generated by Optimization Agent v{config.VERSION} at {now.strftime('%H:%M:%S UTC')}*
*Next optimization cycle will run automatically.*
"""

    return report


def save_report(report):
    """Save report to file."""
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    date_str = datetime.now().strftime("%Y-%m-%d_%H%M")
    filepath = os.path.join(base, config.REPORTS_DIR, f"optimization_{date_str}.md")
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w") as f:
        f.write(report)
    return filepath
