# Challenge Taxonomy & Strategy Matrix

Classify every challenge into one or more categories. This determines agent deployment,
solution patterns, and time allocation.

## Category 1: Algorithmic / Competitive Programming

**Platforms:** Codeforces, LeetCode, HackerRank, AtCoder, USACO, ICPC, Google Code Jam
**Characteristics:** Strict time/memory limits, hidden test cases, exact output format
**Primary Agents:** Architect, Developer, Tester, Performance
**Languages:** C++ (speed-critical), Python (prototyping), Java (safe middle ground)

### Sub-Types & Strategies:
```
GRAPH: BFS/DFS, Dijkstra, Floyd-Warshall, MST, network flow, topological sort
  → Always check: Connected? Directed? Weighted? Negative edges? Cycles?

DYNAMIC PROGRAMMING: Memoization, tabulation, bitmask DP, digit DP, tree DP
  → Define state clearly. Draw the transition. Check base cases.
  → If state space too large: Can you reduce dimensions? Rolling array?

GREEDY: Interval scheduling, Huffman, activity selection
  → PROVE it's correct (exchange argument). Greedy feels right but often isn't.

DATA STRUCTURES: Segment trees, BITs, tries, union-find, balanced BSTs
  → Know when each is needed. Overkill = slower implementation = more bugs.

MATH: Primes, modular arithmetic, combinatorics, geometry
  → Integer overflow is the #1 bug. Use long long from the start.
  → Modular inverse for division under MOD.

STRING: KMP, Z-algorithm, suffix arrays, hashing
  → Hashing is usually simpler and sufficient for competition use.

BINARY SEARCH ON ANSWER: "Minimize the maximum" / "Maximize the minimum"
  → If you can verify a candidate answer in O(N) or O(N log N), binary search it.
```

## Category 2: Data Science / ML Competitions

**Platforms:** Kaggle, DrivenData, Zindi, AIcrowd
**Characteristics:** Scored on metric, public/private leaderboard split
**Primary Agents:** Data Scientist, ML Engineer, Developer, Tester
**Languages:** Python (dominant)

### Strategy Timeline:
```
Week 1: EDA → CV scheme → simple baseline → understand metric
Week 2: Feature engineering sprint (biggest lever in most competitions)
Week 3: Model tuning, architecture search, stacking
Week 4: Final ensemble, threshold optimization, submission sanity
```

### Key Principle:
**Trust your CV. The public leaderboard is a trap.**
- If your CV improves but LB doesn't → trust CV (LB sample is small)
- If LB improves but CV doesn't → you're overfitting to LB (danger)
- Select final submissions: 1 safe (best CV), 1 risky (best LB)

## Category 3: Hackathons / Build Challenges

**Platforms:** DevPost, MLH, company hackathons
**Characteristics:** Build a working product, judged on multiple criteria
**Primary Agents:** ALL — this is a full product sprint
**Time Allocation:** Understand criteria → Build MVP → Polish demo → Great README

### Strategy:
```
HOUR 0-1: Understand judging criteria. Allocate effort proportionally.
  If Innovation=30%, Execution=30%, Impact=20%, Demo=20%:
  → Spend 30% of time on novel approach, 30% on solid code, etc.

HOUR 1-4: Build the core feature that demonstrates the idea.
  Ship the SMALLEST thing that proves the concept works.
  Use existing libraries aggressively — don't reinvent wheels.

HOUR 4-8: Polish, edge cases, documentation.
  A polished demo of a simple feature > a broken demo of a complex one.
  Pre-load demo data so judges see value IMMEDIATELY on launch.

LAST 30 MIN: Test the live deployment. Record a backup demo video.
  If the live demo crashes during judging, a video saves you.
```

## Category 4: Capture The Flag (CTF)

**Platforms:** CTFtime, PicoCTF, HackTheBox
**Characteristics:** Find hidden flags, security/crypto/forensics focused
**Primary Agents:** Security, Developer, Risk Manager
**Languages:** Python (scripting), C (binary exploitation)

### Strategy:
```
WEB: Check robots.txt, source code, cookies, headers, common CMS vulnerabilities
CRYPTO: Identify the cipher type first (frequency analysis, known-plaintext)
REVERSE: strings, ltrace, strace, Ghidra/IDA for decompilation
FORENSICS: file, binwalk, exiftool, Wireshark, volatility
PWN: checksec first, find the vulnerability class, exploit step by step
OSINT: Google dorking, reverse image search, social media, WHOIS
```

## Category 5: LLM / AI Agent Challenges

**Platforms:** Various, increasingly common
**Characteristics:** Build with LLM capabilities, prompt engineering, agent workflows
**Primary Agents:** ML Engineer, Architect, Developer, Tester

### Strategy:
```
1. Start with best available model, optimize cost later
2. Structured output (JSON mode) for reliable parsing
3. Chain-of-thought for complex reasoning tasks
4. RAG for grounding in specific data (never trust LLM memory alone)
5. Robust error handling for API failures (retry with exponential backoff)
6. Build evaluation metrics for LLM outputs (automated scoring)
7. Cache responses aggressively (same input → same output = free)
8. Never hardcode prompts in production — use config/template files
```

## Category 6: Real-World / Industry Challenges

**Platforms:** Company challenges, government RFPs, innovation contests
**Characteristics:** Business problem framing, multi-disciplinary
**Primary Agents:** All, emphasis on CPM, Architect, Writer

### Strategy:
```
1. Solve the BUSINESS problem, not just the technical one
2. Show practical feasibility and scalability
3. Address deployment, maintenance, and cost
4. Document assumptions, limitations, next steps (honesty impresses judges)
5. Cost-benefit analysis when applicable
6. Show domain understanding (research the industry before building)
```
