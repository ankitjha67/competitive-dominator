#!/usr/bin/env python3
"""
Challenge State Document Generator

Creates and manages the CHALLENGE_STATE.md file that serves as the single
source of truth for a competitive coding challenge. This prevents memory
loss during long sessions and context compaction.

Usage:
    python challenge_state.py init "Challenge Name" "Platform" "Deadline"
    python challenge_state.py update-status "Phase 3: Implementation"
    python challenge_state.py add-decision "Chose LightGBM over XGBoost because faster training"
    python challenge_state.py add-agent "Data Scientist" "Feature engineering"
    python challenge_state.py show
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

STATE_FILE = "CHALLENGE_STATE.md"

TEMPLATE = """# Challenge State Document

> **Last Updated:** {timestamp}
> **Status:** {status}

## Challenge Information
- **Name:** {name}
- **Platform/Source:** {platform}
- **Deadline:** {deadline}
- **Language/Stack Constraints:** {constraints}

## Evaluation Criteria (RANKED BY WEIGHT)
{criteria}

## Input Format
{input_format}

## Output Format
{output_format}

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

## Progress Log
{progress}
"""


def init_state(args):
    """Initialize a new challenge state document."""
    state = {
        "timestamp": datetime.now().isoformat(),
        "status": "Phase 0: Intelligence Gathering",
        "name": args.name,
        "platform": args.platform,
        "deadline": args.deadline,
        "constraints": "TBD — analyze challenge spec",
        "criteria": "1. TBD — extract from challenge description",
        "input_format": "TBD — parse from challenge spec",
        "output_format": "TBD — parse from challenge spec",
        "constraints_detail": "TBD — time limits, memory limits, data size",
        "sample_io": "TBD — paste sample inputs and outputs",
        "hidden_requirements": "TBD — identify after thorough spec reading",
        "anti_patterns": "TBD — research common mistakes",
        "agents": "| Agent | Assignment | Status |\n|-------|-----------|--------|\n| CPM | Scoring rubric analysis | Pending |",
        "decisions": "| # | Decision | Reasoning | Date |\n|---|----------|-----------|------|\n| 1 | Challenge accepted | Starting analysis | {date} |".format(date=datetime.now().strftime("%Y-%m-%d")),
        "progress": "- [{date}] Challenge state initialized".format(date=datetime.now().strftime("%Y-%m-%d %H:%M")),
    }

    content = TEMPLATE.format(**state)
    Path(STATE_FILE).write_text(content)
    
    # Also save structured state for programmatic updates
    Path(".challenge_state.json").write_text(json.dumps(state, indent=2))
    
    print(f"Initialized challenge state for: {args.name}")
    print(f"State file: {STATE_FILE}")


def update_status(args):
    """Update the current phase/status."""
    state = json.loads(Path(".challenge_state.json").read_text())
    state["status"] = args.status
    state["timestamp"] = datetime.now().isoformat()
    
    # Append to progress log
    state["progress"] += f"\n- [{datetime.now().strftime('%Y-%m-%d %H:%M')}] Status → {args.status}"
    
    Path(".challenge_state.json").write_text(json.dumps(state, indent=2))
    Path(STATE_FILE).write_text(TEMPLATE.format(**state))
    
    print(f"Status updated to: {args.status}")


def add_decision(args):
    """Add a decision to the log."""
    state = json.loads(Path(".challenge_state.json").read_text())
    
    # Count existing decisions
    n = state["decisions"].count("\n|") - 1  # subtract header rows
    date = datetime.now().strftime("%Y-%m-%d")
    state["decisions"] += f"\n| {n+1} | {args.decision} | {args.reasoning} | {date} |"
    state["timestamp"] = datetime.now().isoformat()
    
    Path(".challenge_state.json").write_text(json.dumps(state, indent=2))
    Path(STATE_FILE).write_text(TEMPLATE.format(**state))
    
    print(f"Decision #{n+1} logged: {args.decision}")


def add_agent(args):
    """Add an agent assignment."""
    state = json.loads(Path(".challenge_state.json").read_text())
    state["agents"] += f"\n| {args.agent} | {args.assignment} | Active |"
    state["timestamp"] = datetime.now().isoformat()
    
    Path(".challenge_state.json").write_text(json.dumps(state, indent=2))
    Path(STATE_FILE).write_text(TEMPLATE.format(**state))
    
    print(f"Agent assigned: {args.agent} → {args.assignment}")


def show_state(args):
    """Display current state."""
    if Path(STATE_FILE).exists():
        print(Path(STATE_FILE).read_text())
    else:
        print("No challenge state found. Run 'init' first.")


def main():
    parser = argparse.ArgumentParser(description="Challenge State Manager")
    sub = parser.add_subparsers(dest="command")
    
    init_p = sub.add_parser("init")
    init_p.add_argument("name", help="Challenge name")
    init_p.add_argument("platform", help="Platform or source")
    init_p.add_argument("deadline", help="Submission deadline")
    
    status_p = sub.add_parser("update-status")
    status_p.add_argument("status", help="New status")
    
    decision_p = sub.add_parser("add-decision")
    decision_p.add_argument("decision", help="What was decided")
    decision_p.add_argument("reasoning", help="Why")
    
    agent_p = sub.add_parser("add-agent")
    agent_p.add_argument("agent", help="Agent name")
    agent_p.add_argument("assignment", help="What they're doing")
    
    sub.add_parser("show")
    
    args = parser.parse_args()
    
    commands = {
        "init": init_state,
        "update-status": update_status,
        "add-decision": add_decision,
        "add-agent": add_agent,
        "show": show_state,
    }
    
    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
