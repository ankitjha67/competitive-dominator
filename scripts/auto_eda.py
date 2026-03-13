#!/usr/bin/env python3
"""
Automated EDA — Run this in the FIRST 5 minutes of any data competition.
Produces a structured analysis report with zero configuration.

Usage:
    python auto_eda.py train.csv                           # Quick EDA
    python auto_eda.py train.csv --test test.csv           # Compare train/test
    python auto_eda.py train.csv --target price            # Target-aware analysis
    python auto_eda.py train.csv --test test.csv --target survived --output report.md
"""

import argparse
import csv
import json
import math
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path


def safe_float(val):
    try:
        v = float(val)
        return v if math.isfinite(v) else None
    except (ValueError, TypeError):
        return None


def load_csv(path, max_rows=None):
    """Load CSV into list of dicts with type inference."""
    rows = []
    with open(path, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        for i, row in enumerate(reader):
            if max_rows and i >= max_rows:
                break
            rows.append(row)
    return headers, rows


def infer_types(headers, rows, sample_size=1000):
    """Infer column types: numeric, categorical, text, datetime, id."""
    types = {}
    sample = rows[:sample_size]

    for col in headers:
        values = [r[col] for r in sample if r[col] and r[col].strip()]
        if not values:
            types[col] = 'empty'
            continue

        # Try numeric
        numeric_count = sum(1 for v in values if safe_float(v) is not None)
        numeric_ratio = numeric_count / len(values) if values else 0

        unique_count = len(set(values))
        unique_ratio = unique_count / len(values) if values else 0

        if numeric_ratio > 0.9:
            types[col] = 'numeric'
        elif unique_ratio > 0.9 and len(values) > 20:
            # High cardinality text or ID
            avg_len = sum(len(v) for v in values) / len(values)
            if avg_len > 50:
                types[col] = 'text'
            else:
                types[col] = 'id'
        elif unique_count <= 50:
            types[col] = 'categorical'
        else:
            types[col] = 'categorical_high'

    return types


def numeric_stats(values):
    """Compute statistics for numeric column."""
    nums = sorted([v for v in (safe_float(x) for x in values) if v is not None])
    if not nums:
        return {}

    n = len(nums)
    mean = sum(nums) / n
    variance = sum((x - mean) ** 2 for x in nums) / max(n - 1, 1)
    std = math.sqrt(variance)

    # Percentiles
    def percentile(data, p):
        k = (len(data) - 1) * p / 100
        f = math.floor(k)
        c = math.ceil(k)
        if f == c:
            return data[int(k)]
        return data[f] * (c - k) + data[c] * (k - f)

    # Skewness
    skew = 0
    if std > 0 and n > 2:
        skew = sum(((x - mean) / std) ** 3 for x in nums) * n / ((n - 1) * (n - 2))

    return {
        'count': n,
        'missing': len(values) - n,
        'missing_pct': f"{(len(values) - n) / len(values) * 100:.1f}%",
        'mean': round(mean, 4),
        'std': round(std, 4),
        'min': nums[0],
        'p25': round(percentile(nums, 25), 4),
        'p50': round(percentile(nums, 50), 4),
        'p75': round(percentile(nums, 75), 4),
        'max': nums[-1],
        'skew': round(skew, 4),
        'zeros_pct': f"{sum(1 for x in nums if x == 0) / n * 100:.1f}%",
        'negative_pct': f"{sum(1 for x in nums if x < 0) / n * 100:.1f}%",
    }


def categorical_stats(values):
    """Compute statistics for categorical column."""
    counter = Counter(v for v in values if v and v.strip())
    total = len(values)
    non_missing = sum(counter.values())
    top_5 = counter.most_common(5)

    return {
        'count': non_missing,
        'missing': total - non_missing,
        'missing_pct': f"{(total - non_missing) / total * 100:.1f}%",
        'unique': len(counter),
        'top_values': [(val, cnt, f"{cnt/non_missing*100:.1f}%") for val, cnt in top_5],
    }


def correlation_with_target(rows, feature_col, target_col, col_type):
    """Simple correlation between feature and target."""
    if col_type == 'numeric':
        pairs = []
        for r in rows:
            fv = safe_float(r[feature_col])
            tv = safe_float(r[target_col])
            if fv is not None and tv is not None:
                pairs.append((fv, tv))
        if len(pairs) < 10:
            return None

        # Spearman rank correlation
        n = len(pairs)
        rank_x = {v: i for i, v in enumerate(sorted(range(n), key=lambda i: pairs[i][0]))}
        rank_y = {v: i for i, v in enumerate(sorted(range(n), key=lambda i: pairs[i][1]))}
        d_sq_sum = sum((rank_x[i] - rank_y[i]) ** 2 for i in range(n))
        rho = 1 - (6 * d_sq_sum) / (n * (n**2 - 1))
        return round(rho, 4)
    return None


def train_test_comparison(train_rows, test_rows, col, col_type):
    """Compare distribution of a column between train and test."""
    train_vals = [r[col] for r in train_rows if r.get(col)]
    test_vals = [r[col] for r in test_rows if r.get(col)]

    issues = []

    if col_type == 'numeric':
        train_nums = [v for v in (safe_float(x) for x in train_vals) if v is not None]
        test_nums = [v for v in (safe_float(x) for x in test_vals) if v is not None]
        if train_nums and test_nums:
            train_mean = sum(train_nums) / len(train_nums)
            test_mean = sum(test_nums) / len(test_nums)
            train_std = math.sqrt(sum((x - train_mean)**2 for x in train_nums) / max(len(train_nums)-1, 1))
            if train_std > 0:
                shift = abs(train_mean - test_mean) / train_std
                if shift > 0.5:
                    issues.append(f"Mean shift: train={train_mean:.3f}, test={test_mean:.3f} (Δ={shift:.2f}σ)")
            if min(test_nums) < min(train_nums) * 0.9:
                issues.append(f"Test min ({min(test_nums):.3f}) below train min ({min(train_nums):.3f})")
            if max(test_nums) > max(train_nums) * 1.1:
                issues.append(f"Test max ({max(test_nums):.3f}) above train max ({max(train_nums):.3f})")

    elif col_type in ('categorical', 'categorical_high'):
        train_cats = set(train_vals)
        test_cats = set(test_vals)
        new_in_test = test_cats - train_cats
        if new_in_test:
            issues.append(f"{len(new_in_test)} new categories in test: {list(new_in_test)[:5]}")

    return issues


def run_eda(train_path, test_path=None, target_col=None, output_path=None):
    """Run complete EDA and produce report."""
    print(f"Loading {train_path}...")
    headers, train_rows = load_csv(train_path)
    test_headers, test_rows = None, None
    if test_path:
        print(f"Loading {test_path}...")
        test_headers, test_rows = load_csv(test_path)

    types = infer_types(headers, train_rows)

    report = []
    report.append("# AUTOMATED EDA REPORT")
    report.append(f"\n## Dataset: {train_path}")
    report.append(f"- Rows: {len(train_rows):,}")
    report.append(f"- Columns: {len(headers)}")
    if test_rows:
        report.append(f"- Test rows: {len(test_rows):,}")

    # Column type summary
    type_counts = Counter(types.values())
    report.append(f"\n### Column Types")
    for t, c in type_counts.most_common():
        report.append(f"- {t}: {c}")

    # Auto-detect target
    if not target_col:
        train_only = set(headers) - set(test_headers) if test_headers else set()
        candidates = [c for c in train_only if c.lower() not in ('id', 'index')]
        if len(candidates) == 1:
            target_col = candidates[0]
            report.append(f"\n### Auto-detected target: `{target_col}`")

    # Target analysis
    if target_col and target_col in headers:
        report.append(f"\n## Target: `{target_col}`")
        target_vals = [r[target_col] for r in train_rows]

        if types.get(target_col) == 'numeric':
            stats = numeric_stats(target_vals)
            unique_count = len(set(v for v in target_vals if v))
            if unique_count <= 20:
                report.append(f"- Type: CLASSIFICATION ({unique_count} classes)")
                cat_stats = categorical_stats(target_vals)
                for val, cnt, pct in cat_stats['top_values']:
                    report.append(f"  - `{val}`: {cnt:,} ({pct})")
                if cat_stats['unique'] == 2:
                    report.append(f"- Balance: {'⚠ IMBALANCED' if float(cat_stats['top_values'][0][2].rstrip('%')) > 80 else '✓ Balanced'}")
            else:
                report.append(f"- Type: REGRESSION")
                for k, v in stats.items():
                    report.append(f"  - {k}: {v}")
                if abs(stats.get('skew', 0)) > 1:
                    report.append(f"  - ⚠ SKEWED (skew={stats['skew']}) — consider log transform")
        else:
            report.append(f"- Type: CATEGORICAL")
            cat_stats = categorical_stats(target_vals)
            for val, cnt, pct in cat_stats['top_values']:
                report.append(f"  - `{val}`: {cnt:,} ({pct})")

    # Feature analysis
    report.append(f"\n## Feature Analysis")

    # Numeric features
    numeric_cols = [c for c, t in types.items() if t == 'numeric' and c != target_col]
    if numeric_cols:
        report.append(f"\n### Numeric Features ({len(numeric_cols)})")
        report.append(f"| Feature | Missing | Mean | Std | Min | Max | Skew |")
        report.append(f"|---------|---------|------|-----|-----|-----|------|")
        for col in numeric_cols[:30]:
            vals = [r[col] for r in train_rows]
            stats = numeric_stats(vals)
            if stats:
                report.append(f"| {col} | {stats['missing_pct']} | {stats['mean']} | {stats['std']} | {stats['min']} | {stats['max']} | {stats['skew']} |")

    # Categorical features
    cat_cols = [c for c, t in types.items() if t in ('categorical', 'categorical_high') and c != target_col]
    if cat_cols:
        report.append(f"\n### Categorical Features ({len(cat_cols)})")
        for col in cat_cols[:20]:
            vals = [r[col] for r in train_rows]
            stats = categorical_stats(vals)
            top_str = ", ".join(f"`{v}`({p})" for v, _, p in stats['top_values'][:3])
            report.append(f"- **{col}**: {stats['unique']} unique, missing {stats['missing_pct']}, top: {top_str}")

    # Missing values summary
    missing_cols = [(c, types[c]) for c in headers if any(not r.get(c, '').strip() for r in train_rows[:1000])]
    if missing_cols:
        report.append(f"\n## Missing Values")
        for col, ctype in missing_cols:
            vals = [r[col] for r in train_rows]
            miss_pct = sum(1 for v in vals if not v or not v.strip()) / len(vals) * 100
            if miss_pct > 0:
                report.append(f"- `{col}` ({ctype}): {miss_pct:.1f}% missing")

    # Correlations with target
    if target_col and types.get(target_col) == 'numeric':
        report.append(f"\n## Correlations with Target")
        correlations = []
        for col in numeric_cols:
            corr = correlation_with_target(train_rows, col, target_col, 'numeric')
            if corr is not None:
                correlations.append((col, corr))
        correlations.sort(key=lambda x: abs(x[1]), reverse=True)
        report.append(f"| Feature | Spearman ρ |")
        report.append(f"|---------|-----------|")
        for col, corr in correlations[:20]:
            bar = "█" * int(abs(corr) * 20)
            report.append(f"| {col} | {corr:+.4f} {bar} |")

    # Train/test comparison
    if test_rows:
        report.append(f"\n## Train/Test Distribution Comparison")
        all_issues = []
        shared_cols = set(headers) & set(test_headers) if test_headers else set()
        for col in shared_cols:
            issues = train_test_comparison(train_rows, test_rows, col, types.get(col, 'unknown'))
            if issues:
                all_issues.append((col, issues))
        if all_issues:
            report.append(f"⚠ {len(all_issues)} columns with distribution shift:")
            for col, issues in all_issues:
                for iss in issues:
                    report.append(f"- `{col}`: {iss}")
        else:
            report.append("✓ No significant distribution shifts detected")

    # Recommendations
    report.append(f"\n## Recommendations")
    if any(abs(numeric_stats([r[c] for r in train_rows]).get('skew', 0)) > 2 for c in numeric_cols[:10] if numeric_stats([r[c] for r in train_rows])):
        report.append("- Consider log/sqrt transform for heavily skewed features")
    if any(categorical_stats([r[c] for r in train_rows])['unique'] > 100 for c in cat_cols[:10]):
        report.append("- High-cardinality categoricals detected — use target encoding or frequency encoding")
    if missing_cols:
        report.append("- Missing values present — decide: impute (median/mode), flag, or drop")
    report.append("- Run adversarial validation to check for train/test shift")
    report.append("- Start with LightGBM baseline before complex models")

    full_report = "\n".join(report)

    # Output
    print(full_report)
    if output_path:
        Path(output_path).write_text(full_report)
        print(f"\nReport saved to: {output_path}")

    return full_report


def main():
    parser = argparse.ArgumentParser(description="Automated EDA for Competitions")
    parser.add_argument("train", help="Training data CSV path")
    parser.add_argument("--test", help="Test data CSV path")
    parser.add_argument("--target", help="Target column name (auto-detected if not specified)")
    parser.add_argument("--output", help="Save report to file")

    args = parser.parse_args()
    run_eda(args.train, args.test, args.target, args.output)


if __name__ == "__main__":
    main()
