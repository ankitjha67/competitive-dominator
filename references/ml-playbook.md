# ML Competition Playbook

## The Winning Framework (in order)

### Week 1 Strategy: Understand & Baseline
1. **Read everything** — rules, evaluation, forums, data description, kernel/notebook examples
2. **EDA** — distributions, correlations, missing patterns, target analysis
3. **Build a robust CV scheme** — this is your compass; without it you're guessing
4. **Simple baseline** — submit linear/LightGBM with minimal features
5. **Understand the metric** — how does it penalize errors? What does the optimal solution look like?

### Week 2 Strategy: Feature Engineering Sprint
6. **Domain feature engineering** — the biggest lever in most competitions
7. **Automated feature generation** — interactions, aggregations, embeddings
8. **Feature selection** — remove noise, keep signal (permutation importance, null importance)
9. **Data augmentation** — for CV/NLP tasks, synthetic minority oversampling for tabular

### Week 3 Strategy: Model Tuning & Diversity
10. **Hyperparameter tuning** — Optuna/HyperOpt on CV, not public LB
11. **Architecture search** — different model families for ensemble diversity
12. **Stacking** — out-of-fold predictions as meta-features
13. **Pseudo-labeling** — use confident test predictions as additional training data (carefully)

### Week 4 Strategy: Ensemble & Submit
14. **Final ensemble** — blend top diverse models
15. **Threshold optimization** — for classification metrics with thresholds
16. **Submission sanity checks** — format, size, no NaN/Inf, correct IDs
17. **Select final submissions** — one safe (best CV), one risky (best public LB)

---

## LLM-Specific Competition Strategies

### Prompt Engineering Competitions
- **System Prompt Design:** Role → Context → Task → Format → Constraints → Examples
- **Few-Shot Selection:** Choose examples that cover the diversity of the task
- **Chain of Thought:** "Let's think step by step" still works remarkably well
- **Self-Consistency:** Generate multiple responses, take majority vote
- **Structured Output:** JSON mode with schema validation
- **Temperature:** Low (0.0-0.3) for factual, medium (0.5-0.7) for creative

### RAG Competition Strategies
- **Chunking:** Semantic chunking > fixed-size; overlap 10-20%
- **Embedding Models:** sentence-transformers/all-MiniLM-L6-v2 is fast; text-embedding-3-large is better
- **Retrieval:** Hybrid (BM25 + dense) > pure dense > pure sparse
- **Reranking:** Cross-encoder reranking of top-K retrieved chunks
- **Context Window:** Pack as much relevant context as model allows
- **Evaluation:** Faithfulness, relevance, and answer correctness separately

### Fine-Tuning Competition Strategies
- **Data Quality > Quantity:** 1000 high-quality examples > 10000 noisy ones
- **LoRA/QLoRA:** Parameter-efficient fine-tuning for limited compute
- **Learning Rate:** 1e-5 to 5e-5 for full fine-tuning; 1e-4 to 3e-4 for LoRA
- **Evaluation:** Always held-out test set, report multiple metrics
- **Merging:** Merge LoRA weights for faster inference

---

## Competition-Winning Code Patterns

### Reproducible Experiment Tracking
```python
import json
from datetime import datetime
from pathlib import Path

class ExperimentTracker:
    def __init__(self, name: str):
        self.name = name
        self.timestamp = datetime.now().isoformat()
        self.config = {}
        self.metrics = {}
        self.log_dir = Path(f"experiments/{name}_{self.timestamp[:10]}")
        self.log_dir.mkdir(parents=True, exist_ok=True)
    
    def log_config(self, config: dict):
        self.config = config
        (self.log_dir / "config.json").write_text(json.dumps(config, indent=2))
    
    def log_metrics(self, metrics: dict):
        self.metrics.update(metrics)
        (self.log_dir / "metrics.json").write_text(json.dumps(self.metrics, indent=2))
    
    def log_cv_results(self, fold_scores: list):
        import numpy as np
        self.metrics["cv_mean"] = float(np.mean(fold_scores))
        self.metrics["cv_std"] = float(np.std(fold_scores))
        self.metrics["cv_folds"] = fold_scores
        self.log_metrics(self.metrics)
```

### Robust Cross-Validation
```python
from sklearn.model_selection import StratifiedKFold, GroupKFold, TimeSeriesSplit
import numpy as np

def get_cv_strategy(task_type: str, n_splits: int = 5):
    """Select CV strategy based on task type."""
    strategies = {
        "classification": StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42),
        "grouped": GroupKFold(n_splits=n_splits),
        "timeseries": TimeSeriesSplit(n_splits=n_splits),
    }
    return strategies.get(task_type, StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42))
```

### Ensemble Blending
```python
import numpy as np
from scipy.optimize import minimize

def optimize_ensemble_weights(predictions: list, true_labels, metric_fn):
    """Find optimal blending weights for ensemble."""
    n_models = len(predictions)
    
    def objective(weights):
        blended = sum(w * p for w, p in zip(weights, predictions))
        return -metric_fn(true_labels, blended)  # negative because we minimize
    
    constraints = {"type": "eq", "fun": lambda w: np.sum(w) - 1.0}
    bounds = [(0, 1)] * n_models
    initial = [1.0 / n_models] * n_models
    
    result = minimize(objective, initial, method="SLSQP", bounds=bounds, constraints=constraints)
    return result.x
```

---

## Platform-Specific Tips

### Kaggle
- Notebooks have 9-hour GPU / 12-hour CPU runtime limits
- Internet must be disabled for submissions in many competitions
- Use kaggle datasets to pre-upload large files
- Two submissions per day for most competitions — use them wisely
- Private leaderboard uses different data split — trust your CV

### Kaggle Environment
```python
import os
IS_KAGGLE = os.path.exists("/kaggle/input")
DATA_DIR = "/kaggle/input" if IS_KAGGLE else "./data"
OUTPUT_DIR = "/kaggle/working" if IS_KAGGLE else "./output"
```

### HuggingFace Competitions
- Use the datasets library for efficient data loading
- Trainer API for standardized training loops
- Push models to Hub for sharing and reproducibility
- Use accelerate for multi-GPU training
