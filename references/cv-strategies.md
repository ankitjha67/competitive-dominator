# Cross-Validation Strategy Reference

Choosing the wrong CV strategy is the #2 cause of Kaggle failure (after format errors).
Wrong CV = your local score means nothing = shakeup disaster on private LB.

**The golden rule: Your CV must simulate the evaluation that the competition uses.**

---

## Decision Tree: Which CV Strategy?

```
Does the data have a time component?
├── YES → Is the test set in the future?
│   ├── YES → Time-Series Split (or Purged Group Time-Series)
│   └── NO  → Group K-Fold (group by time period)
└── NO  → Does the data have natural groups?
    ├── YES (e.g., patients, stores, users) → Group K-Fold
    └── NO  → Is it classification?
        ├── YES → Stratified K-Fold
        └── NO  → Standard K-Fold (or RepeatedKFold for small data)
```

---

## Strategy 1: Stratified K-Fold (Default for Classification)

**Use when:** Classification tasks without groups or time dependency.
**Why:** Maintains class distribution in each fold. Critical for imbalanced targets.

```python
from sklearn.model_selection import StratifiedKFold

skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
for fold, (train_idx, val_idx) in enumerate(skf.split(X, y)):
    X_train, X_val = X.iloc[train_idx], X.iloc[val_idx]
    y_train, y_val = y.iloc[train_idx], y.iloc[val_idx]
    # train model...
```

**Pitfall:** If your target has very rare classes (<1%), 5-fold may have folds with 0 instances
of the rare class. Use `n_splits=3` or `RepeatedStratifiedKFold`.

---

## Strategy 2: Group K-Fold (Grouped Data)

**Use when:** Data has natural groups that shouldn't leak between train/val.
- Patient records (same patient can't be in both train AND val)
- Store sales (same store ID)
- User behavior (same user ID)
- Image competition where multiple crops come from same source image

**Why:** Prevents data leakage. Without this, your CV will be wildly optimistic.

```python
from sklearn.model_selection import GroupKFold

groups = df['patient_id']  # or store_id, user_id, etc.
gkf = GroupKFold(n_splits=5)
for fold, (train_idx, val_idx) in enumerate(gkf.split(X, y, groups)):
    X_train, X_val = X.iloc[train_idx], X.iloc[val_idx]
    # Verify: no group overlap
    assert len(set(groups.iloc[train_idx]) & set(groups.iloc[val_idx])) == 0
```

**Pitfall:** GroupKFold doesn't stratify. For imbalanced + grouped data, use StratifiedGroupKFold (sklearn 1.0+).

```python
from sklearn.model_selection import StratifiedGroupKFold
sgkf = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=42)
for fold, (train_idx, val_idx) in enumerate(sgkf.split(X, y, groups)):
    # ...
```

---

## Strategy 3: Time-Series Split (Temporal Data)

**Use when:** Target depends on time. Future predictions. Stock prices. Sales forecasting.
**Why:** Random split creates look-ahead bias — your model "sees the future" during training.

```python
from sklearn.model_selection import TimeSeriesSplit

# Expanding window
tss = TimeSeriesSplit(n_splits=5)
for fold, (train_idx, val_idx) in enumerate(tss.split(X)):
    X_train, X_val = X.iloc[train_idx], X.iloc[val_idx]
    # train always comes BEFORE val in time
```

### Sliding Window (Fixed-Size Training)
```python
# Custom sliding window for large datasets
def sliding_window_cv(df, date_col, train_months=6, val_months=1, step_months=1):
    dates = df[date_col].sort_values().unique()
    folds = []
    for start in range(0, len(dates) - train_months - val_months, step_months):
        train_end = start + train_months
        val_end = train_end + val_months
        train_dates = dates[start:train_end]
        val_dates = dates[train_end:val_end]
        train_idx = df[df[date_col].isin(train_dates)].index
        val_idx = df[df[date_col].isin(val_dates)].index
        folds.append((train_idx, val_idx))
    return folds
```

**Pitfall:** Never use standard K-Fold for time series. Your CV will be 10-20% better than
real LB because of look-ahead bias. This is the most common shakeup cause.

---

## Strategy 4: Purged Group Time-Series Split

**Use when:** Financial data, or any time-series with potential information leakage at the
boundary between train and validation.

**Why:** Regular time-series split allows data points near the boundary to leak information.
A "purge gap" between train and val prevents this.

```python
def purged_time_series_cv(df, date_col, n_splits=5, purge_days=7):
    """Time-series CV with gap between train and val to prevent leakage."""
    from datetime import timedelta
    dates = sorted(df[date_col].unique())
    fold_size = len(dates) // (n_splits + 1)
    folds = []

    for i in range(1, n_splits + 1):
        train_end_idx = fold_size * i
        val_start_idx = train_end_idx  # Would normally start here

        # Apply purge: skip `purge_days` worth of data
        train_cutoff = dates[train_end_idx]
        purge_cutoff = train_cutoff + timedelta(days=purge_days)

        train_mask = df[date_col] <= train_cutoff
        val_mask = (df[date_col] > purge_cutoff) & (df[date_col] <= dates[min(train_end_idx + fold_size, len(dates)-1)])

        folds.append((df[train_mask].index, df[val_mask].index))
    return folds
```

**Common in:** Kaggle financial competitions, Jane Street, Two Sigma, etc.

---

## Strategy 5: Adversarial Validation

**Use when:** You suspect train and test distributions differ significantly.
**Purpose:** Not for model training — for CHECKING if your CV is trustworthy.

```python
import lightgbm as lgb
from sklearn.model_selection import cross_val_score
import numpy as np

# Create adversarial dataset
train_df['is_test'] = 0
test_df['is_test'] = 1
combined = pd.concat([train_df, test_df], ignore_index=True)

features = [c for c in combined.columns if c not in ['target', 'is_test', 'id']]
X_adv = combined[features]
y_adv = combined['is_test']

# If AUC >> 0.5, train and test are very different
model = lgb.LGBMClassifier(n_estimators=100, verbose=-1)
auc = cross_val_score(model, X_adv, y_adv, cv=5, scoring='roc_auc').mean()
print(f"Adversarial AUC: {auc:.4f}")

if auc > 0.7:
    print("⚠ SIGNIFICANT train/test distribution shift!")
    print("  → Your standard CV may NOT correlate with LB")
    print("  → Consider: time-based split, or weight samples by similarity to test")

    # Find most test-like training samples for validation
    model.fit(X_adv.iloc[:len(train_df)], y_adv.iloc[:len(train_df)])
    test_proba = model.predict_proba(train_df[features])[:, 1]

    # Use top 20% most test-like samples as validation
    threshold = np.percentile(test_proba, 80)
    val_idx = np.where(test_proba >= threshold)[0]
    train_idx = np.where(test_proba < threshold)[0]
```

**Key insight:** If adversarial AUC > 0.7, your standard CV is unreliable. Switch to
adversarial-weighted validation or time-based splits.

---

## Strategy 6: Repeated K-Fold (Small Datasets)

**Use when:** Dataset has fewer than 1,000 samples. Single K-Fold has high variance.

```python
from sklearn.model_selection import RepeatedStratifiedKFold

rskf = RepeatedStratifiedKFold(n_splits=5, n_repeats=3, random_state=42)
# Gives 15 total folds (5 folds × 3 repeats with different random splits)
# Average all 15 scores for more stable estimate
```

---

## CV / LB Correlation Monitoring

Track this after EVERY submission:

```
| Sub# | CV Score | Public LB | Δ (LB - CV) | Notes |
|------|----------|-----------|-------------|-------|
| 1    | 0.842    | 0.838     | -0.004      | Baseline, good correlation |
| 2    | 0.856    | 0.851     | -0.005      | Feature eng, still tracking |
| 3    | 0.871    | 0.855     | -0.016      | ⚠ Gap widening — overfitting? |
```

**Rules of thumb:**
- |Δ| < 0.01: Excellent CV setup. Trust your CV.
- |Δ| 0.01-0.03: Acceptable. Minor variance.
- |Δ| > 0.03: Your CV strategy may be wrong. Re-evaluate.
- Δ always positive (CV << LB): You might be underfitting or your CV is too pessimistic.
- Δ always negative (CV >> LB): Likely leakage or wrong CV strategy. STOP and fix CV first.

---

## Common CV Mistakes (Anti-Patterns)

1. **Preprocessing before split**: Fitting StandardScaler on ALL data, then splitting.
   Fix: Fit scaler on train fold only, transform val fold.

2. **Feature selection before split**: Using mutual info / correlation on ALL data.
   Fix: Feature selection inside the CV loop.

3. **Target encoding leakage**: Computing mean target per category on ALL data.
   Fix: Compute target encoding on train fold only. Use smoothing.

4. **Ignoring groups**: Same user/patient in both train and val.
   Fix: Use GroupKFold or StratifiedGroupKFold.

5. **Random split on time data**: Training on 2024 data, validating on 2023 data.
   Fix: TimeSeriesSplit. Train must always be BEFORE val.

6. **Too few folds on small data**: 5-fold with 200 samples = 40 per fold = high variance.
   Fix: RepeatedStratifiedKFold with 3+ repeats.

7. **Trusting CV on tiny improvements**: +0.0003 on CV is noise, not signal.
   Fix: Only trust improvements > 2× the CV standard deviation across folds.
