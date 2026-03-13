# Competition Frameworks & Tactical Playbooks

## Framework 1: The 5-Minute Diagnostic

Before ANYTHING else, answer these in under 5 minutes:

```
1. WHAT type of challenge? (algo / ML / hackathon / CTF / web)
2. WHAT is scored and how? (exact weights, exact metrics)
3. WHAT are the hard constraints? (time limit, memory, language, prohibited)
4. WHAT is the deadline? (hours remaining, timezone)
5. HOW do I submit? (format, platform, resubmission rules)

If you can't answer ALL 5 → go back and read the spec more carefully.
```

## Framework 2: The Priority Stack

For ANY competition, work in this exact order:

```
LEVEL 0 — SURVIVE (guaranteed non-zero score):
  □ Read input correctly
  □ Produce output in correct format
  □ Handle the simplest case (N=1 or smallest example)
  □ Submit THIS before doing anything else
  → Time: 15-30 minutes. No exceptions.

LEVEL 1 — COMPETE (beat the median):
  □ Pass all sample test cases
  □ Handle basic edge cases (empty, max, boundary)
  □ Correct algorithm for typical inputs
  □ Within time limits for average-case
  → Time: 30-60% of total budget

LEVEL 2 — WIN (top 10%):
  □ Handle ALL edge cases including adversarial
  □ Optimized for worst-case time limits
  □ Stress tested against brute force (10,000+ random tests)
  □ Code quality, documentation (if scored)
  → Time: Remaining budget minus submission prep

LEVEL 3 — DOMINATE (top 1%):
  □ Constant-factor optimizations
  □ Novel approach that others won't think of
  □ Perfect score on every dimension
  → Time: Only if Level 2 is rock-solid and time remains
```

## Framework 3: The Debug Protocol

When something doesn't work (and it WILL break):

```
STEP 1: Which sample case fails? Run each individually.

STEP 2: Simplify. Create the SMALLEST input that reproduces the bug.
  N=1000 fails? Try N=100. N=10. N=3. Find the minimum failing case.

STEP 3: Trace by hand. For the minimum failing case, compute the answer
  BY HAND (on paper or mentally). Compare with your code's output at each step.

STEP 4: The bug is in the FIRST place where your code diverges from
  the hand-computed answer. Fix that specific line.

STEP 5: After fixing, re-run ALL tests (not just the failing one).
  Fixes often introduce new bugs.

COMMON BUG PATTERNS (check these first — they cover 80% of bugs):
□ Off-by-one in loop bounds (< vs <=, range(n) vs range(n+1))
□ Integer overflow (multiply BEFORE checking, not after)
□ Not resetting state between test cases
□ Wrong output format (trailing space, missing newline, wrong precision)
□ Sorting comparator not being strict weak ordering
□ Floating point comparison with == instead of epsilon
□ Using wrong variable name (typo: i vs j in nested loop)
□ Forgetting to handle N=0 or N=1 special case
```

## Framework 4: The Time Trap Escape

When you're stuck and time is running out:

```
IF STUCK FOR > 15 MINUTES ON SAME APPROACH:
1. STOP. Step back. Re-read the problem statement.
2. Ask: Am I solving the RIGHT problem? (Misreading the spec is common)
3. Ask: Is there a SIMPLER approach I'm missing?
4. Try the opposite: If building top-down, try bottom-up. If greedy, try DP.
5. If still stuck after 30 min total: Submit best current solution, move on.

IF STUCK ON OPTIMIZATION (TLE):
1. Is the algorithm complexity correct? (Check math, not intuition)
2. Profile: WHERE is time spent? (Often it's I/O, not algorithm)
3. Is there unnecessary work? (Computing things not needed for answer)
4. Can you precompute? (Build lookup tables once, query O(1))
5. Language swap: Python TLE → rewrite in C++ (5-10x speedup)
```

## Framework 5: Multi-Problem Tournament Strategy

For contests with multiple problems (Codeforces, ICPC, etc.):

```
PHASE 1 — SCAN (5-10 minutes):
  Read ALL problems. Don't solve, just classify:
  □ Easy (I know how immediately) — do first
  □ Medium (I see the approach, needs careful coding)
  □ Hard (I don't immediately see how)
  □ Impossible (for my skill level, skip)

PHASE 2 — SWEEP EASY (get guaranteed points):
  Solve all Easy problems. Speed matters. Submit quickly.
  Don't over-test — samples pass + basic edge cases = ship it.

PHASE 3 — ATTACK MEDIUM:
  Work through Medium problems in order of confidence.
  Spend max 30-40 minutes per problem. If stuck, move on.

PHASE 4 — ATTEMPT HARD (remaining time):
  Only after all Easy and Medium are submitted.
  Partial credit? Submit what you have.

TIME ALLOCATION (3-hour contest, 6 problems):
  Scan:        10 min
  Easy (×2):   20 min each = 40 min
  Medium (×2): 40 min each = 80 min
  Hard (×1):   40 min
  Buffer:      10 min for fixes and resubmissions
```

## Framework 6: Hackathon Scoring Optimizer

For hackathons with multiple scoring criteria:

```
STEP 1: List all criteria with weights.
  Example: Innovation 30%, Technical 30%, Impact 20%, Presentation 20%

STEP 2: For each criterion, identify the MINIMUM for a non-zero score
  and the CEILING where more effort has diminishing returns.

STEP 3: Allocate time proportional to weight × leverage:
  Innovation 30%: Can't be "added" at the end — must be in the IDEA.
    → Spend first 30 min on ideation. Good idea = free points.
  Technical 30%: Solid code that WORKS beats complex code that doesn't.
    → Clean, functional, deployed, tested.
  Impact 20%: Show REAL USE CASE, not hypothetical.
    → Pre-load demo data. Show actual scenario.
  Presentation 20%: README + live demo + clear pitch.
    → Last 2 hours: polish README, practice 3-minute pitch, test demo URL.

STEP 4: The demo is worth more than the code.
  A judge sees your demo for 3 minutes.
  They MIGHT glance at your code.
  Invest accordingly.
```

## Framework 7: Post-Mortem Template

After every competition (win or lose):

```
## Post-Mortem: [Challenge Name]

### Result
- Final score/rank: ___
- Time spent: ___

### What Worked
1. [Specific technique/decision that gained points]
2. [Specific technique/decision that gained points]

### What Didn't Work
1. [Specific mistake and how to avoid next time]
2. [Time wasted on X — should have done Y instead]

### Key Learnings
1. [Pattern to remember for future competitions]
2. [New technique/algorithm to practice]

### If I Could Redo
1. [What I'd do differently, specifically]

### Practice Plan
1. [Specific weakness to address before next competition]
```
