#!/usr/bin/env python3
"""
🔧 OPTIMIZATION AGENT — CONTINUOUS IMPROVEMENT ENGINE
======================================================
Audits all systems, identifies improvements, builds optimization flows,
executes auto-fixes, and generates reports.

Usage:
    python run_optimizer.py                  # Full audit + report (no changes)
    python run_optimizer.py --execute        # Audit + execute auto-fixes
    python run_optimizer.py --report-only    # Just generate report from last audit
    python run_optimizer.py --flows          # Show active optimization flows
"""

import argparse
import json
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "modules"))

import config
from modules.auditor import audit_all_systems
from modules.flow_builder import build_flows_from_audit, save_flows, load_json, save_json
from modules.executor import execute_step
from modules.reporter import generate_report, save_report


def run_full_cycle(execute=False):
    """
    Full optimization cycle:
    1. Audit all systems
    2. Build optimization flows from issues
    3. Execute auto-fixable steps (if --execute)
    4. Generate report
    5. Save metrics history
    """
    print("\n" + "=" * 70)
    print("🔧 OPTIMIZATION AGENT — CONTINUOUS IMPROVEMENT ENGINE")
    print(f"   Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print(f"   Mode: {'EXECUTE' if execute else 'AUDIT ONLY'}")
    print("=" * 70)

    # Step 1: Audit
    print("\n📊 Step 1: Auditing all systems...")
    audit_results = audit_all_systems()
    summary = audit_results.get("summary", {})
    print(f"   Health: {summary.get('health', 'UNKNOWN')}")
    print(f"   Issues found: {summary.get('total_issues', 0)} ({summary.get('critical_issues', 0)} critical)")

    # Step 2: Build flows
    print("\n🔧 Step 2: Building optimization flows...")
    new_flows = build_flows_from_audit(audit_results)
    print(f"   New flows created: {len(new_flows)}")
    for f in new_flows:
        print(f"   [{f['priority'].upper()}] {f['name']}")

    # Save flows
    if new_flows:
        all_flows = save_flows(new_flows)
    else:
        all_flows = load_json(config.ACTIVE_FLOWS)

    # Step 3: Execute (if enabled)
    execution_results = []
    if execute and new_flows:
        print("\n⚡ Step 3: Executing auto-fixable optimizations...")
        for flow in new_flows:
            if flow["status"] in ("pending", "in_progress"):
                flow["status"] = "in_progress"
                for step in flow["steps"]:
                    if step.get("auto_executable"):
                        print(f"\n   Running: {step['action']} — {step['description'][:60]}...")
                        result = execute_step(flow, step)
                        execution_results.append(result)

                        icon = {"completed": "✅", "failed": "❌", "recommendation": "💡"}.get(result["status"], "⚪")
                        print(f"   {icon} {result.get('message', 'Done')}")

                        if result["status"] == "completed":
                            flow.setdefault("completed_steps", []).append(step["action"])

                # Check if all auto steps done
                auto_steps = [s["action"] for s in flow["steps"] if s.get("auto_executable")]
                if all(s in flow.get("completed_steps", []) for s in auto_steps):
                    flow["status"] = "completed"
                    flow["completed_at"] = datetime.now().isoformat()

        # Save updated flows
        save_flows(new_flows)
        print(f"\n   Executed {len(execution_results)} optimization steps")
    elif execute:
        print("\n⚡ Step 3: No new flows to execute")

    # Step 4: Generate report
    print("\n📄 Step 4: Generating optimization report...")
    report = generate_report(audit_results, all_flows, execution_results)
    report_path = save_report(report)
    print(f"   Report saved: {report_path}")

    # Step 5: Save metrics history
    print("\n📈 Step 5: Saving metrics history...")
    history = load_json(config.METRICS_HISTORY)
    for sys_key, sys_data in audit_results.get("systems", {}).items():
        if sys_data.get("metrics"):
            history.append({
                "timestamp": datetime.now().isoformat(),
                "system": sys_key,
                "metrics": sys_data["metrics"],
            })
    # Keep last 500 entries
    history = history[-500:]
    save_json(config.METRICS_HISTORY, history)
    print(f"   History: {len(history)} data points")

    # Print summary
    print("\n" + "=" * 70)
    print("📊 OPTIMIZATION CYCLE COMPLETE")
    print(f"   Systems audited: {summary.get('systems_audited', 0)}")
    print(f"   Issues found: {summary.get('total_issues', 0)}")
    print(f"   Flows created: {len(new_flows)}")
    print(f"   Steps executed: {len(execution_results)}")
    print(f"   Report: {report_path}")
    print("=" * 70)

    # Print the report to stdout
    print("\n" + report)

    return {
        "audit": audit_results,
        "flows": new_flows,
        "execution_results": execution_results,
        "report_path": report_path,
    }


def show_flows():
    """Show active optimization flows."""
    flows = load_json(config.ACTIVE_FLOWS)
    if not flows:
        print("No active optimization flows.")
        return

    print(f"\n📋 Active Optimization Flows ({len(flows)}):\n")
    for flow in flows:
        status = {"pending": "⏳", "in_progress": "🔄", "completed": "✅"}.get(flow["status"], "⚪")
        priority = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢"}.get(flow["priority"], "⚪")
        print(f"  {status} {priority} {flow['name']}")
        print(f"     Area: {flow['area']} | Status: {flow['status']}")
        completed = set(flow.get("completed_steps", []))
        for step in flow["steps"]:
            done = "✅" if step["action"] in completed else "⬜"
            print(f"     {done} {step['description'][:70]}")
        print()


def main():
    parser = argparse.ArgumentParser(
        description="🔧 Optimization Agent — Continuous Improvement Engine",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--execute", action="store_true", help="Audit + execute auto-fixable optimizations")
    mode.add_argument("--report-only", action="store_true", help="Generate report from last audit data")
    mode.add_argument("--flows", action="store_true", help="Show active optimization flows")

    args = parser.parse_args()

    if args.flows:
        show_flows()
    elif args.report_only:
        audit_results = audit_all_systems()
        flows = load_json(config.ACTIVE_FLOWS)
        report = generate_report(audit_results, flows)
        print(report)
    else:
        run_full_cycle(execute=args.execute)


if __name__ == "__main__":
    main()
