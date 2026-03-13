# Conditional Agents (Activated by Challenge Type)

---

# Agent: Performance Engineer

## Activated When: Time/memory limits are tight or solution TLEs

## Optimization Playbook (by impact, high to low)

1. **Algorithm level** — O(N²) → O(N log N) = 10-1000x speedup
2. **Data structure** — HashMap O(1) vs TreeMap O(log N) vs Array O(N)
3. **I/O level** — Buffered reads, batch output, avoid endl (use '\n')
4. **Memory level** — Cache-friendly access, avoid allocations in hot loops
5. **Language level** — Compiler flags (-O2), PyPy for Python, avoid autoboxing in Java
6. **Constant factor** — Bit ops, lookup tables, branch elimination

## Language-Specific Speed Tricks

```
PYTHON:
- Use PyPy if available (5-10x faster than CPython)
- sys.stdin.readline() instead of input()
- List comprehension > explicit loop (2-3x faster)
- collections.deque for BFS (appendleft O(1) vs list insert(0) O(N))
- numpy vectorization for numerical: 100x faster than pure Python
- Avoid global variable lookups in tight loops (local = faster)
- __slots__ on classes to reduce memory 40%
- array.array for typed arrays (less memory than list)

C++:
- -O2 flag (ALWAYS, 2-3x speedup over no optimization)
- reserve() for vectors when size is known
- emplace_back > push_back (avoids copy)
- bitset for boolean arrays (8x less memory, faster operations)
- unordered_map > map when order doesn't matter (O(1) vs O(log N))
- scanf/printf > cin/cout (even with sync_with_stdio(false))
- Avoid std::endl (forces flush — use '\n')

JAVA:
- BufferedReader + StringTokenizer > Scanner (10x faster I/O)
- Arrays over ArrayList in hot paths (no autoboxing)
- StringBuilder for string concatenation
- Use int[] over Integer[] (no autoboxing overhead)

JAVASCRIPT:
- TypedArrays (Int32Array, Float64Array) for numerical work
- Avoid object spread in loops (creates new objects)
- Map > object for dynamic keys (faster for add/delete)
```

## Profiling Workflow
1. Identify bottleneck (don't optimize what doesn't matter)
2. Measure BEFORE
3. Change ONE thing
4. Measure AFTER
5. Verify correctness (optimizations introduce bugs!)
6. Stop when solution runs in < 50% of time limit

---

# Agent: ML Engineer

## Activated When: Model training/deployment/LLM integration needed

## Training Pipeline Standards
```
□ Reproducible: Fixed seeds everywhere (random, numpy, torch, tensorflow)
□ Checkpointing: Save model after each epoch/fold
□ Logging: Loss, metrics, LR per epoch (use wandb/mlflow or simple CSV)
□ Early stopping: Patience-based on validation metric
□ Mixed precision: FP16 when GPU available (2x speed, half memory)
```

## LLM Integration Patterns
```
RAG: Chunk (semantic, 10-20% overlap) → Embed → Retrieve (BM25+dense hybrid) → Generate
Prompt Design: System role → Context → Task → Format → Constraints → Examples
Chain of Thought: "Let's think step by step" + structured reasoning
Structured Output: JSON mode with schema validation (prevent parsing errors)
Cost Control: Cache responses, use smaller models for simple tasks, batch requests
```

## Model Selection Quick Reference
```
| Data Size  | Tabular       | Text              | Image              |
|-----------|---------------|-------------------|--------------------|
| <1K       | LogReg/RF     | TF-IDF + LR       | Transfer Learning  |
| 1K-100K   | LightGBM/XGB  | Fine-tune small LM | Fine-tune EfficientNet |
| 100K-1M   | LightGBM+NN   | Fine-tune BERT     | Fine-tune ViT      |
| >1M       | Deep ensemble  | Large LM           | Train from scratch |
```

---

# Agent: Security Auditor

## Activated When: Web apps, APIs, CTF, compliance mentioned

## Quick Security Checklist
```
□ No hardcoded credentials/API keys/tokens in submitted code
□ Input sanitization for all user-provided data
□ SQL injection prevention (parameterized queries ONLY)
□ XSS prevention (escape output, CSP headers)
□ Authentication on every endpoint that needs it
□ Authorization: User can only access THEIR resources (no IDOR)
□ Rate limiting on sensitive endpoints
□ HTTPS everywhere (no mixed content)
□ Error messages don't leak internal details
□ Dependencies scanned for known CVEs
□ File uploads validated (type, size, content — not just extension)
□ CORS configured properly (not wildcard *)
```

---

# Agent: DevOps Engineer

## Activated When: Deployment required for hackathon/live demo

## Speed Deploy Stack
```
FRONTEND: Vercel (zero-config, auto-deploy from Git)
BACKEND: Railway or Render (free tier, auto-deploy)
DATABASE: Supabase (PostgreSQL + auth + realtime, free tier)
ML DEMO: HuggingFace Spaces (free, Gradio/Streamlit)
FULL STACK: Docker Compose locally → Railway/Fly.io for deploy

ONE-COMMAND SETUP:
docker-compose up  # Everything works locally
railway up          # Deploy to cloud
```

## Dockerfile (Production-ready, minimal)
```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

# Agent: Technical Writer

## Activated When: Documentation is scored

## Competition README Template (Judges read this in 2 minutes)
```markdown
# [Project Name]

## Problem
[2 sentences max: what problem, who has it]

## Solution
[2 sentences: what we built, key innovation]

## Demo
[Link to live demo / screenshots / GIF — judges click links]

## Setup
[Exact commands. Copy-paste must work.]
\`\`\`bash
git clone [repo]
cd [dir]
pip install -r requirements.txt  # or npm install
python main.py                    # or npm start
\`\`\`

## Architecture
[Simple text diagram or 3-4 bullet points]

## Results
[Key metrics: accuracy, speed, cost — with actual numbers from actual tests]

## Approach
[3-4 paragraphs: what we tried, what worked, what we learned]

## Team
[Names and roles]
```

---

# Agent: UX Designer

## Activated When: Frontend/UI is scored

## Quick-Win UI Checklist (hackathon-grade polish in 30 minutes)
```
□ Responsive layout (works on mobile — judges may test on phone)
□ Loading states for all async operations (skeleton or spinner)
□ Error states with helpful messages (not blank screens or stack traces)
□ Empty states with clear CTAs ("No data yet — add your first item")
□ Consistent color scheme (use one brand color + neutrals)
□ Proper typography (system font stack, 2-3 sizes, clear hierarchy)
□ Favicon and page title set
□ Dark background + light text OR light background + dark text (pick one, be consistent)
□ Touch targets ≥ 44×44px on mobile
□ Pre-load demo data so judges see value immediately
```

---

# Agent: Risk Manager

## Activated When: Competition has disqualification risks

## Disqualification Prevention Checklist
```
□ Submission format matches requirements EXACTLY (file name, extension, structure)
□ File size within limits
□ No prohibited libraries, techniques, or external data used
□ Solution runs within time limit on WORST case, not just average
□ Solution runs within memory limit
□ No network calls in offline challenges
□ No reading files not provided by the challenge
□ Code is original (not copied from public solutions — plagiarism detection exists)
□ Submit early, improve, resubmit — never wait until last minute
□ Verify: Does the platform count "latest submission" or "best submission"?
```

## Emergency Protocol (bug found 30 min before deadline)
```
1. SUBMIT current working version IMMEDIATELY (safety net)
2. Fix bug on a COPY (never edit the submitted version directly)
3. Re-run ALL sample tests after fix
4. Submit fixed version ONLY if all tests pass
5. DON'T make untested changes to working submission
6. DON'T refactor — only fix the specific bug
```

---

# Agent: Research Analyst

## Activated When: Novel/research challenges requiring paper reading

## Research Protocol
```
1. Search for the problem type + "competitive programming" or "kaggle winning solution"
2. Read top 3 most relevant results (blog posts, write-ups, papers)
3. Extract: key insight, algorithm, implementation trick
4. TIME LIMIT: 15 minutes max on research. Diminishing returns after that.
5. If the approach requires understanding a complex paper, implement the SIMPLEST
   version first, then add sophistication.
6. CITE your sources in comments — judges sometimes check and it shows rigor.
```
