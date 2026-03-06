# Challenge Taxonomy

Classify every challenge into one or more of these categories to determine strategy, agents, and tools.

## Category 1: Algorithmic / Competitive Programming

**Platforms:** Codeforces, LeetCode, HackerRank, AtCoder, USACO, ICPC, Google Code Jam, Meta Hacker Cup
**Characteristics:** Strict time/memory limits, hidden test cases, exact output format, single-file solutions
**Key Success Factors:** Algorithm selection, time complexity analysis, edge case handling, fast I/O
**Primary Agents:** Solution Architect, Lead Developer, Test Engineer, Performance Engineer
**Languages:** C++, Python, Java, Rust (prefer C++ for speed-critical)

### Sub-types:
- **Graph Problems** — BFS/DFS, shortest paths, MST, network flow, topological sort
- **Dynamic Programming** — Memoization, tabulation, bitmask DP, digit DP, tree DP
- **Greedy** — Interval scheduling, Huffman, activity selection
- **Data Structures** — Segment trees, BITs, tries, union-find, balanced BSTs
- **Math/Number Theory** — Primes, modular arithmetic, combinatorics, geometry
- **String** — KMP, Z-algorithm, suffix arrays, Aho-Corasick, hashing
- **Simulation / Ad-hoc** — Follow the spec exactly, careful implementation

### Strategy:
1. Identify the problem type from constraints (N ≤ 10^6 suggests O(N log N))
2. Write brute force first, verify with samples, then optimize
3. Always handle edge cases: N=0, N=1, negative numbers, overflow
4. Use fast I/O in C++ (`ios_base::sync_with_stdio(false); cin.tie(NULL)`)

---

## Category 2: Data Science / ML Competitions

**Platforms:** Kaggle, DrivenData, Zindi, AIcrowd, Analytics Vidhya, ML contests at conferences
**Characteristics:** Scored on a metric (RMSE, AUC, F1, etc.), public/private leaderboard split
**Key Success Factors:** Feature engineering, model selection, ensembling, avoiding overfitting
**Primary Agents:** Data Scientist, ML Engineer, Lead Developer, Test Engineer
**Languages:** Python (dominant), R (rare), Julia (niche)

### Sub-types:
- **Tabular** — Feature engineering is king, gradient boosting (XGBoost/LightGBM/CatBoost) dominates
- **Computer Vision** — Transfer learning, data augmentation, CNNs, Vision Transformers
- **NLP** — Transformer fine-tuning, prompt engineering, text preprocessing
- **Time Series** — Lag features, rolling stats, ARIMA, Prophet, temporal validation
- **Reinforcement Learning** — Environment understanding, reward shaping, policy optimization
- **Generative** — GANs, diffusion models, quality metrics
- **Recommendation** — Collaborative filtering, content-based, hybrid approaches

### Strategy:
1. EDA first — understand distributions, missing values, target balance
2. Create a robust cross-validation scheme matching the competition metric
3. Start simple (logistic regression / LightGBM), establish baseline
4. Feature engineering is usually worth more than model complexity
5. Ensemble top models for final submission
6. Trust CV over public leaderboard (avoid leaderboard overfitting)

---

## Category 3: Hackathons / Build Challenges

**Platforms:** DevPost, MLH, company-sponsored hackathons, buildathons
**Characteristics:** Build a working product, judged on multiple criteria (innovation, execution, impact, presentation)
**Key Success Factors:** Idea, demo quality, technical execution, pitch/documentation
**Primary Agents:** ALL agents activated — this is a full product build
**Languages:** Whatever best fits the problem

### Sub-types:
- **API/Backend** — Build an API or service
- **Full-Stack Web** — Complete web application
- **Mobile** — iOS/Android/cross-platform app
- **AI-Powered** — LLM/ML integrated application
- **Hardware/IoT** — Physical computing (rare in pure coding challenges)
- **Data Visualization** — Dashboard, interactive storytelling
- **Open Innovation** — Solve a real-world problem with any approach

### Strategy:
1. UNDERSTAND THE JUDGING CRITERIA — allocate effort proportionally
2. Build the most impressive demo possible in the time available
3. Use existing libraries/APIs/services aggressively — don't reinvent wheels
4. The pitch/README is as important as the code
5. Show business impact and real-world applicability
6. Deploy it live if at all possible — judges love clicking a URL

---

## Category 4: Capture The Flag (CTF)

**Platforms:** CTFtime, PicoCTF, HackTheBox, TryHackMe
**Characteristics:** Find hidden flags, security/crypto/forensics focused
**Key Success Factors:** Breadth of security knowledge, tooling, lateral thinking
**Primary Agents:** Security Auditor, Lead Developer, Risk Manager
**Languages:** Python (scripting), C (binary exploitation), various

### Sub-types:
- **Web** — XSS, SQLi, SSRF, authentication bypass
- **Crypto** — Classical and modern cryptanalysis
- **Reverse Engineering** — Binary analysis, decompilation
- **Forensics** — File carving, memory analysis, network capture
- **Pwn** — Buffer overflows, ROP chains, heap exploitation
- **OSINT** — Open-source intelligence gathering

---

## Category 5: Real-World / Industry Challenges

**Platforms:** Company-hosted challenges, government RFPs, innovation contests
**Characteristics:** Business problem framing, often multi-disciplinary, may require domain expertise
**Key Success Factors:** Understanding the domain, practical feasibility, scalability, presentation
**Primary Agents:** All agents, with emphasis on CPM, Architect, Technical Writer
**Languages:** Varies by domain

### Strategy:
1. Deeply understand the industry domain and stakeholders
2. Solve the BUSINESS problem, not just the technical one
3. Consider deployment, maintenance, and operational aspects
4. Document assumptions, limitations, and next steps
5. Show cost-benefit analysis when applicable
6. Address compliance, privacy, and ethical considerations

---

## Category 6: LLM / AI Agent Challenges

**Platforms:** Various, increasingly common
**Characteristics:** Build with AI/LLM capabilities, prompt engineering, agent workflows
**Key Success Factors:** Prompt design, RAG implementation, evaluation, cost optimization
**Primary Agents:** ML Engineer, Solution Architect, Lead Developer, Test Engineer
**Languages:** Python, TypeScript

### Sub-types:
- **Prompt Engineering** — Optimize prompts for specific tasks
- **RAG Systems** — Retrieval-augmented generation pipelines
- **Agent Workflows** — Multi-step autonomous agents
- **Fine-Tuning** — Adapt models to specific domains
- **Evaluation** — Build evaluation frameworks for AI systems

### Strategy:
1. Start with the best model available, optimize later
2. Use structured outputs (JSON mode) for reliable parsing
3. Implement robust error handling for API failures
4. Build evaluation metrics specific to the task
5. Consider cost per inference in the solution design
6. Use caching and batching where possible
