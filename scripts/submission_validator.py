#!/usr/bin/env python3
"""
Submission Format Validator — Catches the #1 cause of zero scores.

Validates your submission file against a sample submission before you
waste a precious submission slot.

Usage:
    python submission_validator.py check submission.csv sample_submission.csv
    python submission_validator.py check output.txt expected_output.txt --exact
    python submission_validator.py diff submission_v1.csv submission_v2.csv
"""

import argparse
import csv
import os
import sys
from pathlib import Path


def validate_csv(submission_path, sample_path, tolerance=1e-6):
    """Validate CSV submission against sample submission."""
    errors = []
    warnings = []

    if not os.path.exists(submission_path):
        return [f"FATAL: Submission file not found: {submission_path}"], []
    if not os.path.exists(sample_path):
        return [f"FATAL: Sample file not found: {sample_path}"], []

    # Read files
    with open(submission_path, 'r', newline='', encoding='utf-8-sig') as f:
        sub_reader = list(csv.reader(f))
    with open(sample_path, 'r', newline='', encoding='utf-8-sig') as f:
        sample_reader = list(csv.reader(f))

    if not sub_reader:
        return ["FATAL: Submission file is empty"], []
    if not sample_reader:
        return ["FATAL: Sample file is empty"], []

    sub_header = sub_reader[0]
    sample_header = sample_reader[0]
    sub_rows = sub_reader[1:]
    sample_rows = sample_reader[1:]

    # 1. Header check
    if sub_header != sample_header:
        errors.append(f"HEADER MISMATCH:")
        errors.append(f"  Expected: {sample_header}")
        errors.append(f"  Got:      {sub_header}")
        if len(sub_header) != len(sample_header):
            errors.append(f"  Column count: expected {len(sample_header)}, got {len(sub_header)}")
        else:
            for i, (e, g) in enumerate(zip(sample_header, sub_header)):
                if e != g:
                    errors.append(f"  Column {i}: expected '{e}', got '{g}'")

    # 2. Row count check
    if len(sub_rows) != len(sample_rows):
        errors.append(f"ROW COUNT: expected {len(sample_rows)}, got {len(sub_rows)}")

    # 3. Column count per row
    expected_cols = len(sample_header)
    for i, row in enumerate(sub_rows[:10]):
        if len(row) != expected_cols:
            errors.append(f"Row {i+2}: expected {expected_cols} columns, got {len(row)}")

    # 4. ID column check (first column)
    if len(sub_rows) == len(sample_rows):
        id_mismatches = 0
        for i, (sub_row, sample_row) in enumerate(zip(sub_rows, sample_rows)):
            if sub_row and sample_row and sub_row[0] != sample_row[0]:
                id_mismatches += 1
                if id_mismatches <= 3:
                    errors.append(f"ID MISMATCH row {i+2}: expected '{sample_row[0]}', got '{sub_row[0]}'")
        if id_mismatches > 3:
            errors.append(f"  ... and {id_mismatches - 3} more ID mismatches")

    # 5. Value checks (prediction columns)
    nan_count = 0
    inf_count = 0
    out_of_range = 0
    empty_count = 0

    for i, row in enumerate(sub_rows):
        for j in range(1, min(len(row), expected_cols)):
            val = row[j].strip()
            if val == '' or val.lower() == 'nan' or val.lower() == 'null':
                nan_count += 1
                if nan_count <= 3:
                    errors.append(f"NaN/EMPTY at row {i+2}, col {j} ('{sub_header[j] if j < len(sub_header) else f'col_{j}'}')")
            elif val.lower() in ('inf', '-inf', 'infinity', '-infinity'):
                inf_count += 1
                if inf_count <= 3:
                    errors.append(f"INF at row {i+2}, col {j}")
            else:
                try:
                    fval = float(val)
                    # Check if probabilities are in [0, 1]
                    if expected_cols == 2:  # likely binary prediction
                        sample_val = sample_rows[i][j].strip() if i < len(sample_rows) else '0.5'
                        try:
                            sample_fval = float(sample_val)
                            if 0 <= sample_fval <= 1 and (fval < -0.01 or fval > 1.01):
                                out_of_range += 1
                                if out_of_range <= 3:
                                    warnings.append(f"Value {fval} outside [0,1] at row {i+2} — are these probabilities?")
                        except ValueError:
                            pass
                except ValueError:
                    pass  # Non-numeric predictions (class labels) are OK

    if nan_count > 3:
        errors.append(f"  ... {nan_count} total NaN/empty values")
    if inf_count > 3:
        errors.append(f"  ... {inf_count} total Inf values")
    if out_of_range > 3:
        warnings.append(f"  ... {out_of_range} total values outside [0,1]")

    # 6. File encoding check
    with open(submission_path, 'rb') as f:
        first_bytes = f.read(3)
        if first_bytes == b'\xef\xbb\xbf':
            warnings.append("BOM detected (UTF-8 BOM) — some platforms reject this")

    # 7. Line ending check
    with open(submission_path, 'rb') as f:
        content = f.read()
        if b'\r\n' in content:
            warnings.append("Windows line endings (\\r\\n) detected — some platforms want Unix (\\n)")

    # 8. Trailing newline
    with open(submission_path, 'r') as f:
        content = f.read()
        if content and not content.endswith('\n'):
            warnings.append("No trailing newline at end of file")
        if content.endswith('\n\n'):
            warnings.append("Extra blank line at end of file")

    return errors, warnings


def validate_exact(submission_path, expected_path):
    """Character-by-character comparison for algorithmic competitions."""
    errors = []

    with open(submission_path, 'r') as f:
        sub_lines = f.readlines()
    with open(expected_path, 'r') as f:
        exp_lines = f.readlines()

    if len(sub_lines) != len(exp_lines):
        errors.append(f"LINE COUNT: expected {len(exp_lines)}, got {len(sub_lines)}")

    for i, (sub_line, exp_line) in enumerate(zip(sub_lines, exp_lines)):
        sub_stripped = sub_line.rstrip('\n\r')
        exp_stripped = exp_line.rstrip('\n\r')

        if sub_stripped != exp_stripped:
            errors.append(f"Line {i+1} DIFFERS:")
            errors.append(f"  Expected: '{exp_stripped}'")
            errors.append(f"  Got:      '{sub_stripped}'")
            if len(sub_stripped) != len(exp_stripped):
                errors.append(f"  Length: expected {len(exp_stripped)}, got {len(sub_stripped)}")
            # Show first difference position
            for j, (a, b) in enumerate(zip(sub_stripped, exp_stripped)):
                if a != b:
                    errors.append(f"  First diff at position {j}: expected '{b}' (ord {ord(b)}), got '{a}' (ord {ord(a)})")
                    break

            if len(errors) > 20:
                errors.append(f"  ... stopping after 20 differences")
                break

    return errors


def diff_submissions(path_a, path_b):
    """Compare two submission files to see what changed."""
    with open(path_a, 'r') as f:
        a_reader = list(csv.reader(f))
    with open(path_b, 'r') as f:
        b_reader = list(csv.reader(f))

    if not a_reader or not b_reader:
        print("One or both files are empty.")
        return

    print(f"File A: {path_a} ({len(a_reader)-1} rows)")
    print(f"File B: {path_b} ({len(b_reader)-1} rows)")

    if a_reader[0] != b_reader[0]:
        print(f"HEADER DIFFERS: A={a_reader[0]}, B={b_reader[0]}")

    min_rows = min(len(a_reader), len(b_reader))
    diffs = 0
    total_delta = 0.0
    max_delta = 0.0

    for i in range(1, min_rows):
        row_a, row_b = a_reader[i], b_reader[i]
        for j in range(1, min(len(row_a), len(row_b))):
            try:
                va, vb = float(row_a[j]), float(row_b[j])
                delta = abs(va - vb)
                if delta > 1e-8:
                    diffs += 1
                    total_delta += delta
                    max_delta = max(max_delta, delta)
            except ValueError:
                if row_a[j] != row_b[j]:
                    diffs += 1

    total_preds = (min_rows - 1) * max(len(a_reader[0]) - 1, 1)
    print(f"\nDifferences: {diffs}/{total_preds} predictions ({diffs/max(total_preds,1)*100:.1f}%)")
    if diffs > 0 and total_delta > 0:
        print(f"Mean delta: {total_delta/diffs:.6f}")
        print(f"Max delta:  {max_delta:.6f}")


def main():
    parser = argparse.ArgumentParser(description="Submission Format Validator")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("check", help="Validate submission against sample")
    p.add_argument("submission", help="Your submission file")
    p.add_argument("sample", help="Sample submission file")
    p.add_argument("--exact", action="store_true", help="Exact character match (for algo competitions)")

    p = sub.add_parser("diff", help="Compare two submissions")
    p.add_argument("file_a", help="First submission")
    p.add_argument("file_b", help="Second submission")

    args = parser.parse_args()

    if args.command == "check":
        if args.exact:
            errors = validate_exact(args.submission, args.sample)
            warnings = []
        else:
            errors, warnings = validate_csv(args.submission, args.sample)

        print(f"\n{'='*60}")
        print(f"SUBMISSION VALIDATION: {args.submission}")
        print(f"{'='*60}")

        if errors:
            print(f"\n❌ ERRORS ({len(errors)}) — FIX BEFORE SUBMITTING:")
            for e in errors:
                print(f"  {e}")
        else:
            print(f"\n✅ No errors found")

        if warnings:
            print(f"\n⚠ WARNINGS ({len(warnings)}):")
            for w in warnings:
                print(f"  {w}")

        if not errors:
            print(f"\n✅ READY TO SUBMIT")
        else:
            print(f"\n❌ DO NOT SUBMIT — fix errors first")

        return 0 if not errors else 1

    elif args.command == "diff":
        diff_submissions(args.file_a, args.file_b)
        return 0

    else:
        parser.print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())
