# Score Gap Playbook: Systematic Improvement Arsenal

## Purpose
When the Leaderboard Hacker identifies a gap, this playbook provides the exact
techniques to close it, ordered by expected impact per unit effort.

## ML/Data Science Score Improvement Matrix

### Phase A: Foundation (Score 0.50-0.70 → 0.70-0.80)
```
PROBLEM: Basic approach is wrong or missing fundamentals.

IMMEDIATE FIXES (try in this order):
1. Fix CV scheme: Does it match competition evaluation? (Expected: +0.02-0.10)
   - Stratified for classification, time-based for time series, grouped if groups exist
   - NEVER use random split for time-series data

2. Fix data leakage: Are you using future info? Test info? (Expected: +0.01-0.20)
   - Target encoding without CV = leakage
   - Features computed on full dataset before split = leakage
   - Check: Does the model perform too well? Suspicious.

3. Handle missing values properly: (Expected: +0.01-0.05)
   - Don't just fillna(0) — use median, mode, or -999 (makes a separate cluster)
   - Add binary "is_missing" indicator features
   - LightGBM handles NaN natively — don't fill, let it learn

4. Basic feature engineering: (Expected: +0.02-0.08)
   - Frequency encoding for categoricals
   - Log-transform skewed numericals
   - Date → day_of_week, month, quarter, is_weekend, day_of_year
```

### Phase B: Competitive (Score 0.70-0.80 → 0.80-0.87)
```
TECHNIQUES (ordered by typical impact):

1. Target Encoding with CV: +0.005-0.020
   Encode categoricals by their target mean, using out-of-fold to prevent leakage.

2. Feature Interactions: +0.005-0.020
   Top_feature × Top_feature, ratios, differences for correlated pairs.
   Use SHAP or permutation importance to identify top features first.

3. Aggregation Features: +0.005-0.025
   GroupBy(category).agg([mean, std, min, max, count]) of numerical features.
   Creates "category average" features that capture group-level patterns.

4. Hyperparameter Tuning (Optuna, 100+ trials): +0.005-0.015
   Don't manual-tune. Use Bayesian optimization with proper CV.
   Tune on SAME CV as final evaluation.

5. Multiple Model Families: +0.005-0.015
   LightGBM + XGBoost + CatBoost at minimum.
   Different algorithms see different patterns → better ensemble.

6. Simple Ensemble (average of above): +0.010-0.030
   Simple average of LGB + XGB + Cat often beats any single model.
```

### Phase C: Elite (Score 0.87-0.92 → 0.92-0.95)
```
TECHNIQUES:

1. Stacking (2-layer): +0.005-0.020
   OOF predictions from 5+ diverse base models → meta-learner (logistic/ridge).
   The meta-learner learns WHEN to trust each model.

2. External Data: +0.005-0.050
   Geographic: OSM, elevation, weather, demographics
   Temporal: Holidays, economic indicators, events
   Entity: Wikipedia features, knowledge graph embeddings

3. Neural Features: +0.005-0.025
   Train NN on same data → extract hidden layer as features → feed to GBM.
   The NN discovers non-linear combinations that GBM can then exploit.

4. Pseudo-Labeling: +0.003-0.015
   Predict test set → use high-confidence predictions as extra training data.
   Be conservative: only top/bottom 10% confidence.

5. Adversarial Validation: +0.005-0.020
   Detect train/test distribution shift → remove shifted features or reweight.
   If AUC(train vs test classifier) > 0.7, there's significant shift.

6. Post-Processing: +0.002-0.010
   Threshold optimization, rank averaging, temperature scaling, calibration.
   Often the cheapest +0.005 you'll ever get.

7. Custom Loss Function: +0.003-0.015
   Implement a differentiable approximation of the competition metric.
   Even imperfect, training closer to eval metric helps.
```

### Phase D: Dominance (Score 0.95+ → Top 1%)
```
TECHNIQUES (diminishing returns, high effort):

1. Domain-Specific Features from Literature: +0.005-0.030
   Read 3-5 papers on this specific problem type. Extract feature ideas.
   Domain experts often know predictive features that pure ML misses.

2. Multi-Stage Pipelines: +0.003-0.015
   Predict auxiliary target → use as feature for main target.
   Example: First predict "segment", then predict target per segment.

3. Advanced Augmentation: +0.002-0.010
   Mixup, noise injection, feature dropout during training.
   Regularizes and can improve generalization.

4. Automated Feature Selection: +0.002-0.008
   Null importance test, Boruta, recursive feature elimination.
   Removing noise features improves ensemble diversity.

5. Knowledge Distillation: +0.001-0.005
   Train large model → distill into smaller, potentially better-calibrated model.

6. Seed Averaging: +0.001-0.003
   Train same model with 5+ different random seeds → average predictions.
   Reduces variance for nearly free compute cost.
```

## Algorithmic Competition Score Improvement

```
WRONG ANSWER (WA):
1. Check all sample I/O — does it match exactly?
2. Check edge cases: N=0, N=1, max values, negative, overflow
3. Reduce to smallest failing case. Trace by hand.
4. Check off-by-one in loops and array indexing
5. Check state reset between test cases
6. Check modular arithmetic (negative mod in your language?)

TIME LIMIT EXCEEDED (TLE):
1. Check complexity matches constraints (see Architect agent)
2. Use fast I/O (sys.stdin, scanf, ios_base::sync_with_stdio)
3. Avoid unnecessary copies of large data
4. Replace maps with hash maps where order doesn't matter
5. Use arrays instead of linked structures (cache-friendly)
6. Try C++ if using Python (10-100x speedup)
7. Precompute: prefix sums, sparse tables, lookup tables

MEMORY LIMIT EXCEEDED (MLE):
1. Use rolling arrays for DP (only keep last row/column)
2. Use bitsets instead of bool arrays (8x compression)
3. Use shorts/ints instead of longs where values fit
4. Free/clear containers when no longer needed
5. Reduce state space: can you eliminate a DP dimension?

RUNTIME ERROR (RE):
1. Array out of bounds (most common)
2. Stack overflow from deep recursion (increase limit or use iterative)
3. Division by zero
4. Integer overflow (use long long)
5. Null pointer / uninitialized variable
```

## Hackathon Score Improvement

```
INNOVATION (30% typical):
  Low → Change the ANGLE, not the technology.
  Instead of "AI chatbot for X" → "First system that combines X with Y in way Z"
  Use a novel data source, unexpected combination, or creative framing.

TECHNICAL EXECUTION (30% typical):
  Low → Fix bugs, add error handling, improve architecture.
  Add tests. Add API documentation. Show system design thinking.
  Deploy it live — judges love clicking a URL.

IMPACT / FEASIBILITY (20% typical):
  Low → Show REAL numbers: market size, user research, cost analysis.
  Pre-load demo data from actual sources, not Lorem Ipsum.
  Show a path to revenue or adoption.

PRESENTATION (20% typical):
  Low → Better README, video demo, cleaner pitch.
  Practice the 3-minute pitch until it's effortless.
  Show the problem (painful) → your solution (elegant) → the impact (measurable).
```
