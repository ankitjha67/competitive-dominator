#!/usr/bin/env python3
"""
Beast Mode Memory Engine — Persistent state across iterations and sessions.

Usage:
    python memory_engine.py init "Challenge Name" "Platform" "2026-04-01" --target 0.90
    python memory_engine.py iterate --approach "LGB baseline" --score 0.82 --worked "basic features" --failed "nothing yet" --next "target encoding"
    python memory_engine.py decide "Use StratifiedKFold" "Matches competition eval"
    python memory_engine.py idea "Try stacking" "+0.01-0.02" "high"
    python memory_engine.py tried "target_encoding" true "+0.020"
    python memory_engine.py status
    python memory_engine.py export
    python memory_engine.py gap
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

MEMORY_FILE = ".beast_memory.json"
STATE_FILE = "CHALLENGE_STATE.md"


def load():
    if Path(MEMORY_FILE).exists():
        return json.loads(Path(MEMORY_FILE).read_text())
    return None


def save(mem):
    mem["meta"]["last_updated"] = datetime.now().isoformat()
    Path(MEMORY_FILE).write_text(json.dumps(mem, indent=2))
    _rebuild_state_doc(mem)


def _rebuild_state_doc(mem):
    lines = [
        f"# CHALLENGE STATE: {mem['meta']['challenge']}",
        f"> Platform: {mem['meta']['platform']} | Deadline: {mem['meta']['deadline']}",
        f"> Best Score: **{mem['scores']['best']}** (iter #{mem['scores']['best_iteration']}) | "
        f"Target: {mem['scores']['leaderboard_target']} | Gap: {mem['scores']['gap_to_target']:.4f}",
        f"> Updated: {mem['meta']['last_updated']}",
        "",
        "## Score History",
        " → ".join(f"{s}" for s in mem['scores']['history']),
        "",
        "## Iteration Log",
        "| # | Approach | Score | Delta | Worked | Failed |",
        "|---|---------|-------|-------|--------|--------|",
    ]
    for it in mem["iterations"]:
        d = f"+{it['delta']:.4f}" if it['delta'] and it['delta'] > 0 else (
            f"{it['delta']:.4f}" if it['delta'] else "—")
        lines.append(f"| {it['id']} | {it['approach'][:40]} | {it['score']} | {d} | "
                     f"{(it.get('what_worked') or '—')[:30]} | {(it.get('what_failed') or '—')[:30]} |")

    lines.extend(["", "## Decisions"])
    for d in mem["decisions"]:
        lines.append(f"- **#{d['id']}**: {d['decision']} — {d['reasoning']}")

    lines.extend(["", "## Techniques Status"])
    for tech, info in mem["techniques_tried"].items():
        status = "✓ KEEP" if info.get("keep") else ("✗ SKIP" if info.get("tried") else "⬜ UNTRIED")
        impact = info.get("score_impact", "")
        lines.append(f"- {tech}: {status} {impact}")

    lines.extend(["", "## Remaining Ideas (Priority Order)"])
    for idea in sorted(mem["remaining_ideas"], key=lambda x: x.get("priority", 99)):
        lines.append(f"- P{idea.get('priority', '?')}: {idea['idea']} (est: {idea.get('expected_gain', '?')}, "
                     f"effort: {idea.get('effort', '?')})")

    if mem["iterations"]:
        last = mem["iterations"][-1]
        lines.extend(["", f"## Next Planned: {last.get('next_try', 'TBD')}"])

    Path(STATE_FILE).write_text("\n".join(lines))


def cmd_init(args):
    mem = {
        "meta": {
            "challenge": args.name,
            "platform": args.platform,
            "deadline": args.deadline,
            "created": datetime.now().isoformat(),
            "last_updated": datetime.now().isoformat(),
            "total_iterations": 0,
        },
        "scores": {
            "best": 0, "best_iteration": 0, "current": 0,
            "leaderboard_target": args.target or 0,
            "gap_to_target": args.target or 0,
            "history": [],
        },
        "iterations": [],
        "decisions": [],
        "external_data": [],
        "remaining_ideas": [],
        "techniques_tried": {
            "proper_cv": {"tried": False}, "target_encoding": {"tried": False},
            "feature_interactions": {"tried": False}, "aggregation_features": {"tried": False},
            "hyperparameter_tuning": {"tried": False}, "multi_model": {"tried": False},
            "simple_ensemble": {"tried": False}, "stacking": {"tried": False},
            "external_data": {"tried": False}, "neural_features": {"tried": False},
            "pseudo_labeling": {"tried": False}, "post_processing": {"tried": False},
            "adversarial_validation": {"tried": False}, "custom_loss": {"tried": False},
            "augmentation": {"tried": False}, "seed_averaging": {"tried": False},
        },
    }
    save(mem)
    print(f"✓ Initialized: {args.name} (target: {args.target})")


def cmd_iterate(args):
    mem = load()
    if not mem:
        print("No memory. Run 'init' first.")
        return

    n = len(mem["iterations"]) + 1
    prev_score = mem["scores"]["current"] if mem["scores"]["history"] else None
    delta = (args.score - prev_score) if prev_score else None

    iteration = {
        "id": n,
        "timestamp": datetime.now().isoformat(),
        "approach": args.approach,
        "score": args.score,
        "delta": round(delta, 6) if delta is not None else None,
        "what_worked": args.worked,
        "what_failed": args.failed,
        "next_try": args.next,
        "time_spent_minutes": args.time if hasattr(args, "time") and args.time else None,
    }
    mem["iterations"].append(iteration)
    mem["scores"]["history"].append(args.score)
    mem["scores"]["current"] = args.score
    mem["meta"]["total_iterations"] = n

    if args.score > mem["scores"]["best"]:
        mem["scores"]["best"] = args.score
        mem["scores"]["best_iteration"] = n

    mem["scores"]["gap_to_target"] = round(
        mem["scores"]["leaderboard_target"] - mem["scores"]["best"], 6
    )

    save(mem)
    indicator = "▲" if delta and delta > 0 else ("▼" if delta and delta < 0 else "—")
    print(f"✓ Iteration #{n}: {args.score} ({indicator} {abs(delta):.4f})" if delta else
          f"✓ Iteration #{n}: {args.score} (baseline)")
    print(f"  Best: {mem['scores']['best']} | Gap to target: {mem['scores']['gap_to_target']:.4f}")


def cmd_decide(args):
    mem = load()
    n = len(mem["decisions"]) + 1
    mem["decisions"].append({"id": n, "decision": args.decision, "reasoning": args.reasoning})
    save(mem)
    print(f"✓ Decision #{n}: {args.decision}")


def cmd_idea(args):
    mem = load()
    priority = len(mem["remaining_ideas"]) + 1
    mem["remaining_ideas"].append({
        "idea": args.idea, "expected_gain": args.gain, "effort": args.effort,
        "priority": int(args.priority) if args.priority else priority,
    })
    save(mem)
    print(f"✓ Idea queued: {args.idea}")


def cmd_tried(args):
    mem = load()
    tech = args.technique.lower().replace(" ", "_")
    mem["techniques_tried"][tech] = {
        "tried": True, "keep": args.keep.lower() in ("true", "yes", "1"),
        "score_impact": args.impact,
    }
    # Remove from remaining ideas if present
    mem["remaining_ideas"] = [i for i in mem["remaining_ideas"]
                              if tech not in i["idea"].lower().replace(" ", "_")]
    save(mem)
    status = "KEEP" if args.keep.lower() in ("true", "yes", "1") else "SKIP"
    print(f"✓ {tech}: {status} ({args.impact})")


def cmd_status(args):
    mem = load()
    if not mem:
        print("No memory. Run 'init' first.")
        return
    print(Path(STATE_FILE).read_text())


def cmd_export(args):
    """Export compact state for pasting into new conversation."""
    mem = load()
    if not mem:
        print("No memory.")
        return

    lines = [
        f"╔══════════════════════════════════════════════════════╗",
        f"║ BEAST MODE STATE: {mem['meta']['challenge']:<35}║",
        f"║ Score: {mem['scores']['best']} → Target: {mem['scores']['leaderboard_target']}"
        f" | Iter: {mem['meta']['total_iterations']:<12}║",
        f"╠══════════════════════════════════════════════════════╣",
    ]
    for it in mem["iterations"]:
        d = f"+{it['delta']:.3f}" if it['delta'] and it['delta'] > 0 else (
            f"{it['delta']:.3f}" if it['delta'] else "base")
        best = " ← BEST" if it['score'] == mem['scores']['best'] else ""
        lines.append(f"║ #{it['id']}: {it['approach'][:35]:<35} → {it['score']} ({d}){best}")

    tried = [k for k, v in mem["techniques_tried"].items() if v.get("tried")]
    untried = [k for k, v in mem["techniques_tried"].items() if not v.get("tried")]
    lines.append(f"║ TRIED: {', '.join(tried[:6])}")
    if len(tried) > 6:
        lines.append(f"║   + {', '.join(tried[6:])}")
    lines.append(f"║ UNTRIED: {', '.join(untried[:5])}")
    if len(untried) > 5:
        lines.append(f"║   + {', '.join(untried[5:])}")

    if mem["iterations"]:
        lines.append(f"║ NEXT: {mem['iterations'][-1].get('next_try', 'TBD')}")
    lines.append(f"╚══════════════════════════════════════════════════════╝")
    lines.append(f'TO CONTINUE: Paste this + say "resume beast mode"')

    print("\n".join(lines))


def cmd_gap(args):
    """Analyze the score gap and suggest next actions."""
    mem = load()
    if not mem or not mem["scores"]["history"]:
        print("No scores yet.")
        return

    best = mem["scores"]["best"]
    target = mem["scores"]["leaderboard_target"]
    gap = target - best

    print(f"\n{'='*60}")
    print(f"SCORE GAP ANALYSIS")
    print(f"{'='*60}")
    print(f"Best Score:  {best}")
    print(f"Target:      {target}")
    print(f"Gap:         {gap:.4f}")
    print(f"Iterations:  {len(mem['iterations'])}")

    # Trend analysis
    if len(mem["scores"]["history"]) >= 3:
        recent = mem["scores"]["history"][-3:]
        trend = recent[-1] - recent[0]
        rate = trend / 2  # per iteration
        iters_needed = gap / rate if rate > 0 else float('inf')
        print(f"Recent trend: {'+' if trend > 0 else ''}{trend:.4f} over last 3 iters")
        print(f"At current rate: ~{iters_needed:.0f} more iterations needed")

    # Untried techniques
    untried = [(k, v) for k, v in mem["techniques_tried"].items() if not v.get("tried")]
    if untried:
        print(f"\nUNTRIED TECHNIQUES ({len(untried)}):")
        for tech, _ in untried:
            print(f"  ⬜ {tech}")

    # Remaining ideas
    if mem["remaining_ideas"]:
        print(f"\nIDEA QUEUE ({len(mem['remaining_ideas'])}):")
        for idea in sorted(mem["remaining_ideas"], key=lambda x: x.get("priority", 99)):
            print(f"  P{idea.get('priority', '?')}: {idea['idea']} "
                  f"(est: {idea.get('expected_gain', '?')}, effort: {idea.get('effort', '?')})")


def main():
    parser = argparse.ArgumentParser(description="Beast Mode Memory Engine")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("init")
    p.add_argument("name")
    p.add_argument("platform")
    p.add_argument("deadline")
    p.add_argument("--target", type=float, default=0)

    p = sub.add_parser("iterate")
    p.add_argument("--approach", required=True)
    p.add_argument("--score", required=True, type=float)
    p.add_argument("--worked", default="")
    p.add_argument("--failed", default="")
    p.add_argument("--next", default="")
    p.add_argument("--time", type=int, default=0)

    p = sub.add_parser("decide")
    p.add_argument("decision")
    p.add_argument("reasoning")

    p = sub.add_parser("idea")
    p.add_argument("idea")
    p.add_argument("gain", nargs="?", default="unknown")
    p.add_argument("effort", nargs="?", default="medium")
    p.add_argument("priority", nargs="?", default=None)

    p = sub.add_parser("tried")
    p.add_argument("technique")
    p.add_argument("keep")
    p.add_argument("impact", nargs="?", default="")

    sub.add_parser("status")
    sub.add_parser("export")
    sub.add_parser("gap")

    args = parser.parse_args()
    cmds = {
        "init": cmd_init, "iterate": cmd_iterate, "decide": cmd_decide,
        "idea": cmd_idea, "tried": cmd_tried, "status": cmd_status,
        "export": cmd_export, "gap": cmd_gap,
    }
    if args.command in cmds:
        cmds[args.command](args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
