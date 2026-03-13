# Platform & Language Guide

## Language Selection Matrix

Choose language FIRST based on competition type, not preference.

| Competition Type | Best Language | Why | Fallback |
|-----------------|--------------|-----|----------|
| Codeforces / ICPC / AtCoder | C++ | Fastest. 2-3x time limit advantage. STL. | Python (PyPy) |
| Kaggle / ML competitions | Python | sklearn, LightGBM, PyTorch ecosystem. | R (for niche stats) |
| Hackathon (web) | TypeScript/JS | React/Next.js fastest to ship UI. | Python (FastAPI) |
| Hackathon (AI/ML) | Python | Transformers, LangChain, Claude API. | TypeScript |
| CTF (pwn/rev) | Python + C | pwntools, IDA/Ghidra scripting. | Rust (for memory) |
| CTF (web) | Python | requests, BeautifulSoup, burp. | JS |
| Data engineering | Python or SQL | pandas, Spark, dbt. | Scala |
| Google Code Jam / Kick Start | Python or C++ | Python for readability, C++ for speed. | Java |
| LeetCode contests | Python | Fastest to type. Counter, heapq, bisect. | C++ |

### When to switch from Python to C++:
- TLE with N > 10^5 and O(N log N) Python solution
- Any O(N²) with N > 5000
- Heavy constant-factor operations (many dict lookups in inner loop)
- Need for policy-based data structures (order statistics tree)
- Interactive problems (Python I/O is slow)

### When Python wins over C++:
- String manipulation (Python strings are immutable but MUCH easier)
- Big integer arithmetic (native in Python, nightmare in C++)
- Prototyping speed (2-3x faster to write)
- ML/data science (no choice — ecosystem is Python)

---

## Platform Compute Limits

### Kaggle Notebooks
| Resource | Limit |
|----------|-------|
| GPU | 30 hrs/week (P100 or T4) |
| TPU | 20 hrs/week (v3-8) |
| CPU | No weekly limit |
| RAM | 16 GB (CPU), 13 GB (GPU) |
| Disk | 20 GB (+ datasets) |
| Session | 12 hrs max, 20 min idle timeout |
| Internet | ON: can install packages. OFF: required for competition submissions |
| Output | 20 GB max in /kaggle/working |

**Critical Kaggle rules:**
- Turn OFF internet before final submission run
- Pre-download all pip packages with internet ON, then install offline
- Use `%%time` to track cell execution — 9 hrs is practical max
- Save intermediate results to disk: `df.to_parquet('checkpoint.parquet')`

### Google Colab
| Resource | Free | Pro | Pro+ |
|----------|------|-----|------|
| GPU | T4 (limited hrs) | T4/V100 | A100 |
| RAM | 12.7 GB | 25.5 GB | 51 GB |
| Session | 12 hrs | 24 hrs | 24 hrs |
| Disk | 107 GB | 107 GB | 107 GB |
| Background | No | Yes | Yes |

### Common Competition Platforms — Time Limits
| Platform | C++ | Java | Python |
|----------|-----|------|--------|
| Codeforces | 1-3s | 2-4s | 3-5s |
| AtCoder | 2s | 4s | 5s |
| LeetCode | varies | varies | varies |
| HackerRank | 2-5s | 3-8s | 5-20s |
| SPOJ | 1-10s | varies | varies |
| Google (Jam/Kickstart) | 20-60s | 20-60s | 20-60s |

### Memory Limits (typical)
| Platform | Default |
|----------|---------|
| Codeforces | 256 MB |
| AtCoder | 1024 MB |
| LeetCode | Varies |
| Kaggle | 16 GB RAM |

---

## Runtime Budgets by N

How many operations fit in 1 second (approximate):

| Language | Operations/sec (simple) | Operations/sec (heavy) |
|----------|------------------------|----------------------|
| C++ | 10^8 - 10^9 | 10^7 - 10^8 |
| Java | 10^7 - 10^8 | 10^6 - 10^7 |
| Python | 10^6 - 10^7 | 10^5 - 10^6 |
| PyPy | 10^7 - 10^8 | 10^6 - 10^7 |

**Rule of thumb for Python:**
- N ≤ 10^4: anything goes
- N ≤ 10^5: O(N log N) is fine, O(N²) risky
- N ≤ 10^6: O(N) only, avoid nested loops
- N > 10^6: switch to C++ or use numpy vectorization

---

## Kaggle-Specific Tips

### GPU Memory Management
```python
import gc
import torch

# After each model training
del model
gc.collect()
torch.cuda.empty_cache()

# Check GPU memory
torch.cuda.memory_summary()
```

### Offline Package Installation
```python
# Step 1: With internet ON
!pip download lightgbm -d /kaggle/working/packages
# Step 2: Turn internet OFF, then:
!pip install --no-index --find-links=/kaggle/working/packages lightgbm
```

### Competition Submission Patterns
```python
# Save OOF predictions for ensemble later
np.save('oof_preds_lgbm.npy', oof_preds)
np.save('test_preds_lgbm.npy', test_preds)

# Always validate format before submission
sample_sub = pd.read_csv('/kaggle/input/competition/sample_submission.csv')
assert submission.shape == sample_sub.shape
assert list(submission.columns) == list(sample_sub.columns)
submission.to_csv('submission.csv', index=False)
```

---

## Hackathon Deployment Speed

### Fastest path to live demo:
1. **Vercel** — `npx create-next-app && vercel` (2 minutes)
2. **Railway** — Push to GitHub, auto-deploys (3 minutes)
3. **Streamlit Cloud** — `streamlit run app.py` → share URL (1 minute for ML demos)
4. **Replit** — Browser IDE + hosting (0 setup)
5. **Hugging Face Spaces** — Gradio/Streamlit for ML demos (2 minutes)

### Fastest API backend:
```python
# FastAPI — 10 lines to production API
from fastapi import FastAPI
app = FastAPI()

@app.get("/predict")
async def predict(input: str):
    return {"result": "..."}

# Run: uvicorn main:app --host 0.0.0.0 --port 8000
```

### Fastest database:
- **Supabase** — Postgres + auth + realtime in 30 seconds
- **SQLite** — Zero config, file-based, perfect for hackathons
- **Firebase** — Realtime + auth, good for mobile demos
