#!/usr/bin/env python3
"""
Memory Checkpoint Manager — Persistent progress tracking that survives
context compaction, session restarts, and long competition runs.

Usage:
    python memory_checkpoint.py init "Challenge Name" "Kaggle" "2026-04-01"
    python memory_checkpoint.py experiment "Added target encoding" 0.834 0.828 "kept"
    python memory_checkpoint.py fail "PCA on all features" "Lost signal from categoricals"
    python memory_checkpoint.py score --cv 0.841 --lb 0.835
    python memory_checkpoint.py checkpoint
    python memory_checkpoint.py resume
    python memory_checkpoint.py status
    python memory_checkpoint.py history
    python memory_checkpoint.py next-action "Try CatBoost ensemble"
"""

import argparse
import csv
import json
import os
import sys
from datetime import datetime
from pathlib import Path

STATE_DIR = Path(".")
CHECKPOINT_FILE = STATE_DIR / "CHECKPOINT.md"
EXPERIMENTS_FILE = STATE_DIR / "experiments" / "experiment_log.csv"
FAILED_FILE = STATE_DIR / "experiments" / "failed_experiments.txt"
BEST_CONFIG_FILE = STATE_DIR / "experiments" / "best_config.json"
STATE_JSON = STATE_DIR / ".memory_state.json"


def ensure_dirs():
    (STATE_DIR / "experiments").mkdir(parents=True, exist_ok=True)
    (STATE_DIR / "models").mkdir(parents=True, exist_ok=True)
    (STATE_DIR / "features").mkdir(parents=True, exist_ok=True)
    (STATE_DIR / "submissions").mkdir(parents=True, exist_ok=True)


def load_state():
    if STATE_JSON.exists():
        return json.loads(STATE_JSON.read_text())
    return None


def save_state(state):
    state["last_updated"] = datetime.now().isoformat()
    STATE_JSON.write_text(json.dumps(state, indent=2))


def init(args):
    ensure_dirs()
    state = {
        "challenge": args.name,
        "platform": args.platform,
        "deadline": args.deadline,
        "created": datetime.now().isoformat(),
        "last_updated": datetime.now().isoformat(),
        "phase": "Phase 0: Intelligence",
        "iteration": 0,
        "best_cv": None,
        "best_lb": None,
        "best_cv_iteration": None,
        "best_lb_iteration": None,
        "current_cv": None,
        "current_lb": None,
        "target_score": None,
        "approach": "Not yet defined",
        "what_worked": [],
        "what_failed": [],
        "next_actions": [],
        "decisions": [],
        "domain_insights": [],
        "submissions_count": 0,
        "time_spent_hours": 0,
    }
    save_state(state)

    # Initialize experiment log
    if not EXPERIMENTS_FILE.exists():
        with open(EXPERIMENTS_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "id", "timestamp", "description", "cv_score", "lb_score",
                "delta_cv", "delta_lb", "verdict", "notes"
            ])

    # Initialize failed experiments
    if not FAILED_FILE.exists():
        FAILED_FILE.write_text("# Failed Experiments — Do NOT Retry\n\n")

    print(f"Initialized: {args.name}")
    print(f"Files created in: {STATE_DIR.resolve()}")


def experiment(args):
    state = load_state()
    if not state:
        print("No state. Run 'init' first.")
        return

    state["iteration"] += 1
    iteration = state["iteration"]

    cv = float(args.cv_score) if args.cv_score else None
    lb = float(args.lb_score) if args.lb_score else None

    # Calculate deltas
    delta_cv = cv - state["current_cv"] if cv and state["current_cv"] else None
    delta_lb = lb - state["current_lb"] if lb and state["current_lb"] else None

    verdict = args.verdict.lower()

    # Update state
    if verdict == "kept" and cv:
        state["current_cv"] = cv
        if state["best_cv"] is None or cv > state["best_cv"]:
            state["best_cv"] = cv
            state["best_cv_iteration"] = iteration
        state["what_worked"].append(f"#{iteration}: {args.description}")

    if verdict == "kept" and lb:
        state["current_lb"] = lb
        if state["best_lb"] is None or lb > state["best_lb"]:
            state["best_lb"] = lb
            state["best_lb_iteration"] = iteration

    if verdict in ("reverted", "no"):
        state["what_failed"].append(f"#{iteration}: {args.description}")

    save_state(state)

    # Log to CSV
    with open(EXPERIMENTS_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            iteration, datetime.now().isoformat(), args.description,
            cv, lb, f"{delta_cv:+.6f}" if delta_cv else "",
            f"{delta_lb:+.6f}" if delta_lb else "", verdict,
            args.notes if hasattr(args, "notes") and args.notes else ""
        ])

    sign_cv = "+" if delta_cv and delta_cv > 0 else ""
    print(f"Experiment #{iteration}: {args.description}")
    if cv:
        print(f"  CV: {cv:.6f} ({sign_cv}{delta_cv:.6f})" if delta_cv else f"  CV: {cv:.6f}")
    if lb:
        print(f"  LB: {lb:.6f}")
    print(f"  Verdict: {verdict.upper()}")


def fail(args):
    state = load_state()
    if state:
        state["what_failed"].append(args.description)
        save_state(state)

    with open(FAILED_FILE, "a") as f:
        f.write(f"- {args.description}: {args.reason}\n")

    print(f"Logged failure: {args.description}")
    print(f"  Reason: {args.reason}")


def update_score(args):
    state = load_state()
    if not state:
        print("No state. Run 'init' first.")
        return

    if args.cv:
        state["current_cv"] = float(args.cv)
        if state["best_cv"] is None or float(args.cv) > state["best_cv"]:
            state["best_cv"] = float(args.cv)
            state["best_cv_iteration"] = state["iteration"]

    if args.lb:
        state["current_lb"] = float(args.lb)
        state["submissions_count"] += 1
        if state["best_lb"] is None or float(args.lb) > state["best_lb"]:
            state["best_lb"] = float(args.lb)
            state["best_lb_iteration"] = state["iteration"]

    if args.target:
        state["target_score"] = float(args.target)

    save_state(state)
    print(f"Scores updated: CV={state['current_cv']}, LB={state['current_lb']}")
    if state["target_score"]:
        gap = state["target_score"] - (state["current_lb"] or state["current_cv"] or 0)
        print(f"Gap to target: {gap:.6f}")


def add_next_action(args):
    state = load_state()
    if state:
        state["next_actions"].append(args.action)
        save_state(state)
        print(f"Next action added: {args.action}")


def checkpoint(args):
    state = load_state()
    if not state:
        print("No state. Run 'init' first.")
        return

    # Read experiment history
    experiments_text = ""
    if EXPERIMENTS_FILE.exists():
        with open(EXPERIMENTS_FILE, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                kept = "✓" if row.get("verdict", "").lower() in ("kept", "yes") else "✗"
                experiments_text += f"  {kept} #{row['id']}: {row['description']} → CV={row.get('cv_score', '?')} ({row.get('delta_cv', '')})\n"

    # Read failed experiments
    failed_text = ""
    if FAILED_FILE.exists():
        failed_text = FAILED_FILE.read_text()

    target = state.get("target_score", "unknown")
    best_score = state.get("best_lb") or state.get("best_cv") or 0
    gap = f"{float(target) - float(best_score):.6f}" if target != "unknown" and best_score else "unknown"

    checkpoint_text = f"""╔══════════════════════════════════════════════════════════════╗
║ CHECKPOINT: {state['challenge']:<47}║
║ Timestamp: {datetime.now().isoformat():<49}║
║ Phase: {state['phase']:<53}║
║ Iteration: {state['iteration']:<49}║
╠══════════════════════════════════════════════════════════════╣
║ SCORES:
║   Current CV:  {state.get('current_cv', 'N/A')}
║   Current LB:  {state.get('current_lb', 'N/A')}
║   Best CV:     {state.get('best_cv', 'N/A')} (iteration #{state.get('best_cv_iteration', '?')})
║   Best LB:     {state.get('best_lb', 'N/A')} (iteration #{state.get('best_lb_iteration', '?')})
║   Target:      {target}
║   Gap:         {gap}
║
║ APPROACH: {state.get('approach', 'Not defined')}
║
║ EXPERIMENTS:
{experiments_text}║
║ WHAT WORKED:
"""
    for w in state.get("what_worked", [])[-10:]:
        checkpoint_text += f"║   • {w}\n"

    checkpoint_text += "║\n║ WHAT FAILED (do NOT retry):\n"
    for f_item in state.get("what_failed", [])[-10:]:
        checkpoint_text += f"║   • {f_item}\n"

    checkpoint_text += "║\n║ NEXT ACTIONS:\n"
    for i, a in enumerate(state.get("next_actions", [])[:5], 1):
        checkpoint_text += f"║   {i}. {a}\n"

    checkpoint_text += "║\n║ DECISIONS:\n"
    for d in state.get("decisions", [])[-5:]:
        checkpoint_text += f"║   • {d}\n"

    checkpoint_text += "║\n║ DOMAIN INSIGHTS:\n"
    for d in state.get("domain_insights", [])[-5:]:
        checkpoint_text += f"║   • {d}\n"

    checkpoint_text += f"""║
║ Deadline: {state.get('deadline', 'unknown')}
║ Submissions made: {state.get('submissions_count', 0)}
╚══════════════════════════════════════════════════════════════╝

TO RESUME: Paste this checkpoint and say "Continue from this checkpoint."
"""

    CHECKPOINT_FILE.write_text(checkpoint_text)
    print(checkpoint_text)


def resume(args):
    if CHECKPOINT_FILE.exists():
        print(CHECKPOINT_FILE.read_text())
    elif STATE_JSON.exists():
        checkpoint(args)
    else:
        print("No checkpoint or state found. Run 'init' first.")


def status(args):
    state = load_state()
    if not state:
        print("No state. Run 'init' first.")
        return

    print(f"\n{'=' * 50}")
    print(f"Challenge: {state['challenge']}")
    print(f"Phase: {state['phase']}")
    print(f"Iteration: {state['iteration']}")
    print(f"Best CV: {state.get('best_cv', 'N/A')}")
    print(f"Best LB: {state.get('best_lb', 'N/A')}")
    print(f"Current CV: {state.get('current_cv', 'N/A')}")
    print(f"Submissions: {state.get('submissions_count', 0)}")
    print(f"Deadline: {state.get('deadline', 'unknown')}")
    if state.get("next_actions"):
        print(f"\nNext actions:")
        for i, a in enumerate(state["next_actions"][:3], 1):
            print(f"  {i}. {a}")
    print(f"{'=' * 50}\n")


def history(args):
    if not EXPERIMENTS_FILE.exists():
        print("No experiments logged yet.")
        return

    print(f"\n{'Exp':<5} {'Description':<40} {'CV':>10} {'ΔCV':>10} {'Verdict':>8}")
    print("-" * 75)
    with open(EXPERIMENTS_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            desc = row["description"][:38]
            cv = row.get("cv_score", "")
            dcv = row.get("delta_cv", "")
            v = row.get("verdict", "")
            print(f"#{row['id']:<4} {desc:<40} {cv:>10} {dcv:>10} {v:>8}")

    # Show failed experiments
    if FAILED_FILE.exists():
        content = FAILED_FILE.read_text().strip()
        if content.count("\n") > 1:
            print(f"\nFailed experiments (DO NOT RETRY):")
            for line in content.split("\n")[2:]:  # skip header
                if line.strip():
                    print(f"  {line}")


def main():
    parser = argparse.ArgumentParser(description="Memory Checkpoint Manager")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("init")
    p.add_argument("name")
    p.add_argument("platform")
    p.add_argument("deadline")

    p = sub.add_parser("experiment")
    p.add_argument("description")
    p.add_argument("cv_score", nargs="?")
    p.add_argument("lb_score", nargs="?")
    p.add_argument("verdict", nargs="?", default="kept")
    p.add_argument("--notes", default="")

    p = sub.add_parser("fail")
    p.add_argument("description")
    p.add_argument("reason")

    p = sub.add_parser("score")
    p.add_argument("--cv", type=float)
    p.add_argument("--lb", type=float)
    p.add_argument("--target", type=float)

    p = sub.add_parser("next-action")
    p.add_argument("action")

    sub.add_parser("checkpoint")
    sub.add_parser("resume")
    sub.add_parser("status")
    sub.add_parser("history")

    args = parser.parse_args()
    cmds = {
        "init": init, "experiment": experiment, "fail": fail,
        "score": update_score, "next-action": add_next_action,
        "checkpoint": checkpoint, "resume": resume,
        "status": status, "history": history,
    }

    if args.command in cmds:
        cmds[args.command](args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
