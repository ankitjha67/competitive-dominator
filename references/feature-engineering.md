# Feature Engineering Cookbook

Every Kaggle grandmaster says the same thing: feature engineering is 80% of the win.
This cookbook gives you concrete transformations organized by column type.

**Workflow:** Run `scripts/auto_eda.py` first → identify column types → apply recipes below.

---

## Numeric Features

### Basic Transforms
```python
import numpy as np

# Log transform (for right-skewed features like price, income, counts)
df['price_log'] = np.log1p(df['price'])  # log1p handles zeros safely

# Square root (milder than log, good for counts)
df['count_sqrt'] = np.sqrt(df['count'])

# Box-Cox (auto-finds best power transform — requires all positive values)
from scipy.stats import boxcox
df['price_boxcox'], _ = boxcox(df['price'] + 1)

# Binning (continuous → categorical, captures non-linear relationships)
df['age_bin'] = pd.cut(df['age'], bins=[0, 18, 35, 50, 65, 100],
                        labels=['child', 'young', 'mid', 'senior', 'elderly'])

# Rank transform (robust to outliers, preserves order)
df['price_rank'] = df['price'].rank(pct=True)

# Clipping outliers (keeps distribution shape, removes extremes)
lower, upper = df['price'].quantile([0.01, 0.99])
df['price_clipped'] = df['price'].clip(lower, upper)
```

### Interaction Features
```python
# Arithmetic combinations (try ALL pairs for top features)
df['price_per_sqft'] = df['price'] / (df['sqft'] + 1)
df['rooms_x_sqft'] = df['rooms'] * df['sqft']
df['price_minus_avg'] = df['price'] - df['price'].mean()

# Polynomial features (use sparingly — explosion risk)
df['price_sq'] = df['price'] ** 2
df['price_x_rooms'] = df['price'] * df['rooms']

# Ratio features (often the most powerful for business data)
df['debt_to_income'] = df['debt'] / (df['income'] + 1)
df['click_through_rate'] = df['clicks'] / (df['impressions'] + 1)
```

### Statistical Features (per row, across multiple columns)
```python
numeric_cols = ['feat1', 'feat2', 'feat3', 'feat4']
df['row_mean'] = df[numeric_cols].mean(axis=1)
df['row_std'] = df[numeric_cols].std(axis=1)
df['row_max'] = df[numeric_cols].max(axis=1)
df['row_min'] = df[numeric_cols].min(axis=1)
df['row_range'] = df['row_max'] - df['row_min']
df['row_sum'] = df[numeric_cols].sum(axis=1)
df['row_kurtosis'] = df[numeric_cols].kurtosis(axis=1)
df['row_null_count'] = df[numeric_cols].isnull().sum(axis=1)
```

---

## Categorical Features

### Encoding Strategies
```python
# Label Encoding (ordinal categories: low/medium/high)
from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
df['size_encoded'] = le.fit_transform(df['size'])  # small=2, medium=1, large=0

# One-Hot Encoding (nominal categories with <15 unique values)
df = pd.get_dummies(df, columns=['color'], prefix='color')

# Frequency Encoding (how common is this category?)
freq = df['city'].value_counts(normalize=True)
df['city_freq'] = df['city'].map(freq)

# Target Encoding (mean of target per category — MUST be done inside CV!)
# See references/cv-strategies.md for proper implementation
def target_encode(train, val, col, target, smoothing=10):
    global_mean = train[target].mean()
    agg = train.groupby(col)[target].agg(['mean', 'count'])
    smooth = (agg['count'] * agg['mean'] + smoothing * global_mean) / (agg['count'] + smoothing)
    train_encoded = train[col].map(smooth).fillna(global_mean)
    val_encoded = val[col].map(smooth).fillna(global_mean)
    return train_encoded, val_encoded

# Count Encoding
df['city_count'] = df['city'].map(df['city'].value_counts())

# Binary Encoding (high cardinality, <256 unique — better than one-hot)
import category_encoders as ce
encoder = ce.BinaryEncoder(cols=['city'])
df = encoder.fit_transform(df)
```

### Combination Features
```python
# Combine two categoricals → new category (captures interactions)
df['city_type'] = df['city'].astype(str) + '_' + df['property_type'].astype(str)

# Then apply frequency or target encoding to the combination
```

---

## DateTime Features

```python
# Extract everything useful from a datetime column
df['date'] = pd.to_datetime(df['date'])

# Calendar features
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day'] = df['date'].dt.day
df['dayofweek'] = df['date'].dt.dayofweek    # 0=Monday
df['dayofyear'] = df['date'].dt.dayofyear
df['weekofyear'] = df['date'].dt.isocalendar().week.astype(int)
df['quarter'] = df['date'].dt.quarter
df['is_weekend'] = df['dayofweek'].isin([5, 6]).astype(int)
df['is_month_start'] = df['date'].dt.is_month_start.astype(int)
df['is_month_end'] = df['date'].dt.is_month_end.astype(int)

# Cyclical encoding (tells model that Dec→Jan is close, not far)
df['month_sin'] = np.sin(2 * np.pi * df['month'] / 12)
df['month_cos'] = np.cos(2 * np.pi * df['month'] / 12)
df['dow_sin'] = np.sin(2 * np.pi * df['dayofweek'] / 7)
df['dow_cos'] = np.cos(2 * np.pi * df['dayofweek'] / 7)
df['hour_sin'] = np.sin(2 * np.pi * df['hour'] / 24)
df['hour_cos'] = np.cos(2 * np.pi * df['hour'] / 24)

# Time-since features
df['days_since_start'] = (df['date'] - df['date'].min()).dt.days
df['days_until_end'] = (df['date'].max() - df['date']).dt.days

# Holiday flags (install: pip install holidays)
import holidays
us_holidays = holidays.US()
df['is_holiday'] = df['date'].dt.date.apply(lambda d: d in us_holidays).astype(int)
```

---

## Time-Series / Lag Features

```python
# Sort by time first!
df = df.sort_values(['id', 'date'])

TARGET = 'sales'

# Lag features (most powerful for time series)
for lag in [1, 2, 3, 7, 14, 28, 30, 60, 90, 365]:
    df[f'lag_{lag}'] = df.groupby('id')[TARGET].shift(lag)

# Rolling statistics
for window in [3, 7, 14, 28, 90]:
    rolled = df.groupby('id')[TARGET].shift(1).rolling(window)
    df[f'roll_mean_{window}'] = rolled.mean().values
    df[f'roll_std_{window}'] = rolled.std().values
    df[f'roll_min_{window}'] = rolled.min().values
    df[f'roll_max_{window}'] = rolled.max().values

# Expanding statistics (all history up to this point)
df['expanding_mean'] = df.groupby('id')[TARGET].expanding().mean().values

# Difference features (velocity, acceleration)
df['diff_1'] = df.groupby('id')[TARGET].diff(1)
df['diff_7'] = df.groupby('id')[TARGET].diff(7)
df['pct_change_1'] = df.groupby('id')[TARGET].pct_change(1)

# CRITICAL: Always shift by at least 1 to avoid leakage
# df.groupby('id')[TARGET].shift(0) = LEAKAGE (includes current value)
# df.groupby('id')[TARGET].shift(1) = SAFE (previous value only)
```

---

## Text Features

```python
# Basic statistics (always start here)
df['text_len'] = df['text'].str.len()
df['word_count'] = df['text'].str.split().str.len()
df['unique_words'] = df['text'].apply(lambda x: len(set(str(x).split())))
df['avg_word_len'] = df['text'].apply(lambda x: np.mean([len(w) for w in str(x).split()]))
df['sentence_count'] = df['text'].str.count('[.!?]')
df['exclamation_count'] = df['text'].str.count('!')
df['question_count'] = df['text'].str.count(r'\?')
df['uppercase_ratio'] = df['text'].apply(lambda x: sum(1 for c in str(x) if c.isupper()) / max(len(str(x)), 1))
df['digit_ratio'] = df['text'].apply(lambda x: sum(1 for c in str(x) if c.isdigit()) / max(len(str(x)), 1))

# TF-IDF (classic, still strong for tabular+text combinations)
from sklearn.feature_extraction.text import TfidfVectorizer
tfidf = TfidfVectorizer(max_features=100, ngram_range=(1, 2))
tfidf_features = tfidf.fit_transform(df['text'].fillna(''))
# Add top components to dataframe
from sklearn.decomposition import TruncatedSVD
svd = TruncatedSVD(n_components=10)
text_svd = svd.fit_transform(tfidf_features)
for i in range(10):
    df[f'text_svd_{i}'] = text_svd[:, i]

# Sentence embeddings (heavy but powerful)
# Option 1: sentence-transformers
from sentence_transformers import SentenceTransformer
model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings = model.encode(df['text'].tolist(), show_progress_bar=True)
for i in range(embeddings.shape[1]):
    df[f'emb_{i}'] = embeddings[:, i]
```

---

## Geospatial Features

```python
from math import radians, cos, sin, sqrt, atan2

# Haversine distance (distance between two lat/lon points)
def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # Earth's radius in km
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    return 2 * R * atan2(sqrt(a), sqrt(1-a))

# Distance to key points
df['dist_to_center'] = df.apply(lambda r: haversine(r['lat'], r['lon'], CENTER_LAT, CENTER_LON), axis=1)
df['dist_to_airport'] = df.apply(lambda r: haversine(r['lat'], r['lon'], AIRPORT_LAT, AIRPORT_LON), axis=1)

# Geohash clustering (group nearby points)
df['lat_round'] = (df['lat'] * 10).round() / 10  # ~11km precision
df['lon_round'] = (df['lon'] * 10).round() / 10
df['geo_cluster'] = df['lat_round'].astype(str) + '_' + df['lon_round'].astype(str)

# Then apply aggregation features per cluster
df['cluster_mean_price'] = df.groupby('geo_cluster')['price'].transform('mean')
df['cluster_count'] = df.groupby('geo_cluster')['price'].transform('count')
```

---

## Aggregation Features (Group Statistics)

The single most powerful feature engineering technique for tabular data:

```python
# For each categorical column, compute statistics of numeric columns
for cat_col in ['city', 'category', 'user_id']:
    for num_col in ['price', 'quantity', 'rating']:
        for agg in ['mean', 'std', 'min', 'max', 'median', 'count']:
            col_name = f'{cat_col}_{num_col}_{agg}'
            df[col_name] = df.groupby(cat_col)[num_col].transform(agg)

# Difference from group mean (how unusual is this row within its group?)
df['price_vs_city_mean'] = df['price'] - df['city_price_mean']
df['price_city_zscore'] = (df['price'] - df['city_price_mean']) / (df['city_price_std'] + 1e-8)

# Rank within group
df['price_rank_in_city'] = df.groupby('city')['price'].rank(pct=True)

# Count encoding within groups
df['user_purchase_count'] = df.groupby('user_id')['order_id'].transform('count')
df['user_unique_categories'] = df.groupby('user_id')['category'].transform('nunique')
```

---

## Missing Value Features

```python
# Missing indicator (the PATTERN of missingness can be informative)
for col in df.columns:
    if df[col].isnull().sum() > 0:
        df[f'{col}_is_missing'] = df[col].isnull().astype(int)

# Row-level missing count
df['total_missing'] = df.isnull().sum(axis=1)

# Missing value imputation strategies
# Numeric: median (robust to outliers) or mean
df['price'].fillna(df['price'].median(), inplace=True)

# Categorical: mode or 'MISSING' as its own category
df['city'].fillna('MISSING', inplace=True)

# Group-based imputation (smarter: fill with group median)
df['price'] = df.groupby('city')['price'].transform(lambda x: x.fillna(x.median()))
```

---

## Feature Selection (After Engineering)

```python
# 1. Remove zero-variance features
from sklearn.feature_selection import VarianceThreshold
selector = VarianceThreshold(threshold=0.0)
selector.fit(X)
zero_var_cols = X.columns[~selector.get_support()].tolist()
print(f"Remove {len(zero_var_cols)} zero-variance columns: {zero_var_cols}")

# 2. Remove highly correlated features (keep one from each pair)
corr_matrix = X.corr().abs()
upper = corr_matrix.where(np.triu(np.ones(corr_matrix.shape), k=1).astype(bool))
drop_cols = [col for col in upper.columns if any(upper[col] > 0.95)]
print(f"Remove {len(drop_cols)} highly correlated columns")

# 3. LightGBM feature importance (train a quick model, check importance)
model = lgb.LGBMClassifier(n_estimators=100, verbose=-1)
model.fit(X, y)
importance = pd.DataFrame({
    'feature': X.columns,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)
print(importance.head(20))

# 4. Null importance test (are features better than random?)
# Shuffle target, train model, get importance
# Features whose real importance < shuffled importance are noise
# See frameworks/advanced-techniques.md for full implementation

# 5. Adversarial feature removal
# If adversarial validation AUC > 0.7, remove features that
# distinguish train from test — they cause distribution shift
```

---

## Feature Engineering Priority Order

Spend your time on these in order of impact:

| Priority | Technique | Expected Impact | Time |
|----------|-----------|----------------|------|
| 1 | Aggregation features | ★★★★★ | 30 min |
| 2 | Lag/rolling features (time data) | ★★★★★ | 20 min |
| 3 | Target encoding | ★★★★ | 15 min |
| 4 | DateTime decomposition | ★★★★ | 10 min |
| 5 | Interaction features (top 5 pairs) | ★★★ | 20 min |
| 6 | Text statistics + TF-IDF SVD | ★★★ | 15 min |
| 7 | Missing value indicators | ★★★ | 5 min |
| 8 | Log/sqrt transforms for skewed | ★★ | 5 min |
| 9 | Frequency encoding | ★★ | 5 min |
| 10 | Geospatial features | ★★ | 15 min |

**Golden rule:** 10 well-chosen aggregation features beat 100 random polynomial features.
