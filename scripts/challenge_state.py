#!/usr/bin/env python3
"""
Challenge State Manager — Single source of truth for competition state.
Prevents memory loss during long sessions and context compaction.

Usage:
    python challenge_state.py init "Challenge Name" "Platform" "2026-04-01T23:59"
    python challenge_state.py update-status "Phase 3: Implementation"
    python challenge_state.py add-decision "Using LightGBM" "Fastest training for tabular data"
    python challenge_state.py add-agent "Data Scientist" "Feature engineering sprint"
    python challenge_state.py add-criterion "Correctness" 40 0 "medium"
    python challenge_state.py score-criterion "Correctness" 35
    python challenge_state.py show
    python challenge_state.py gap-analysis
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

STATE_FILE = "CHALLENGE_STATE.md"
JSON_FILE = ".challenge_state.json"

TEMPLATE = """# Challenge State Document

> **Last Updated:** {timestamp}
> **Status:** {status}
> **Time Remaining:** Calculate from deadline

## Challenge Information
- **Name:** {name}
- **Platform:** {platform}
- **Deadline:** {deadline}
- **Constraints:** {constraints}

## Evaluation Criteria (RANKED BY WEIGHT)
{criteria}

## Input/Output Specification
**Input:** {input_format}
**Output:** {output_format}

## Constraints
{constraints_detail}

## Sample I/O
{sample_io}

## Hidden Requirements
{hidden_requirements}

## Anti-Patterns to Avoid
{anti_patterns}

---

## Agent Assignments
{agents}

## Decision Log
{decisions}

## Gap Analysis
{gap_analysis}

## Progress Log
{progress}
"""


def load_state():
    if Path(JSON_FILE).exists():
        return json.loads(Path(JSON_FILE).read_text())
    return None


def save_state(state):
    state["timestamp"] = datetime.now().isoformat()
    Path(JSON_FILE).write_text(json.dumps(state, indent=2))
    Path(STATE_FILE).write_text(TEMPLATE.format(**state))


def init_state(args):
    state = {
        "timestamp": datetime.now().isoformat(),
        "status": "Phase 0: Intelligence Gathering",
        "name": args.name,
        "platform": args.platform,
        "deadline": args.deadline,
        "constraints": "TBD",
        "criteria": "| # | Criterion | Weight | Max | Current | Gap | Effort | Priority |\n|---|-----------|--------|-----|---------|-----|--------|----------|\n| 1 | TBD | 0 | 0 | 0 | 0 | - | 0 |",
        "input_format": "TBD",
        "output_format": "TBD",
        "constraints_detail": "TBD",
        "sample_io": "TBD",
        "hidden_requirements": "TBD",
        "anti_patterns": "TBD",
        "agents": "| Agent | Assignment | Status |\n|-------|-----------|--------|\n| CPM | Scoring rubric | Active |",
        "decisions": "| # | Decision | Reasoning | Points Impact | Time |\n|---|----------|-----------|---------------|------|\n| 1 | Challenge accepted | Starting | - | {time} |".format(time=datetime.now().strftime("%H:%M")),
        "gap_analysis": "Run `python challenge_state.py gap-analysis` after scoring criteria",
        "progress": "- [{time}] Initialized".format(time=datetime.now().strftime("%Y-%m-%d %H:%M")),
        "_criteria_data": [],
    }
    save_state(state)
    print(f"Initialized: {args.name}")
    print(f"State file: {STATE_FILE}")


def update_status(args):
    state = load_state()
    state["status"] = args.status
    state["progress"] += f"\n- [{datetime.now().strftime('%Y-%m-%d %H:%M')}] {args.status}"
    save_state(state)
    print(f"Status: {args.status}")


def add_decision(args):
    state = load_state()
    n = state["decisions"].count("\n|") - 1
    time = datetime.now().strftime("%H:%M")
    state["decisions"] += f"\n| {n + 1} | {args.decision} | {args.reasoning} | {args.points if hasattr(args, 'points') else 'TBD'} | {time} |"
    save_state(state)
    print(f"Decision #{n + 1}: {args.decision}")


def add_agent(args):
    state = load_state()
    state["agents"] += f"\n| {args.agent} | {args.assignment} | Active |"
    save_state(state)
    print(f"Agent: {args.agent} → {args.assignment}")


def add_criterion(args):
    state = load_state()
    criteria = state.get("_criteria_data", [])
    criteria.append({
        "name": args.name,
        "weight": float(args.weight),
        "max_score": float(args.weight),
        "current_score": float(args.current) if args.current else 0,
        "effort": args.effort if args.effort else "medium",
    })
    state["_criteria_data"] = criteria
    _rebuild_criteria_table(state)
    save_state(state)
    print(f"Criterion added: {args.name} (weight={args.weight})")


def score_criterion(args):
    state = load_state()
    criteria = state.get("_criteria_data", [])
    found = False
    for c in criteria:
        if c["name"].lower() == args.name.lower():
            c["current_score"] = float(args.score)
            found = True
            break
    if not found:
        print(f"Criterion '{args.name}' not found")
        return
    state["_criteria_data"] = criteria
    _rebuild_criteria_table(state)
    save_state(state)
    print(f"Scored: {args.name} = {args.score}")


def _effort_multiplier(effort):
    return {"low": 1.0, "medium": 2.0, "high": 4.0}.get(effort, 2.0)


def _rebuild_criteria_table(state):
    criteria = state.get("_criteria_data", [])
    if not criteria:
        return
    lines = ["| # | Criterion | Weight | Max | Current | Gap | Effort | Priority |",
             "|---|-----------|--------|-----|---------|-----|--------|----------|"]
    for i, c in enumerate(criteria, 1):
        gap = c["max_score"] - c["current_score"]
        priority = round(c["weight"] * gap / _effort_multiplier(c["effort"]), 1)
        lines.append(f"| {i} | {c['name']} | {c['weight']} | {c['max_score']} | {c['current_score']} | {gap} | {c['effort']} | {priority} |")
    state["criteria"] = "\n".join(lines)


def gap_analysis(args):
    state = load_state()
    criteria = state.get("_criteria_data", [])
    if not criteria:
        print("No criteria defined. Use 'add-criterion' first.")
        return

    scored = []
    for c in criteria:
        gap = c["max_score"] - c["current_score"]
        priority = round(c["weight"] * gap / _effort_multiplier(c["effort"]), 1)
        scored.append({**c, "gap": gap, "priority": priority})

    scored.sort(key=lambda x: x["priority"], reverse=True)
    total_max = sum(c["max_score"] for c in scored)
    total_current = sum(c["current_score"] for c in scored)

    print("\n" + "=" * 80)
    print("GAP ANALYSIS — Points Left on Table")
    print("=" * 80)
    print(f"{'Criterion':<25} {'Weight':>6} {'Score':>6} {'Max':>6} {'Gap':>6} {'Effort':>8} {'Priority':>8}")
    print("-" * 80)
    for s in scored:
        print(f"{s['name']:<25} {s['weight']:>6.1f} {s['current_score']:>6.1f} {s['max_score']:>6.1f} {s['gap']:>6.1f} {s['effort']:>8} {s['priority']:>8.1f}")
    print("-" * 80)
    print(f"{'TOTAL':<25} {sum(c['weight'] for c in scored):>6.1f} {total_current:>6.1f} {total_max:>6.1f} {total_max - total_current:>6.1f}")
    print(f"\nScore: {total_current:.1f} / {total_max:.1f} ({100 * total_current / total_max:.1f}%)")
    print(f"Points remaining: {total_max - total_current:.1f}")
    print(f"\nTOP PRIORITIES (highest ROI):")
    for i, s in enumerate(scored[:3], 1):
        print(f"  {i}. {s['name']} — {s['gap']:.1f} point gap, {s['effort']} effort (priority: {s['priority']:.1f})")

    # Update state
    gap_lines = [f"Score: {total_current:.1f}/{total_max:.1f} ({100 * total_current / total_max:.1f}%)"]
    for i, s in enumerate(scored[:3], 1):
        gap_lines.append(f"{i}. {s['name']}: {s['gap']:.1f} gap, {s['effort']} effort")
    state["gap_analysis"] = "\n".join(gap_lines)
    save_state(state)


def show_state(args):
    if Path(STATE_FILE).exists():
        print(Path(STATE_FILE).read_text())
    else:
        print("No challenge state. Run 'init' first.")


def main():
    parser = argparse.ArgumentParser(description="Challenge State Manager")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("init")
    p.add_argument("name")
    p.add_argument("platform")
    p.add_argument("deadline")

    p = sub.add_parser("update-status")
    p.add_argument("status")

    p = sub.add_parser("add-decision")
    p.add_argument("decision")
    p.add_argument("reasoning")

    p = sub.add_parser("add-agent")
    p.add_argument("agent")
    p.add_argument("assignment")

    p = sub.add_parser("add-criterion")
    p.add_argument("name")
    p.add_argument("weight", type=float)
    p.add_argument("current", type=float, nargs="?", default=0)
    p.add_argument("effort", nargs="?", default="medium")

    p = sub.add_parser("score-criterion")
    p.add_argument("name")
    p.add_argument("score", type=float)

    sub.add_parser("gap-analysis")
    sub.add_parser("show")

    args = parser.parse_args()
    commands = {
        "init": init_state, "update-status": update_status,
        "add-decision": add_decision, "add-agent": add_agent,
        "add-criterion": add_criterion, "score-criterion": score_criterion,
        "gap-analysis": gap_analysis, "show": show_state,
    }
    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
