#!/usr/bin/env python3
"""
Stress Test & Validation Engine

Generates adversarial test cases, validates output format, and runs
stress tests comparing optimized solution against brute force.

Usage:
    python stress_test.py generate --type integers --n-max 1000 --count 100
    python stress_test.py validate --output output.txt --spec spec.json
    python stress_test.py stress --solution solution.py --brute brute.py --count 10000
    python stress_test.py benchmark --solution solution.py --timeout 2.0
"""

import argparse
import json
import os
import random
import subprocess
import sys
import time
from pathlib import Path


def generate_integer_array(n_max=1000, val_max=10**9, allow_negative=True):
    """Generate random integer array test case."""
    n = random.randint(1, n_max)
    lo = -val_max if allow_negative else 0
    arr = [random.randint(lo, val_max) for _ in range(n)]
    return f"{n}\n{' '.join(map(str, arr))}\n"


def generate_graph(n_max=100, directed=False, weighted=False):
    """Generate random graph test case."""
    n = random.randint(2, n_max)
    max_edges = n * (n - 1) // (1 if directed else 2)
    m = random.randint(0, min(max_edges, n * 3))
    edges = set()
    lines = [f"{n} {m}"]
    while len(edges) < m:
        u = random.randint(1, n)
        v = random.randint(1, n)
        if u == v:
            continue
        key = (u, v) if directed else (min(u, v), max(u, v))
        if key in edges:
            continue
        edges.add(key)
        if weighted:
            w = random.randint(1, 10**6)
            lines.append(f"{u} {v} {w}")
        else:
            lines.append(f"{u} {v}")
    return "\n".join(lines) + "\n"


def generate_string(max_len=1000, charset="abcdefghijklmnopqrstuvwxyz"):
    """Generate random string test case."""
    n = random.randint(1, max_len)
    s = "".join(random.choices(charset, k=n))
    return f"{s}\n"


def generate_matrix(n_max=50, val_max=10**9):
    """Generate random matrix test case."""
    n = random.randint(1, n_max)
    m = random.randint(1, n_max)
    lines = [f"{n} {m}"]
    for _ in range(n):
        row = [random.randint(0, val_max) for _ in range(m)]
        lines.append(" ".join(map(str, row)))
    return "\n".join(lines) + "\n"


# Edge case generators
def edge_cases_integers(n_max=1000, val_max=10**9):
    """Generate critical edge cases for integer problems."""
    cases = [
        "0\n",                                          # empty (if allowed)
        "1\n0\n",                                       # single zero
        "1\n1\n",                                       # single one
        f"1\n{val_max}\n",                              # single max
        f"1\n{-val_max}\n",                             # single min
        f"2\n{val_max} {val_max}\n",                    # two max (overflow test)
        f"2\n{-val_max} {-val_max}\n",                  # two min
        f"{n_max}\n{' '.join(['0'] * n_max)}\n",        # all zeros
        f"{n_max}\n{' '.join([str(val_max)] * n_max)}\n",  # all max
        f"{n_max}\n{' '.join(map(str, range(n_max)))}\n",  # sorted ascending
        f"{n_max}\n{' '.join(map(str, range(n_max, 0, -1)))}\n",  # sorted descending
    ]
    return cases


def run_solution(cmd, input_data, timeout=10.0):
    """Run a solution and capture output + timing."""
    try:
        start = time.perf_counter()
        proc = subprocess.run(
            cmd if isinstance(cmd, list) else cmd.split(),
            input=input_data, capture_output=True, text=True,
            timeout=timeout
        )
        elapsed = time.perf_counter() - start
        return {
            "output": proc.stdout,
            "stderr": proc.stderr,
            "returncode": proc.returncode,
            "elapsed": elapsed,
            "timeout": False,
        }
    except subprocess.TimeoutExpired:
        return {
            "output": "", "stderr": "TIMEOUT",
            "returncode": -1, "elapsed": timeout, "timeout": True,
        }


def stress_test(solution_cmd, brute_cmd, generator_fn, count=10000, timeout=5.0):
    """Compare optimized solution against brute force on random inputs."""
    print(f"Running {count} stress tests...")
    mismatches = 0
    timeouts = 0
    max_time = 0

    for i in range(count):
        test_input = generator_fn()
        
        brute_result = run_solution(brute_cmd, test_input, timeout=30.0)
        if brute_result["returncode"] != 0:
            print(f"  Brute force CRASHED on test {i + 1}: {brute_result['stderr'][:200]}")
            continue

        opt_result = run_solution(solution_cmd, test_input, timeout=timeout)
        max_time = max(max_time, opt_result["elapsed"])

        if opt_result["timeout"]:
            timeouts += 1
            if timeouts <= 3:
                print(f"  TIMEOUT on test {i + 1} ({timeout}s limit)")
            continue

        if opt_result["returncode"] != 0:
            print(f"  CRASH on test {i + 1}: {opt_result['stderr'][:200]}")
            mismatches += 1
            continue

        expected = brute_result["output"].strip()
        actual = opt_result["output"].strip()
        
        if expected != actual:
            mismatches += 1
            if mismatches <= 5:
                print(f"\n  MISMATCH on test {i + 1}:")
                print(f"  Input: {test_input[:200]}{'...' if len(test_input) > 200 else ''}")
                print(f"  Expected: {expected[:100]}")
                print(f"  Got:      {actual[:100]}")

        if (i + 1) % 1000 == 0:
            print(f"  ...{i + 1}/{count} tests run ({mismatches} mismatches, {timeouts} timeouts)")

    print(f"\n{'=' * 60}")
    print(f"RESULTS: {count} tests")
    print(f"  Passed:     {count - mismatches - timeouts}")
    print(f"  Mismatches: {mismatches}")
    print(f"  Timeouts:   {timeouts}")
    print(f"  Max time:   {max_time:.3f}s")
    print(f"  Verdict:    {'PASS' if mismatches == 0 and timeouts == 0 else 'FAIL'}")
    
    return mismatches == 0 and timeouts == 0


def validate_output(output_text, spec):
    """Validate output format against specification."""
    errors = []
    
    if spec.get("trailing_newline") and not output_text.endswith("\n"):
        errors.append("Missing trailing newline")
    
    if spec.get("no_trailing_spaces"):
        for i, line in enumerate(output_text.split("\n")):
            if line != line.rstrip():
                errors.append(f"Trailing space on line {i + 1}")

    if "num_lines" in spec:
        actual = len(output_text.strip().split("\n"))
        if actual != spec["num_lines"]:
            errors.append(f"Expected {spec['num_lines']} lines, got {actual}")

    if "decimal_places" in spec:
        import re
        for i, line in enumerate(output_text.split("\n")):
            for num in re.findall(r'\d+\.\d+', line):
                places = len(num.split('.')[1])
                if places != spec["decimal_places"]:
                    errors.append(f"Line {i + 1}: '{num}' has {places} decimal places, expected {spec['decimal_places']}")

    if errors:
        print(f"FORMAT ERRORS ({len(errors)}):")
        for e in errors:
            print(f"  - {e}")
    else:
        print("Format: VALID")
    
    return len(errors) == 0


def benchmark(solution_cmd, generator_fn, sizes, timeout=10.0, runs_per_size=3):
    """Benchmark solution across different input sizes."""
    print(f"{'Size':<12} {'Min':>8} {'Avg':>8} {'Max':>8} {'Status':>10}")
    print("-" * 50)
    
    for size in sizes:
        times = []
        status = "PASS"
        
        for _ in range(runs_per_size):
            test_input = generator_fn(n_max=size)
            result = run_solution(solution_cmd, test_input, timeout=timeout)
            
            if result["timeout"]:
                status = "TIMEOUT"
                break
            if result["returncode"] != 0:
                status = "CRASH"
                break
            times.append(result["elapsed"])
        
        if times:
            print(f"{size:<12} {min(times):>7.3f}s {sum(times)/len(times):>7.3f}s {max(times):>7.3f}s {status:>10}")
        else:
            print(f"{size:<12} {'—':>8} {'—':>8} {'—':>8} {status:>10}")


def main():
    parser = argparse.ArgumentParser(description="Stress Test & Validation Engine")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("generate", help="Generate test cases")
    p.add_argument("--type", choices=["integers", "graph", "string", "matrix", "edges"], default="integers")
    p.add_argument("--n-max", type=int, default=1000)
    p.add_argument("--count", type=int, default=10)
    p.add_argument("--output-dir", default="tests/generated")

    p = sub.add_parser("stress", help="Stress test: compare solution vs brute force")
    p.add_argument("--solution", required=True, help="Optimized solution command")
    p.add_argument("--brute", required=True, help="Brute force solution command")
    p.add_argument("--count", type=int, default=10000)
    p.add_argument("--timeout", type=float, default=5.0)

    p = sub.add_parser("benchmark", help="Benchmark solution across input sizes")
    p.add_argument("--solution", required=True)
    p.add_argument("--timeout", type=float, default=10.0)
    p.add_argument("--sizes", nargs="+", type=int, default=[100, 1000, 10000, 100000])

    args = parser.parse_args()

    if args.command == "generate":
        generators = {
            "integers": lambda: generate_integer_array(args.n_max),
            "graph": lambda: generate_graph(args.n_max),
            "string": lambda: generate_string(args.n_max),
            "matrix": lambda: generate_matrix(min(args.n_max, 100)),
            "edges": lambda: "\n".join(edge_cases_integers(args.n_max)),
        }
        
        outdir = Path(args.output_dir)
        outdir.mkdir(parents=True, exist_ok=True)
        
        if args.type == "edges":
            cases = edge_cases_integers(args.n_max)
            for i, case in enumerate(cases):
                (outdir / f"edge_{i:03d}.txt").write_text(case)
            print(f"Generated {len(cases)} edge cases in {outdir}/")
        else:
            gen = generators[args.type]
            for i in range(args.count):
                (outdir / f"test_{i:04d}.txt").write_text(gen())
            print(f"Generated {args.count} {args.type} tests in {outdir}/")

    elif args.command == "stress":
        sol_cmd = [sys.executable, args.solution] if args.solution.endswith(".py") else args.solution.split()
        brute_cmd = [sys.executable, args.brute] if args.brute.endswith(".py") else args.brute.split()
        stress_test(sol_cmd, brute_cmd, generate_integer_array, args.count, args.timeout)

    elif args.command == "benchmark":
        sol_cmd = [sys.executable, args.solution] if args.solution.endswith(".py") else args.solution.split()
        benchmark(sol_cmd, lambda n_max=1000: generate_integer_array(n_max), args.sizes, args.timeout)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
