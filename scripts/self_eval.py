#!/usr/bin/env python3
"""
Self-Evaluation Scoring Engine

Evaluates the current solution against the challenge's scoring criteria.
Produces a gap analysis showing where points are being left on the table.

Usage:
    python self_eval.py --criteria criteria.json --solution-dir ./solution/
"""

import argparse
import json
import subprocess
import time
import sys
from pathlib import Path
from dataclasses import dataclass, asdict


@dataclass
class CriterionScore:
    name: str
    weight: float
    max_score: float
    current_score: float
    gap: float
    fix_effort: str  # "low", "medium", "high"
    priority: float  # weight * gap / effort_multiplier
    notes: str


def effort_to_multiplier(effort: str) -> float:
    return {"low": 1.0, "medium": 2.0, "high": 4.0}.get(effort, 2.0)


def run_solution_test(solution_cmd: str, input_data: str, timeout: float = 10.0):
    """Run the solution and capture output + timing."""
    try:
        start = time.perf_counter()
        result = subprocess.run(
            solution_cmd.split(),
            input=input_data,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        elapsed = time.perf_counter() - start
        return {
            "output": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode,
            "elapsed": elapsed,
            "timeout": False,
        }
    except subprocess.TimeoutExpired:
        return {
            "output": "",
            "stderr": "TIMEOUT",
            "returncode": -1,
            "elapsed": timeout,
            "timeout": True,
        }


def evaluate_criteria(criteria_file: str, solution_dir: str):
    """Evaluate solution against all criteria."""
    criteria = json.loads(Path(criteria_file).read_text())
    scores = []
    
    for criterion in criteria.get("criteria", []):
        score = CriterionScore(
            name=criterion["name"],
            weight=criterion["weight"],
            max_score=criterion.get("max_score", criterion["weight"]),
            current_score=criterion.get("self_assessed_score", 0),
            gap=criterion.get("max_score", criterion["weight"]) - criterion.get("self_assessed_score", 0),
            fix_effort=criterion.get("fix_effort", "medium"),
            priority=0,
            notes=criterion.get("notes", ""),
        )
        score.priority = round(
            score.weight * score.gap / effort_to_multiplier(score.fix_effort), 2
        )
        scores.append(score)
    
    # Sort by priority (highest first)
    scores.sort(key=lambda s: s.priority, reverse=True)
    return scores


def print_gap_analysis(scores: list):
    """Print a formatted gap analysis table."""
    total_weight = sum(s.weight for s in scores)
    total_current = sum(s.current_score for s in scores)
    total_max = sum(s.max_score for s in scores)
    
    print("\n" + "=" * 90)
    print("SELF-EVALUATION GAP ANALYSIS")
    print("=" * 90)
    print(f"{'Criterion':<30} {'Weight':>6} {'Score':>6} {'Max':>6} {'Gap':>6} {'Effort':>8} {'Priority':>8}")
    print("-" * 90)
    
    for s in scores:
        print(f"{s.name:<30} {s.weight:>6.1f} {s.current_score:>6.1f} {s.max_score:>6.1f} {s.gap:>6.1f} {s.fix_effort:>8} {s.priority:>8.1f}")
    
    print("-" * 90)
    print(f"{'TOTAL':<30} {total_weight:>6.1f} {total_current:>6.1f} {total_max:>6.1f} {total_max - total_current:>6.1f}")
    print(f"\nCurrent Score: {total_current:.1f} / {total_max:.1f} ({100*total_current/total_max:.1f}%)")
    print(f"Points Left on Table: {total_max - total_current:.1f}")
    print()
    
    # Top 3 priorities
    print("TOP PRIORITIES (highest ROI):")
    for i, s in enumerate(scores[:3], 1):
        print(f"  {i}. {s.name} — {s.gap:.1f} point gap, {s.fix_effort} effort")
        if s.notes:
            print(f"     Notes: {s.notes}")
    print()


def generate_criteria_template(output_file: str):
    """Generate a template criteria file for the user to fill in."""
    template = {
        "challenge": "Challenge Name",
        "criteria": [
            {
                "name": "Correctness",
                "weight": 40,
                "max_score": 40,
                "self_assessed_score": 0,
                "fix_effort": "medium",
                "notes": "Does the solution produce correct output for all inputs?"
            },
            {
                "name": "Performance",
                "weight": 20,
                "max_score": 20,
                "self_assessed_score": 0,
                "fix_effort": "high",
                "notes": "Does the solution run within time and memory limits?"
            },
            {
                "name": "Code Quality",
                "weight": 15,
                "max_score": 15,
                "self_assessed_score": 0,
                "fix_effort": "low",
                "notes": "Clean code, documentation, proper structure"
            },
            {
                "name": "Edge Cases",
                "weight": 10,
                "max_score": 10,
                "self_assessed_score": 0,
                "fix_effort": "medium",
                "notes": "Handles all edge cases gracefully"
            },
            {
                "name": "Documentation",
                "weight": 10,
                "max_score": 10,
                "self_assessed_score": 0,
                "fix_effort": "low",
                "notes": "README, inline comments, approach description"
            },
            {
                "name": "Innovation",
                "weight": 5,
                "max_score": 5,
                "self_assessed_score": 0,
                "fix_effort": "high",
                "notes": "Creative approach, novel solution"
            },
        ]
    }
    Path(output_file).write_text(json.dumps(template, indent=2))
    print(f"Template written to {output_file}")
    print("Edit the criteria to match your challenge's scoring, then run evaluate.")


def main():
    parser = argparse.ArgumentParser(description="Self-Evaluation Scoring Engine")
    sub = parser.add_subparsers(dest="command")
    
    eval_p = sub.add_parser("evaluate", help="Evaluate solution against criteria")
    eval_p.add_argument("--criteria", required=True, help="Path to criteria JSON file")
    eval_p.add_argument("--solution-dir", default=".", help="Path to solution directory")
    eval_p.add_argument("--output", help="Save results to JSON file")
    
    template_p = sub.add_parser("template", help="Generate a criteria template")
    template_p.add_argument("--output", default="criteria.json", help="Output file path")
    
    args = parser.parse_args()
    
    if args.command == "evaluate":
        scores = evaluate_criteria(args.criteria, args.solution_dir)
        print_gap_analysis(scores)
        if args.output:
            Path(args.output).write_text(json.dumps([asdict(s) for s in scores], indent=2))
            print(f"Results saved to {args.output}")
    elif args.command == "template":
        generate_criteria_template(args.output)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
