# Quick-Start Baselines

Get on the leaderboard in 10 minutes. Then improve from there.
Every baseline here is copy-paste ready. Zero configuration.

---

## Tabular Classification (Kaggle-Style)

### LightGBM Baseline (5 minutes to leaderboard)
```python
import pandas as pd
import lightgbm as lgb
from sklearn.model_selection import StratifiedKFold
import numpy as np

# Load
train = pd.read_csv('train.csv')
test = pd.read_csv('test.csv')
sample_sub = pd.read_csv('sample_submission.csv')

TARGET = 'target'  # CHANGE THIS
ID = 'id'          # CHANGE THIS

# Separate features
features = [c for c in train.columns if c not in [TARGET, ID]]
X = train[features]
y = train[TARGET]
X_test = test[features]

# Auto-handle categoricals
cat_features = X.select_dtypes(include=['object', 'category']).columns.tolist()
for col in cat_features:
    X[col] = X[col].astype('category')
    X_test[col] = X_test[col].astype('category')

# CV + predict
N_FOLDS = 5
oof_preds = np.zeros(len(X))
test_preds = np.zeros(len(X_test))
skf = StratifiedKFold(n_splits=N_FOLDS, shuffle=True, random_state=42)

for fold, (tr_idx, va_idx) in enumerate(skf.split(X, y)):
    print(f"Fold {fold + 1}/{N_FOLDS}")
    X_tr, X_va = X.iloc[tr_idx], X.iloc[va_idx]
    y_tr, y_va = y.iloc[tr_idx], y.iloc[va_idx]

    model = lgb.LGBMClassifier(
        n_estimators=1000, learning_rate=0.05, num_leaves=31,
        subsample=0.8, colsample_bytree=0.8, random_state=42,
        verbose=-1
    )
    model.fit(X_tr, y_tr, eval_set=[(X_va, y_va)],
              callbacks=[lgb.early_stopping(50), lgb.log_evaluation(100)])

    oof_preds[va_idx] = model.predict_proba(X_va)[:, 1]
    test_preds += model.predict_proba(X_test)[:, 1] / N_FOLDS

# Submit
submission = sample_sub.copy()
submission[TARGET] = test_preds  # or (test_preds > 0.5).astype(int)
submission.to_csv('submission.csv', index=False)
print(f"Submission saved. Shape: {submission.shape}")
```

---

## Tabular Regression

### Same as above but swap:
```python
from sklearn.model_selection import KFold

# Replace StratifiedKFold with KFold
kf = KFold(n_splits=5, shuffle=True, random_state=42)

# Replace LGBMClassifier with LGBMRegressor
model = lgb.LGBMRegressor(
    n_estimators=1000, learning_rate=0.05, num_leaves=31,
    subsample=0.8, colsample_bytree=0.8, random_state=42,
    verbose=-1
)

# predict() instead of predict_proba()
oof_preds[va_idx] = model.predict(X_va)
test_preds += model.predict(X_test) / N_FOLDS
```

---

## NLP Classification (Transformers)

### HuggingFace Baseline
```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from transformers import TrainingArguments, Trainer
from datasets import Dataset
import pandas as pd
import numpy as np

train = pd.read_csv('train.csv')
test = pd.read_csv('test.csv')

TEXT_COL = 'text'    # CHANGE THIS
TARGET = 'label'     # CHANGE THIS
MODEL = 'microsoft/deberta-v3-base'  # Good all-rounder

tokenizer = AutoTokenizer.from_pretrained(MODEL)

def tokenize(batch):
    return tokenizer(batch[TEXT_COL], truncation=True, max_length=512, padding='max_length')

train_ds = Dataset.from_pandas(train).map(tokenize, batched=True)
test_ds = Dataset.from_pandas(test).map(tokenize, batched=True)

num_labels = train[TARGET].nunique()
model = AutoModelForSequenceClassification.from_pretrained(MODEL, num_labels=num_labels)

args = TrainingArguments(
    output_dir='./results',
    num_train_epochs=3,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=32,
    learning_rate=2e-5,
    weight_decay=0.01,
    fp16=True,
    save_strategy='epoch',
    evaluation_strategy='epoch',
    load_best_model_at_end=True,
)

trainer = Trainer(model=model, args=args, train_dataset=train_ds)
trainer.train()

preds = trainer.predict(test_ds)
predictions = np.argmax(preds.predictions, axis=-1)
```

---

## Image Classification (PyTorch)

### timm Baseline (Fast, strong)
```python
import timm
import torch
from torch.utils.data import DataLoader, Dataset
from torchvision import transforms
from PIL import Image
import pandas as pd
import os

MODEL = 'efficientnet_b0'  # Upgrade to b3/b4 later

# Dataset
class ImageDataset(Dataset):
    def __init__(self, df, img_dir, transform, target_col=None):
        self.df = df
        self.img_dir = img_dir
        self.transform = transform
        self.target_col = target_col

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        row = self.df.iloc[idx]
        img = Image.open(os.path.join(self.img_dir, row['image'])).convert('RGB')
        img = self.transform(img)
        if self.target_col:
            return img, row[self.target_col]
        return img

transform_train = transforms.Compose([
    transforms.RandomResizedCrop(224),
    transforms.RandomHorizontalFlip(),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
])

transform_test = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
])

# Model
model = timm.create_model(MODEL, pretrained=True, num_classes=NUM_CLASSES)
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-4, weight_decay=0.01)
criterion = torch.nn.CrossEntropyLoss()

# Train loop (simplified)
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model.to(device)
for epoch in range(5):
    model.train()
    for batch_imgs, batch_labels in train_loader:
        batch_imgs, batch_labels = batch_imgs.to(device), batch_labels.to(device)
        outputs = model(batch_imgs)
        loss = criterion(outputs, batch_labels)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
```

---

## Time Series Forecasting

### LightGBM with Lag Features
```python
import pandas as pd
import numpy as np
import lightgbm as lgb

df = pd.read_csv('train.csv', parse_dates=['date'])
df = df.sort_values(['id', 'date'])

TARGET = 'sales'  # CHANGE THIS

# Lag features
for lag in [1, 7, 14, 28]:
    df[f'lag_{lag}'] = df.groupby('id')[TARGET].shift(lag)

# Rolling features
for window in [7, 14, 28]:
    df[f'roll_mean_{window}'] = df.groupby('id')[TARGET].transform(
        lambda x: x.shift(1).rolling(window).mean()
    )
    df[f'roll_std_{window}'] = df.groupby('id')[TARGET].transform(
        lambda x: x.shift(1).rolling(window).std()
    )

# Date features
df['dayofweek'] = df['date'].dt.dayofweek
df['month'] = df['date'].dt.month
df['day'] = df['date'].dt.day

# Time-based split (NEVER random split for time series)
train_df = df[df['date'] < '2023-01-01']
val_df = df[df['date'] >= '2023-01-01']

features = [c for c in df.columns if c not in [TARGET, 'date', 'id']]
model = lgb.LGBMRegressor(n_estimators=1000, learning_rate=0.05, verbose=-1)
model.fit(train_df[features], train_df[TARGET],
          eval_set=[(val_df[features], val_df[TARGET])],
          callbacks=[lgb.early_stopping(50)])
```

---

## Competitive Programming (Python Baseline)

### Fast I/O + Common Imports
```python
import sys
from collections import defaultdict, deque, Counter
from itertools import combinations, permutations, accumulate
from functools import lru_cache
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
from math import gcd, inf, ceil, floor, log2

input = sys.stdin.readline

def main():
    n = int(input())
    a = list(map(int, input().split()))
    # solve here
    print(answer)

main()
```

### C++ Fast Template
```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define vi vector<int>
#define vll vector<long long>
#define pb push_back
#define all(x) (x).begin(), (x).end()
#define F first
#define S second

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    // solve here

    return 0;
}
```

---

## Recommendation System

### Collaborative Filtering Baseline
```python
from sklearn.metrics.pairwise import cosine_similarity
from scipy.sparse import csr_matrix
import numpy as np
import pandas as pd

interactions = pd.read_csv('interactions.csv')

# User-item matrix
user_ids = interactions['user_id'].astype('category')
item_ids = interactions['item_id'].astype('category')
matrix = csr_matrix((interactions['rating'],
                     (user_ids.cat.codes, item_ids.cat.codes)))

# Item-item similarity
item_sim = cosine_similarity(matrix.T)

# Predict
def predict(user_code, item_code, k=20):
    user_items = matrix[user_code].toarray().flatten()
    sim_scores = item_sim[item_code]
    rated = np.nonzero(user_items)[0]
    top_k = rated[np.argsort(sim_scores[rated])[-k:]]
    num = np.sum(sim_scores[top_k] * user_items[top_k])
    den = np.sum(np.abs(sim_scores[top_k])) + 1e-8
    return num / den
```

---

## Quick Decision Tree

```
What kind of competition?
├── Tabular data → LightGBM baseline (above)
├── Text/NLP → DeBERTa baseline (above)
├── Images → EfficientNet/timm baseline (above)
├── Time series → LightGBM + lag features (above)
├── Recommendation → Collaborative filtering (above)
├── Competitive programming → Python fast I/O (above)
├── Graph/Network → Node2Vec → LightGBM
├── Audio → Whisper embeddings → classifier
└── Multi-modal → Concatenate embeddings → LightGBM
```
