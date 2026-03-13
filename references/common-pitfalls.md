# Common Pitfalls & Debug Patterns

Each pitfall here has cost someone a top placement. Each one wastes 30-60 minutes
of debugging if you don't recognize it immediately. Know them before you start.

---

## Competitive Programming Pitfalls

### 1. Integer Overflow
**Symptom:** Wrong answer on large inputs, correct on small ones.
**Languages:** C++ (int is 32-bit), Java (int is 32-bit).
**Python:** Immune — integers auto-expand.

```cpp
// WRONG: int * int overflows at ~2.1 billion
int a = 100000, b = 100000;
int result = a * b;  // OVERFLOW! Wraps to garbage

// FIX: Use long long
long long a = 100000, b = 100000;
long long result = a * b;  // 10,000,000,000 — OK

// DANGER ZONES:
// - N² where N > 46,340 (√2^31)
// - Sum of N elements where each ≤ 10^9 and N ≤ 10^9
// - Intermediate computations in modular arithmetic
// - Factorial, combinations, permutations

// SAFE PRACTICE: Always use long long unless memory is critical
#define ll long long
```

### 2. Off-By-One Errors
**Symptom:** Wrong answer, often fails on edge cases (N=1, boundaries).

```python
# WRONG: Binary search
while lo < hi:       # Should it be <= ?
    mid = (lo + hi) // 2
    if check(mid):
        hi = mid      # Should it be mid - 1?
    else:
        lo = mid + 1  # Should it be mid?

# SAFE PATTERNS:
# Find first True:  lo < hi, hi = mid, lo = mid + 1 → returns lo
# Find last True:   lo < hi, lo = mid + 1, hi = mid → returns lo - 1
# ALWAYS test with N=1, N=2, boundary values
```

```python
# WRONG: Array indexing
for i in range(n):
    arr[i+1]  # IndexError when i = n-1

# WRONG: Substring
s[0:n-1]  # Misses last character; should be s[0:n]

# ALWAYS: Test with N=0, N=1, N=2
```

### 3. Floating Point Precision
**Symptom:** WA or TLE from infinite loops in float comparisons.

```python
# WRONG: Direct equality comparison
if x == 0.3:  # 0.1 + 0.2 == 0.30000000000000004, not 0.3!

# FIX: Epsilon comparison
EPS = 1e-9
if abs(x - 0.3) < EPS:

# WRONG: Accumulating float errors
total = 0.0
for i in range(1000000):
    total += 0.1  # Error accumulates!

# FIX: Use integers when possible
total = 0
for i in range(1000000):
    total += 1
result = total / 10  # Divide once at the end

# WRONG: Binary search on floats
while lo != hi:  # INFINITE LOOP — floats never exactly equal

# FIX: Fixed iterations
for _ in range(100):  # 100 iterations = 10^-30 precision
    mid = (lo + hi) / 2
    if check(mid): hi = mid
    else: lo = mid
```

### 4. Modular Arithmetic Mistakes
**Symptom:** Negative numbers, wrong remainders.

```python
# WRONG: Python handles negative mod correctly, but C++ doesn't!
# In C++: -7 % 3 == -1 (not 2)
# In Python: -7 % 3 == 2

# C++ FIX:
# ((a % MOD) + MOD) % MOD  — always non-negative

# WRONG: Dividing under modular arithmetic
# (a / b) % MOD ≠ (a % MOD) / (b % MOD)

# FIX: Use modular inverse
# (a / b) % MOD == (a * mod_inverse(b, MOD)) % MOD
# mod_inverse(b, MOD) = pow(b, MOD - 2, MOD)  (when MOD is prime)

# WRONG: Overflow in intermediate products (C++)
# (a * b) % MOD can overflow if a,b are near 10^9
# FIX: Use (long long)a * b % MOD
```

### 5. Recursion Stack Overflow
**Symptom:** Runtime Error (RE) or Segfault on deep graphs/trees.

```python
# WRONG: Default Python recursion limit is 1000
def dfs(node):
    for child in adj[node]:
        dfs(child)  # Crashes on N > 1000

# FIX: Increase limit
import sys
sys.setrecursionlimit(300000)  # Set to 3x expected depth

# BETTER FIX: Use iterative DFS (see algorithm-templates.md)
```

```cpp
// C++ FIX: Increase stack size
// g++ -O2 -Wl,--stack,268435456 solution.cpp  (256MB stack)
// Or use iterative approach
```

### 6. Slow I/O
**Symptom:** TLE despite correct algorithm complexity.

```python
# WRONG: input() is slow for large input
n = int(input())
for _ in range(n):
    x = int(input())  # 10^5 calls = TLE

# FIX: Use sys.stdin
import sys
input = sys.stdin.readline
# Or read all at once:
data = sys.stdin.read().split()
```

```cpp
// WRONG: cin/cout with sync enabled
cin >> n;  // Slow!

// FIX: Disable sync
ios_base::sync_with_stdio(false);
cin.tie(nullptr);
// NEVER mix cin/cout with scanf/printf after this
```

### 7. Wrong Data Structure Choice
**Symptom:** TLE from O(N) operations that should be O(log N) or O(1).

```python
# WRONG: Searching in a list
if x in my_list:  # O(N) per query!

# FIX: Use a set
my_set = set(my_list)
if x in my_set:   # O(1) per query

# WRONG: Sorting repeatedly
for _ in range(q):
    arr.sort()  # O(N log N) per query = O(QN log N) total!

# FIX: Use a heap or sorted container
import heapq
heapq.heapify(arr)  # O(N) once
heapq.heappush(arr, x)  # O(log N) per insert

# WRONG: Removing from front of list
arr.pop(0)  # O(N)!

# FIX: Use deque
from collections import deque
d = deque(arr)
d.popleft()  # O(1)
```

---

## Data Science / ML Pitfalls

### 8. Data Leakage (The Silent Killer)
**Symptom:** Amazing CV score (0.99+), terrible LB score.

```python
# WRONG: Target encoding on entire dataset
df['city_mean_target'] = df.groupby('city')['target'].transform('mean')
# This leaks target information into the feature!

# FIX: Target encode within CV loop only on train fold
from sklearn.model_selection import KFold

kf = KFold(n_splits=5)
for train_idx, val_idx in kf.split(df):
    train = df.iloc[train_idx]
    val = df.iloc[val_idx]
    means = train.groupby('city')['target'].mean()
    val['city_mean_target'] = val['city'].map(means)
    # Fill missing with global mean
    global_mean = train['target'].mean()
    val['city_mean_target'].fillna(global_mean, inplace=True)
```

```python
# WRONG: Scaling before split
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)  # Fits on ALL data including validation!
# Now val fold has seen train fold's distribution

# FIX: Fit on train only
scaler.fit(X_train)
X_train_scaled = scaler.transform(X_train)
X_val_scaled = scaler.transform(X_val)
```

### 9. Time Leakage
**Symptom:** CV much better than LB for time-dependent data.

```python
# WRONG: Random shuffle on time-series data
X_train, X_test = train_test_split(df, test_size=0.2, shuffle=True)
# Model trains on December data, validates on January data = sees the future!

# FIX: Time-based split
train = df[df['date'] < '2023-06-01']
val = df[df['date'] >= '2023-06-01']

# WRONG: Using future-derived features
df['next_day_price'] = df['price'].shift(-1)  # This IS the target!

# Also watch for: rolling averages that include current row
# WRONG: df['rolling_mean'] = df['price'].rolling(7).mean()  # includes today!
# FIX: df['rolling_mean'] = df['price'].shift(1).rolling(7).mean()  # yesterday back
```

### 10. Training on Test IDs / Duplicate Rows
**Symptom:** Suspiciously high score, drops on private LB.

```python
# CHECK: Are there duplicates between train and test?
common_ids = set(train['id']) & set(test['id'])
if common_ids:
    print(f"⚠ {len(common_ids)} IDs appear in BOTH train and test!")

# CHECK: Are there exact duplicate rows in train?
duplicates = train.duplicated(subset=features)
if duplicates.sum() > 0:
    print(f"⚠ {duplicates.sum()} duplicate rows in train")
    # Consider: do they have different targets? (noisy labels)
```

### 11. Wrong Metric Optimization
**Symptom:** CV improves but LB doesn't move or gets worse.

```python
# WRONG: Optimizing log-loss when competition scores on F1
# The default LightGBM objective is log-loss (binary_crossentropy)
# If the competition metric is F1, you need to:
# 1. Optimize with custom objective, OR
# 2. Tune the prediction threshold

# Threshold tuning for F1:
from sklearn.metrics import f1_score
import numpy as np

best_threshold = 0.5
best_f1 = 0
for threshold in np.arange(0.1, 0.9, 0.01):
    preds = (oof_proba > threshold).astype(int)
    f1 = f1_score(y_true, preds)
    if f1 > best_f1:
        best_f1 = f1
        best_threshold = threshold

# COMMON TRAPS:
# - RMSE competition → use 'regression' objective, NOT 'mae'
# - AUC competition → use 'binary' (log-loss proxy works fine for AUC)
# - RMSLE competition → log-transform target, optimize RMSE, exponentiate predictions
# - Macro F1 → per-class threshold tuning
# - QWK (quadratic weighted kappa) → use OptimizedRounder
```

### 12. Ignoring Class Imbalance
**Symptom:** Model predicts only the majority class.

```python
# CHECK: Target distribution
print(y.value_counts(normalize=True))
# If majority class > 90%, you have imbalance

# FIXES (ranked by effectiveness):
# 1. Adjust class weights
model = lgb.LGBMClassifier(is_unbalance=True)  # LightGBM
model = lgb.LGBMClassifier(scale_pos_weight=neg_count/pos_count)

# 2. Stratified sampling
# Already using StratifiedKFold? Good.

# 3. Threshold tuning (see #11 above)

# 4. SMOTE (last resort — often hurts more than helps)
# Try it, measure, revert if CV drops.
```

---

## General Competition Pitfalls

### 13. Not Reading the Rules Carefully
**Lost competitions because of:**
- Missed constraint (memory limit, time limit, external data policy)
- Wrong output format (classification labels vs probabilities)
- Wrong evaluation metric (optimized MAE when scored on RMSE)
- Submission limit misunderstanding (per day vs total)
- Team size limit exceeded

**Fix:** Read the rules 3 times. Fill out the Competition PRD (assets/competition-prd-template.md).

### 14. Submitting Without Validation
**Fix:** Always run `python scripts/submission_validator.py check` before submitting.

### 15. Premature Optimization
**Symptom:** Spending 5 hours on ensembles when your single model is still bad.

**Rule:** Don't ensemble until your best single model is in top 20%.
Don't hyperparameter tune until your features are strong.
Don't post-process until your model architecture is solid.

**Order of impact:**
1. Understanding the problem correctly (50% of the win)
2. Feature engineering (30%)
3. Model architecture (10%)
4. Ensemble / hyperparameter tuning (8%)
5. Post-processing (2%)

### 16. Not Saving Experiment History
**Symptom:** "What parameters did I use for that 0.87 run?"

**Fix:** Use `python scripts/experiment_tracker.py log` after EVERY experiment.
Every run must have: name, CV score, LB score (if submitted), what changed.

---

## Quick Debug Protocol (When Something Goes Wrong)

```
1. READ THE ERROR MESSAGE. Actually read it.
2. Test with the SIMPLEST possible input (N=1, empty, single element).
3. Test with the SAMPLE inputs from the problem statement.
4. Print intermediate values at each step.
5. Compare with a brute-force solution on random small inputs.
   → python scripts/stress_test.py stress --solution sol.py --brute brute.py
6. Check edge cases:
   - N = 0, N = 1, N = 2
   - All elements equal
   - Already sorted / reverse sorted
   - Maximum values (10^9, 10^18)
   - Negative numbers
   - Empty strings
7. If stuck > 15 minutes: REWRITE the function from scratch.
8. If stuck > 30 minutes: Try a DIFFERENT algorithm entirely.
```
