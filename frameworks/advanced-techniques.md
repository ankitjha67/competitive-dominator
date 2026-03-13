# Advanced Techniques Catalog

## For When Standard Approaches Hit Their Ceiling

This catalog contains techniques that separate top 1% solutions from top 10%.
Use AFTER a solid baseline is established and standard optimization is exhausted.

---

## Tabular Data (Kaggle-Style)

### Tier 1: Feature Engineering (Biggest Impact)

```
NULL IMPORTANCE TEST:
Train model with real target → get feature importances.
Train model with SHUFFLED target → get null importances.
Features where real importance < null importance → NOISE. Remove them.
Typically removes 10-30% of features, improves CV by 0.5-2%.

AGGREGATION FEATURES (for grouped data):
For each group (user_id, product_id, category):
  - count, nunique, mean, std, min, max, median
  - Percentile rank within group
  - Time since first/last event in group
  - Rolling aggregations (last 7/30/90 days)
  These are often the TOP features in winning solutions.

FREQUENCY ENCODING:
Replace categorical values with their frequency in training data.
Simple but surprisingly powerful. Works because rare categories
often behave differently than common ones.

COMBINATION FEATURES:
Concatenate 2-3 categorical features: f"{city}_{category}_{dayofweek}"
Then target-encode or frequency-encode the combination.
Captures interaction effects without explicit feature engineering.

CYCLICAL ENCODING:
For periodic features (hour, day_of_week, month):
  sin_feature = np.sin(2 * np.pi * feature / period)
  cos_feature = np.cos(2 * np.pi * feature / period)
This ensures hour 23 and hour 0 are close (which they are in reality).

LAG FEATURES (time series / sequential):
For each entity, compute: value at t-1, t-2, t-7, t-14, t-30
Plus: diff(t, t-1), diff(t, t-7), rolling_mean(7), rolling_std(7)
These capture momentum, seasonality, and volatility.
```

### Tier 2: Advanced Models

```
TABNET:
- Neural network designed for tabular data
- Built-in feature selection via attention mechanism
- Often competitive with GBDT on medium-to-large datasets
- pip install pytorch-tabnet

AUTOGLUON:
- AutoML that ensembles many models automatically
- Often achieves top-10% Kaggle scores with ZERO tuning
- pip install autogluon
- AutoGluon takes ~2-4 hours but produces strong ensemble

CATBOOST WITH NATIVE CATEGORICALS:
- CatBoost handles categoricals natively (no encoding needed)
- Often best for high-cardinality categoricals
- Use cat_features parameter to specify categorical columns
- Typically slower than LightGBM but sometimes better

DEEP TABULAR MODELS:
- FT-Transformer (Feature Tokenizer + Transformer)
- NODE (Neural Oblivious Decision Ensembles)
- These outperform GBDT on large datasets (>100K rows) with many features
```

### Tier 3: Ensemble & Post-Processing

```
RANK AVERAGING:
1. Convert each model's predictions to percentile ranks
2. Average the ranks
3. Convert back to prediction space
More robust than averaging raw predictions when models
have different output distributions.

STACKING WITH DIVERSE META-FEATURES:
Level 0: LightGBM, XGBoost, CatBoost, Ridge, RandomForest, ExtraTrees
Level 1: Feed OOF predictions + original features to a Ridge or LightGBM
Level 2: Simple average of multiple Level 1 configurations
Each level: 0.5-1.5% improvement typical.

NEGATIVE CORRELATION LEARNING:
Intentionally train ensemble members to make different errors.
High disagreement between models = each captures different patterns.
Measure: correlation between OOF residuals. Lower = better ensemble diversity.

QUANTILE REGRESSION + CLIPPING:
Train model to predict median AND 1st/99th percentiles.
Clip final predictions to [predicted_1st_pct, predicted_99th_pct].
Reduces extreme prediction errors significantly.
```

---

## Computer Vision

```
TEST-TIME AUGMENTATION (TTA):
For each test image, generate 4-8 augmented versions:
  original, hflip, vflip, rotate90, rotate180, rotate270
Average predictions across all versions. Typically +1-3% accuracy.

MULTI-SCALE INFERENCE:
Run inference at multiple resolutions (224, 288, 384, 480).
Average predictions. Captures both fine detail and global context.

PROGRESSIVE RESIZING:
Train at 128px → fine-tune at 224px → fine-tune at 384px.
Faster training + implicit regularization + better accuracy.

PSEUDO-LABELING:
1. Train on labeled data
2. Predict on unlabeled test data
3. Add high-confidence predictions (>0.95) as training data
4. Retrain on enlarged dataset
5. Repeat 2-3 times

KNOWLEDGE DISTILLATION:
Train large ensemble (teacher) → train smaller single model (student)
on teacher's soft predictions instead of hard labels.
Student often performs nearly as well as ensemble but is faster.

CUTMIX / MIXUP / MOSAIC:
CutMix: Replace random patch of image A with patch from image B.
MixUp: Linear interpolation of both images AND labels.
Mosaic: Combine 4 images in a 2×2 grid (used in YOLO).
All are strong regularizers that prevent overfitting.
```

---

## NLP

```
MODEL SELECTION HIERARCHY:
1. DeBERTa-v3-large (typically best single model for most NLP tasks)
2. RoBERTa-large
3. BERT-large
4. Ensemble of above

DOMAIN-ADAPTIVE PRE-TRAINING:
Before fine-tuning on the task, continue pre-training the LM
on UNLABELED text from the competition's domain.
Example: Medical NLP → continue pre-training on PubMed abstracts.
Typically +2-5% improvement on domain-specific tasks.

MULTI-SAMPLE DROPOUT:
Apply dropout multiple times to the same input during training.
Average the losses. Acts as ensemble regularization during training.
Free accuracy boost with negligible compute cost.

ADVERSARIAL TRAINING (FGM/PGD):
Add small perturbations to embedding layer during training.
Model becomes robust to input noise → better generalization.
FGM: Fast, single-step perturbation.
PGD: Multi-step, stronger but slower.

SENTENCE-LEVEL AUGMENTATION:
- Back-translation: English → French → English (via MarianMT)
- Synonym replacement (WordNet or contextual via BERT)
- Random insertion/deletion/swap
- EDA (Easy Data Augmentation): Combination of above

PSEUDO-LABELING FOR NLP:
Same as CV pseudo-labeling but applied to text classification.
Train → predict test → add confident predictions → retrain.
Particularly effective when labeled data is small (<5K examples).
```

---

## Time Series

```
FEATURE ENGINEERING HIERARCHY:
1. Lag features (t-1, t-2, ..., t-N)
2. Rolling statistics (mean, std, min, max over windows)
3. Expanding statistics (cumulative from start)
4. Fourier features (capture seasonality at multiple frequencies)
5. Holiday/event indicators (one-hot for known events)
6. External features (weather, economics, calendar)
7. Target encoding of time groups (hour, day, month effects)

MODELS BY HORIZON:
Short-term (1-7 steps): LightGBM with lag features, ARIMA
Medium-term (7-30 steps): Prophet, N-BEATS, Temporal Fusion Transformer
Long-term (30+ steps): Prophet, exponential smoothing, trend extrapolation

TEMPORAL VALIDATION (CRITICAL):
NEVER use random cross-validation for time series.
Always use expanding window or sliding window:
  Train: [day 1 — day 100], Test: [day 101 — day 120]
  Train: [day 1 — day 120], Test: [day 121 — day 140]
  Train: [day 1 — day 140], Test: [day 141 — day 160]

HIERARCHICAL FORECASTING:
If predicting at multiple levels (store × product × day):
1. Forecast at each level independently
2. Reconcile forecasts (top-down, bottom-up, or optimal combination)
This ensures store-level and product-level forecasts are consistent.

CONFORMAL PREDICTION INTERVALS:
After point prediction, compute prediction intervals that are
GUARANTEED to cover the true value with specified probability.
Useful when competition scores interval coverage.
```

---

## Algorithmic Competitions

```
SEGMENT TREE WITH LAZY PROPAGATION:
For range update + range query problems.
Build: O(N), Query: O(log N), Update: O(log N)
Common in: Range sum/min/max with range updates.

HEAVY-LIGHT DECOMPOSITION:
For path queries on trees.
Decomposes tree into chains, answers path queries in O(log² N).
Common in: Tree path queries, LCA-based problems.

CENTROID DECOMPOSITION:
For problems involving all pairs of paths in a tree.
Decomposes into O(log N) levels, each node appears once per level.
Common in: Counting paths with property X in trees.

CONVEX HULL TRICK / LI CHAO TREE:
Optimizes DP transitions of the form: dp[i] = min(a[j] × x[i] + b[j]).
Reduces O(N²) DP to O(N log N).
Common in: DP optimization with linear cost functions.

SUFFIX AUTOMATON:
Efficient string matching structure.
Build: O(N), counts all distinct substrings, answers many string queries.
Common in: String problems that suffix array can't handle efficiently.

FFT / NTT FOR POLYNOMIAL MULTIPLICATION:
When you need to multiply polynomials or compute convolutions.
O(N log N) vs naive O(N²).
Common in: Counting problems reducible to polynomial multiplication.

RANDOMIZED ALGORITHMS:
- Randomized pivot in quickselect (O(N) expected kth element)
- Random hashing to avoid adversarial collision attacks
- Randomized binary search on answer with probabilistic verification
Common in: Problems where deterministic solutions are too complex.
```

---

## Reinforcement Learning Competitions

```
BASELINE AGENTS (try these first):
1. Random agent (establish floor)
2. Heuristic agent (domain-specific rules)
3. DQN (Deep Q-Network) for discrete actions
4. PPO (Proximal Policy Optimization) for continuous actions

REWARD SHAPING:
- Dense rewards > sparse rewards (give partial credit for progress)
- Normalize rewards (running mean/std normalization)
- Curriculum: Start easy, gradually increase difficulty

OBSERVATION ENGINEERING:
- Stack last N frames (captures velocity/direction)
- Relative positions (distance to goal, not absolute coordinates)
- Feature engineering on observations (just like supervised ML)
- Action masking (prevent invalid actions to speed learning)
```

---

## Usage Protocol

```
1. FIRST: Establish strong baseline with standard methods
2. CHECK: What's the gap to the target score?
3. IF gap < 1%: Focus on ensembling and post-processing (Tier 3)
4. IF gap 1-5%: Apply advanced features and models (Tier 1-2)
5. IF gap > 5%: Fundamental approach may be wrong — reconsider algorithm
6. ALWAYS: Validate on CV before celebrating
7. NEVER: Apply advanced technique without understanding what it does
```
