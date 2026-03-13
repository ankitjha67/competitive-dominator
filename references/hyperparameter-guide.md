# Hyperparameter Tuning Reference

Copy-paste Optuna configs for every major model type.
Each config encodes competition-winning search spaces — not textbook defaults.

---

## Optuna Setup (Universal)

```python
import optuna
optuna.logging.set_verbosity(optuna.logging.WARNING)

study = optuna.create_study(
    direction='minimize',  # or 'maximize' — MATCH YOUR METRIC
    sampler=optuna.samplers.TPESampler(seed=42),
    pruner=optuna.pruners.MedianPruner(n_startup_trials=5)
)
study.optimize(objective, n_trials=100, timeout=3600)  # 1 hour max

print(f"Best trial: {study.best_trial.value}")
print(f"Best params: {study.best_trial.params}")
```

---

## LightGBM

```python
def objective_lgbm(trial):
    params = {
        'n_estimators': 2000,
        'learning_rate': trial.suggest_float('lr', 0.005, 0.1, log=True),
        'num_leaves': trial.suggest_int('num_leaves', 16, 256),
        'max_depth': trial.suggest_int('max_depth', 3, 12),
        'min_child_samples': trial.suggest_int('min_child_samples', 5, 100),
        'subsample': trial.suggest_float('subsample', 0.5, 1.0),
        'colsample_bytree': trial.suggest_float('colsample_bytree', 0.3, 1.0),
        'reg_alpha': trial.suggest_float('reg_alpha', 1e-8, 10.0, log=True),
        'reg_lambda': trial.suggest_float('reg_lambda', 1e-8, 10.0, log=True),
        'min_split_gain': trial.suggest_float('min_split_gain', 0.0, 1.0),
        'verbose': -1,
    }

    model = lgb.LGBMClassifier(**params)  # or LGBMRegressor
    # Use your CV function here
    score = cross_val_score(model, X, y, cv=5, scoring='roc_auc').mean()
    return -score  # negate if maximizing
```

### LightGBM competition-winning ranges:
| Parameter | Safe range | Aggressive range |
|-----------|-----------|-----------------|
| learning_rate | 0.01 - 0.1 | 0.005 - 0.3 |
| num_leaves | 31 - 128 | 16 - 512 |
| max_depth | 5 - 8 | 3 - 15 |
| min_child_samples | 20 - 100 | 1 - 300 |
| subsample | 0.7 - 1.0 | 0.4 - 1.0 |
| colsample_bytree | 0.7 - 1.0 | 0.3 - 1.0 |
| reg_alpha | 0.0 - 1.0 | 1e-8 - 100 |
| reg_lambda | 0.0 - 1.0 | 1e-8 - 100 |

---

## XGBoost

```python
def objective_xgb(trial):
    params = {
        'n_estimators': 2000,
        'learning_rate': trial.suggest_float('lr', 0.005, 0.1, log=True),
        'max_depth': trial.suggest_int('max_depth', 3, 12),
        'min_child_weight': trial.suggest_int('min_child_weight', 1, 100),
        'subsample': trial.suggest_float('subsample', 0.5, 1.0),
        'colsample_bytree': trial.suggest_float('colsample_bytree', 0.3, 1.0),
        'gamma': trial.suggest_float('gamma', 0.0, 5.0),
        'reg_alpha': trial.suggest_float('reg_alpha', 1e-8, 10.0, log=True),
        'reg_lambda': trial.suggest_float('reg_lambda', 1e-8, 10.0, log=True),
        'tree_method': 'gpu_hist',  # use 'hist' for CPU
        'eval_metric': 'auc',
        'verbosity': 0,
    }
    # ... CV loop with early stopping
```

---

## CatBoost

```python
def objective_catboost(trial):
    params = {
        'iterations': 2000,
        'learning_rate': trial.suggest_float('lr', 0.01, 0.3, log=True),
        'depth': trial.suggest_int('depth', 4, 10),
        'l2_leaf_reg': trial.suggest_float('l2_leaf_reg', 1e-3, 10.0, log=True),
        'bagging_temperature': trial.suggest_float('bagging_temp', 0.0, 10.0),
        'random_strength': trial.suggest_float('random_strength', 0.0, 10.0),
        'border_count': trial.suggest_int('border_count', 32, 255),
        'verbose': 0,
        'task_type': 'GPU',  # or 'CPU'
    }
```

---

## Neural Networks (PyTorch)

```python
def objective_nn(trial):
    lr = trial.suggest_float('lr', 1e-5, 1e-2, log=True)
    weight_decay = trial.suggest_float('wd', 1e-6, 1e-2, log=True)
    dropout = trial.suggest_float('dropout', 0.0, 0.5)
    hidden_size = trial.suggest_categorical('hidden', [64, 128, 256, 512])
    n_layers = trial.suggest_int('n_layers', 1, 4)
    batch_size = trial.suggest_categorical('batch_size', [32, 64, 128, 256])
    scheduler = trial.suggest_categorical('scheduler', ['cosine', 'linear', 'none'])
    # ... build and train model
```

### Neural network winning ranges:
| Parameter | Typical range |
|-----------|--------------|
| Learning rate | 1e-5 to 1e-2 (start at 3e-4) |
| Weight decay | 1e-6 to 1e-2 |
| Dropout | 0.0 to 0.5 |
| Batch size | 32 to 512 |
| Hidden dim | 64 to 1024 |
| Epochs | 10 to 100 (with early stopping) |

---

## Transformers (NLP Fine-tuning)

```python
def objective_nlp(trial):
    lr = trial.suggest_float('lr', 5e-6, 5e-5, log=True)
    warmup_ratio = trial.suggest_float('warmup', 0.0, 0.2)
    weight_decay = trial.suggest_float('wd', 0.0, 0.1)
    epochs = trial.suggest_int('epochs', 2, 5)
    batch_size = trial.suggest_categorical('batch', [8, 16, 32])
    max_length = trial.suggest_categorical('max_len', [128, 256, 512])
```

### NLP fine-tuning golden ranges:
| Parameter | Range | Notes |
|-----------|-------|-------|
| Learning rate | 1e-5 to 5e-5 | 2e-5 is the classic default |
| Warmup ratio | 0.06 to 0.1 | Higher for small datasets |
| Weight decay | 0.01 to 0.1 | |
| Epochs | 2 to 5 | More = overfit for small data |
| Batch size | 16 to 32 | Larger needs warmup |

---

## Random Forest / Extra Trees (Quick Baseline Tuning)

```python
def objective_rf(trial):
    params = {
        'n_estimators': trial.suggest_int('n_estimators', 100, 2000),
        'max_depth': trial.suggest_int('max_depth', 5, 50),
        'min_samples_split': trial.suggest_int('min_samples_split', 2, 20),
        'min_samples_leaf': trial.suggest_int('min_samples_leaf', 1, 10),
        'max_features': trial.suggest_categorical('max_features', ['sqrt', 'log2', 0.5, 0.8]),
    }
```

---

## Tuning Strategy (Meta-Rules)

### Order of tuning (highest impact first):
1. **Learning rate** — Always tune first. Has the biggest impact.
2. **Tree depth / num_leaves** — Controls model complexity.
3. **Regularization** (alpha, lambda) — Prevents overfitting.
4. **Subsampling** (row + column) — Adds randomness.
5. **Min samples per leaf** — Fine-tunes bias/variance.

### Time budget allocation:
| Time available | Strategy |
|---------------|----------|
| 10 minutes | Use defaults. Focus on features instead. |
| 1 hour | 50 Optuna trials on LightGBM. |
| 3 hours | 100 trials each for LGB + XGB. Ensemble both. |
| 1 day | Full Optuna for 3 model types + ensemble weights. |

### Golden rule:
**Feature engineering > hyperparameter tuning.** If you have 4 hours,
spend 3 on features and 1 on tuning. Not the other way around.
