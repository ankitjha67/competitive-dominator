# ML Competition Playbook

## The Winning Framework

### Phase 1: Foundation (Day 1-2)
```
1. Read EVERYTHING: Rules, evaluation metric, forums, FAQ, data description
2. EDA: Distributions, correlations, missing patterns, target analysis, train/test shift
3. Build robust CV: This is your COMPASS — without it you're guessing
4. Simple baseline: Linear model or LightGBM with raw features → submit
5. Understand the metric: How does it penalize errors? What does optimal look like?
```

### Phase 2: Feature Engineering (Day 3-7)
```
6. Domain feature engineering: The single biggest lever in most competitions
7. Automated feature generation: Interactions, aggregations, embeddings
8. Feature selection: Remove noise (permutation importance, null importance test)
9. Handle missing values strategically: Not just fillna(0) — understand WHY missing
10. Data augmentation: For CV/NLP, synthetic oversampling for tabular
```

### Phase 3: Modeling (Day 8-12)
```
11. Hyperparameter tuning: Optuna on CV, NOT public LB
12. Multiple model families: LightGBM + XGBoost + CatBoost minimum
13. Neural networks: Only if data is large enough AND features are complex
14. Stacking: Out-of-fold predictions as meta-features
15. Pseudo-labeling: Confident test predictions as additional training (carefully)
```

### Phase 4: Ensemble & Submit (Day 13-14)
```
16. Final ensemble: Blend top diverse models
17. Threshold optimization: For classification metrics with thresholds (F1, etc.)
18. Submission sanity: Format, size, no NaN/Inf, correct IDs, correct column names
19. Final selections: 1 safe (best CV), 1 risky (best LB)
```

## Cross-Validation Patterns

```python
from sklearn.model_selection import StratifiedKFold, GroupKFold, TimeSeriesSplit

def get_cv(task_type, n_splits=5):
    """Select CV strategy. THE most important decision in ML competitions."""
    if task_type == "classification":
        return StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42)
    elif task_type == "grouped":
        return GroupKFold(n_splits=n_splits)
    elif task_type == "timeseries":
        return TimeSeriesSplit(n_splits=n_splits)
    elif task_type == "regression":
        from sklearn.model_selection import KFold
        return KFold(n_splits=n_splits, shuffle=True, random_state=42)
    else:
        return StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42)
```

## Ensemble Weight Optimization

```python
import numpy as np
from scipy.optimize import minimize

def optimize_weights(predictions_list, true_labels, metric_fn, higher_is_better=True):
    """Find optimal blending weights for ensemble."""
    n_models = len(predictions_list)
    
    def objective(weights):
        blended = sum(w * p for w, p in zip(weights, predictions_list))
        score = metric_fn(true_labels, blended)
        return -score if higher_is_better else score
    
    constraints = {"type": "eq", "fun": lambda w: np.sum(w) - 1.0}
    bounds = [(0, 1)] * n_models
    initial = [1.0 / n_models] * n_models
    
    result = minimize(objective, initial, method="SLSQP", bounds=bounds, constraints=constraints)
    
    print(f"Optimal weights: {[f'{w:.3f}' for w in result.x]}")
    print(f"Ensemble score: {-result.fun if higher_is_better else result.fun:.6f}")
    return result.x
```

## LLM Competition Strategies

```
PROMPT ENGINEERING:
- System: Role → Context → Constraints → Output format
- Few-shot: 3-5 diverse examples covering edge cases
- Chain-of-thought: "Think step by step" + structured reasoning
- Self-consistency: Generate 5 responses, take majority vote
- Temperature: 0.0-0.2 for factual, 0.5-0.7 for creative

RAG PIPELINE:
- Chunking: Semantic (by paragraph/section) > fixed-size. 10-20% overlap.
- Embedding: text-embedding-3-small (fast) or text-embedding-3-large (better)
- Retrieval: Hybrid BM25 + dense > pure dense > pure sparse
- Reranking: Cross-encoder reranking of top-K (significant quality boost)
- Evaluation: Measure faithfulness, relevance, answer correctness separately

FINE-TUNING:
- Data quality > quantity: 1000 great examples > 10000 noisy
- LoRA/QLoRA for limited compute (4-bit quantization + LoRA = fits on consumer GPU)
- Learning rate: 1e-5 to 5e-5 (full), 1e-4 to 3e-4 (LoRA)
- Always evaluate on held-out test set, report multiple metrics
```

## Platform-Specific Tips

```
KAGGLE:
- Notebooks: 9hr GPU / 12hr CPU runtime limit
- Internet disabled for submissions in many competitions
- Two submissions per day — use wisely
- Private LB uses DIFFERENT data split — trust your CV
- Public notebooks are goldmines for ideas (but don't copy — improve)

KAGGLE ENVIRONMENT:
IS_KAGGLE = os.path.exists("/kaggle/input")
DATA_DIR = "/kaggle/input" if IS_KAGGLE else "./data"
OUTPUT_DIR = "/kaggle/working" if IS_KAGGLE else "./output"
```

## Reproducibility Checklist
```
□ requirements.txt with exact versions (pip freeze > requirements.txt)
□ config.yaml with all hyperparameters
□ train.py with fixed random seeds EVERYWHERE
□ predict.py for inference
□ README.md with reproduction steps
□ Same seeds: random.seed(42), np.random.seed(42), torch.manual_seed(42)
```
