#!/usr/bin/env python3
"""
Experiment Tracker — Full iteration memory with persistent file-based storage.
This NEVER loses data. Every experiment, score, config, and decision is logged
to files that survive context compaction, session restarts, and chat history loss.

Usage:
    python experiment_tracker.py init "Kaggle Titanic"
    python experiment_tracker.py log --name "LGB_baseline" --cv 0.834 --lb 0.821 \
        --config '{"lr":0.05,"depth":7}' --features "age,fare,sex,pclass" \
        --notes "First baseline with minimal features"
    python experiment_tracker.py log --name "LGB_v2_target_enc" --cv 0.847 --lb 0.833 \
        --config '{"lr":0.05,"depth":7}' --features "age,fare,sex,pclass,embarked_te"
    python experiment_tracker.py fail --name "PCA_all_features" --reason "Lost signal from categoricals"
    python experiment_tracker.py best
    python experiment_tracker.py history
    python experiment_tracker.py compare "LGB_baseline" "LGB_v2_target_enc"
    python experiment_tracker.py suggest
    python experiment_tracker.py checkpoint
    python experiment_tracker.py resume
"""

import argparse
import csv
import json
import os
import sys
from datetime import datetime
from pathlib import Path


EXP_DIR = Path("experiments")
LOG_FILE = EXP_DIR / "experiment_log.csv"
FAILED_FILE = EXP_DIR / "failed_experiments.csv"
STATE_FILE = EXP_DIR / "tracker_state.json"
CHECKPOINT_FILE = Path("PROGRESS_CHECKPOINT.md")

CSV_HEADERS = [
    "id", "name", "timestamp", "cv_score", "lb_score", "cv_lb_gap",
    "config", "features", "notes", "duration_min", "status"
]

FAILED_HEADERS = ["id", "name", "timestamp", "reason", "lesson"]


def ensure_dirs():
    EXP_DIR.mkdir(exist_ok=True)
    if not LOG_FILE.exists():
        with open(LOG_FILE, 'w', newline='') as f:
            csv.writer(f).writerow(CSV_HEADERS)
    if not FAILED_FILE.exists():
        with open(FAILED_FILE, 'w', newline='') as f:
            csv.writer(f).writerow(FAILED_HEADERS)


def load_state():
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text())
    return {"challenge": "", "next_id": 1, "best_cv": None, "best_lb": None,
            "best_experiment": None, "total_experiments": 0, "total_failed": 0,
            "approaches_tried": [], "approaches_failed": [], "next_actions": []}


def save_state(state):
    state["last_updated"] = datetime.now().isoformat()
    STATE_FILE.write_text(json.dumps(state, indent=2))


def load_experiments():
    if not LOG_FILE.exists():
        return []
    with open(LOG_FILE, 'r') as f:
        return list(csv.DictReader(f))


def load_failures():
    if not FAILED_FILE.exists():
        return []
    with open(FAILED_FILE, 'r') as f:
        return list(csv.DictReader(f))


def init(args):
    ensure_dirs()
    state = load_state()
    state["challenge"] = args.name
    state["created"] = datetime.now().isoformat()
    save_state(state)
    print(f"Experiment tracker initialized: {args.name}")
    print(f"Log: {LOG_FILE}")
    print(f"State: {STATE_FILE}")


def log_experiment(args):
    ensure_dirs()
    state = load_state()
    exp_id = state["next_id"]
    
    cv_score = float(args.cv) if args.cv else None
    lb_score = float(args.lb) if args.lb else None
    gap = round(cv_score - lb_score, 6) if (cv_score and lb_score) else None
    
    row = {
        "id": exp_id,
        "name": args.name,
        "timestamp": datetime.now().isoformat(),
        "cv_score": cv_score,
        "lb_score": lb_score,
        "cv_lb_gap": gap,
        "config": args.config or "",
        "features": args.features or "",
        "notes": args.notes or "",
        "duration_min": args.duration or "",
        "status": "active",
    }
    
    with open(LOG_FILE, 'a', newline='') as f:
        csv.DictWriter(f, CSV_HEADERS).writerow(row)
    
    # Update state
    state["next_id"] = exp_id + 1
    state["total_experiments"] += 1
    state["approaches_tried"].append(args.name)
    
    improved_cv = False
    improved_lb = False
    
    if cv_score:
        if state["best_cv"] is None or cv_score > state["best_cv"]:
            state["best_cv"] = cv_score
            state["best_experiment"] = args.name
            improved_cv = True
    
    if lb_score:
        if state["best_lb"] is None or lb_score > state["best_lb"]:
            state["best_lb"] = lb_score
            improved_lb = True
    
    save_state(state)
    
    # Report
    status_icon = "🏆" if improved_cv or improved_lb else "📊"
    print(f"{status_icon} Experiment #{exp_id}: {args.name}")
    if cv_score:
        cv_delta = f" (NEW BEST +{cv_score - (state['best_cv'] or cv_score):.6f})" if improved_cv else ""
        print(f"  CV:  {cv_score:.6f}{cv_delta}")
    if lb_score:
        lb_delta = f" (NEW BEST)" if improved_lb else ""
        print(f"  LB:  {lb_score:.6f}{lb_delta}")
    if gap is not None:
        flag = " ⚠ OVERFIT" if gap > 0.02 else ""
        print(f"  Gap: {gap:.6f}{flag}")


def log_failure(args):
    ensure_dirs()
    state = load_state()
    exp_id = state["next_id"]
    
    row = {
        "id": exp_id,
        "name": args.name,
        "timestamp": datetime.now().isoformat(),
        "reason": args.reason,
        "lesson": args.lesson or "",
    }
    
    with open(FAILED_FILE, 'a', newline='') as f:
        csv.DictWriter(f, FAILED_HEADERS).writerow(row)
    
    state["next_id"] = exp_id + 1
    state["total_failed"] += 1
    state["approaches_failed"].append(f"{args.name}: {args.reason}")
    save_state(state)
    
    print(f"❌ Failed experiment #{exp_id}: {args.name}")
    print(f"   Reason: {args.reason}")
    if args.lesson:
        print(f"   Lesson: {args.lesson}")


def show_best(args):
    exps = load_experiments()
    if not exps:
        print("No experiments logged yet.")
        return
    
    # Sort by CV score
    scored = [e for e in exps if e["cv_score"]]
    if not scored:
        print("No scored experiments yet.")
        return
    
    scored.sort(key=lambda e: float(e["cv_score"]), reverse=True)
    
    print(f"\n{'='*80}")
    print(f"TOP EXPERIMENTS (by CV score)")
    print(f"{'='*80}")
    print(f"{'#':<4} {'Name':<30} {'CV':>10} {'LB':>10} {'Gap':>10} {'Notes'}")
    print(f"{'-'*80}")
    
    for e in scored[:10]:
        cv = float(e["cv_score"])
        lb_val = e.get("lb_score", "")
        lb = f"{float(lb_val):>10.6f}" if lb_val else f"{'—':>10}"
        gap_val = e.get("cv_lb_gap", "")
        gap = f"{float(gap_val):>10.6f}" if gap_val else f"{'—':>10}"
        notes_val = e.get("notes", "")
        notes = (notes_val[:30] + "...") if len(notes_val) > 30 else notes_val
        print(f"{e.get('id','?'):<4} {e.get('name','?'):<30} {cv:>10.6f} {lb} {gap} {notes}")
    
    state = load_state()
    print(f"\nBest CV: {state.get('best_cv', 'N/A')}")
    print(f"Best LB: {state.get('best_lb', 'N/A')}")
    print(f"Total experiments: {state.get('total_experiments', 0)}")
    print(f"Total failed: {state.get('total_failed', 0)}")


def show_history(args):
    exps = load_experiments()
    failures = load_failures()
    
    # Combine and sort by timestamp
    all_events = []
    for e in exps:
        all_events.append(("EXP", e["timestamp"], e["id"], e["name"],
                          e.get("cv_score", ""), e.get("lb_score", "")))
    for f in failures:
        all_events.append(("FAIL", f["timestamp"], f["id"], f["name"], f["reason"], ""))
    
    all_events.sort(key=lambda x: x[1])
    
    print(f"\n{'='*80}")
    print(f"FULL EXPERIMENT HISTORY")
    print(f"{'='*80}")
    
    for event_type, ts, eid, name, col5, col6 in all_events:
        time_str = ts[:16].replace("T", " ")
        if event_type == "EXP":
            cv_str = f"CV={float(col5):.6f}" if col5 else "CV=—"
            lb_str = f"LB={float(col6):.6f}" if col6 else "LB=—"
            print(f"  [{time_str}] #{eid} ✓ {name}: {cv_str}, {lb_str}")
        else:
            print(f"  [{time_str}] #{eid} ✗ {name}: {col5}")


def compare_experiments(args):
    exps = load_experiments()
    exp_a = next((e for e in exps if e["name"] == args.name_a), None)
    exp_b = next((e for e in exps if e["name"] == args.name_b), None)
    
    if not exp_a:
        print(f"Experiment '{args.name_a}' not found")
        return
    if not exp_b:
        print(f"Experiment '{args.name_b}' not found")
        return
    
    print(f"\n{'Metric':<20} {args.name_a:<20} {args.name_b:<20} {'Delta':>10}")
    print("-" * 70)
    
    if exp_a["cv_score"] and exp_b["cv_score"]:
        cv_a, cv_b = float(exp_a["cv_score"]), float(exp_b["cv_score"])
        delta = cv_b - cv_a
        direction = "↑" if delta > 0 else "↓" if delta < 0 else "="
        print(f"{'CV Score':<20} {cv_a:<20.6f} {cv_b:<20.6f} {direction}{abs(delta):>9.6f}")
    
    if exp_a["lb_score"] and exp_b["lb_score"]:
        lb_a, lb_b = float(exp_a["lb_score"]), float(exp_b["lb_score"])
        delta = lb_b - lb_a
        direction = "↑" if delta > 0 else "↓" if delta < 0 else "="
        print(f"{'LB Score':<20} {lb_a:<20.6f} {lb_b:<20.6f} {direction}{abs(delta):>9.6f}")
    
    # Config diff
    if exp_a["config"] and exp_b["config"]:
        try:
            cfg_a = json.loads(exp_a["config"])
            cfg_b = json.loads(exp_b["config"])
            all_keys = set(cfg_a.keys()) | set(cfg_b.keys())
            diffs = []
            for k in sorted(all_keys):
                va = cfg_a.get(k, "—")
                vb = cfg_b.get(k, "—")
                if va != vb:
                    diffs.append((k, va, vb))
            if diffs:
                print(f"\nConfig differences:")
                for k, va, vb in diffs:
                    print(f"  {k}: {va} → {vb}")
        except json.JSONDecodeError:
            pass


def suggest_next(args):
    state = load_state()
    exps = load_experiments()
    failures = load_failures()
    
    tried = set(state.get("approaches_tried", []))
    failed_reasons = state.get("approaches_failed", [])
    best_cv = state.get("best_cv")
    
    print(f"\n{'='*80}")
    print(f"SUGGESTED NEXT EXPERIMENTS")
    print(f"{'='*80}")
    print(f"Current best CV: {best_cv}")
    print(f"Experiments run: {len(exps)}")
    print(f"Experiments failed: {len(failures)}")
    
    # Rule-based suggestions
    suggestions = []
    
    if len(exps) == 0:
        suggestions.append(("Simple baseline (LightGBM default params)", "HIGH", "30 min"))
    elif len(exps) == 1:
        suggestions.append(("Add target encoding for categoricals", "HIGH", "30 min"))
        suggestions.append(("Add interaction features (top 5 numeric pairs)", "HIGH", "45 min"))
    elif len(exps) < 5:
        suggestions.append(("Hyperparameter tuning with Optuna (50 trials)", "HIGH", "1 hr"))
        suggestions.append(("Try XGBoost as second model family", "HIGH", "30 min"))
        suggestions.append(("Add aggregation features (groupby stats)", "MEDIUM", "45 min"))
    else:
        # Check if ensemble has been tried
        has_ensemble = any("ensemble" in name.lower() or "blend" in name.lower() for name in tried)
        if not has_ensemble:
            suggestions.append(("Ensemble: average LGB + XGB + CatBoost", "HIGH", "1 hr"))
        
        suggestions.append(("Stacking with meta-learner", "MEDIUM", "1.5 hr"))
        suggestions.append(("External data enrichment", "MEDIUM", "2 hr"))
        suggestions.append(("Pseudo-labeling (confident test predictions)", "MEDIUM", "1 hr"))
        suggestions.append(("Neural network features (tabnet/entity embeddings)", "LOW", "2 hr"))
    
    for i, (desc, priority, time_est) in enumerate(suggestions, 1):
        print(f"\n  {i}. [{priority}] {desc}")
        print(f"     Estimated time: {time_est}")
    
    print(f"\n{'='*80}")
    print(f"WHAT NOT TO TRY (already failed):")
    for reason in failed_reasons[-5:]:
        print(f"  ✗ {reason}")


def make_checkpoint(args):
    """Generate a comprehensive checkpoint that can restore full context."""
    state = load_state()
    exps = load_experiments()
    failures = load_failures()
    
    # Build checkpoint document
    lines = [
        "# PROGRESS CHECKPOINT",
        f"## Generated: {datetime.now().isoformat()}",
        f"## Challenge: {state.get('challenge', 'Unknown')}",
        "",
        "## Current State",
        f"- Best CV: {state.get('best_cv', 'N/A')}",
        f"- Best LB: {state.get('best_lb', 'N/A')}",
        f"- Best Experiment: {state.get('best_experiment', 'N/A')}",
        f"- Total Experiments: {state.get('total_experiments', 0)}",
        f"- Total Failed: {state.get('total_failed', 0)}",
        "",
        "## Experiment History (most recent first)",
    ]
    
    for e in reversed(exps[-20:]):
        cv = f"CV={e['cv_score']}" if e['cv_score'] else "CV=—"
        lb = f"LB={e['lb_score']}" if e['lb_score'] else "LB=—"
        lines.append(f"- #{e['id']} {e['name']}: {cv}, {lb} | {e.get('notes','')}")
    
    if failures:
        lines.append("")
        lines.append("## Failed Experiments (DO NOT RETRY)")
        for f in failures[-10:]:
            lines.append(f"- {f['name']}: {f['reason']}")
    
    lines.append("")
    lines.append("## Approaches Tried")
    for approach in state.get("approaches_tried", [])[-20:]:
        lines.append(f"- {approach}")
    
    lines.append("")
    lines.append("## Key Decisions")
    lines.append("(Paste from CHALLENGE_STATE.md decision log)")
    
    lines.append("")
    lines.append("## TO RESUME: Paste this entire checkpoint into a new conversation.")
    lines.append("## Claude will pick up exactly where you left off.")
    
    content = "\n".join(lines)
    CHECKPOINT_FILE.write_text(content)
    print(f"Checkpoint saved: {CHECKPOINT_FILE}")
    print(f"({len(lines)} lines, covers {len(exps)} experiments)")
    print()
    print(content)


def resume_from_checkpoint(args):
    if CHECKPOINT_FILE.exists():
        print(CHECKPOINT_FILE.read_text())
    else:
        print("No checkpoint found. Run 'checkpoint' first.")


def main():
    parser = argparse.ArgumentParser(description="Experiment Tracker")
    sub = parser.add_subparsers(dest="command")
    
    p = sub.add_parser("init")
    p.add_argument("name")
    
    p = sub.add_parser("log")
    p.add_argument("--name", required=True)
    p.add_argument("--cv", type=float)
    p.add_argument("--lb", type=float)
    p.add_argument("--config")
    p.add_argument("--features")
    p.add_argument("--notes", default="")
    p.add_argument("--duration", type=float)
    
    p = sub.add_parser("fail")
    p.add_argument("--name", required=True)
    p.add_argument("--reason", required=True)
    p.add_argument("--lesson", default="")
    
    sub.add_parser("best")
    sub.add_parser("history")
    
    p = sub.add_parser("compare")
    p.add_argument("name_a")
    p.add_argument("name_b")
    
    sub.add_parser("suggest")
    sub.add_parser("checkpoint")
    sub.add_parser("resume")
    
    args = parser.parse_args()
    
    commands = {
        "init": init, "log": log_experiment, "fail": log_failure,
        "best": show_best, "history": show_history, "compare": compare_experiments,
        "suggest": suggest_next, "checkpoint": make_checkpoint, "resume": resume_from_checkpoint,
    }
    
    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
