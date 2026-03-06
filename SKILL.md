---
name: competitive-dominator
description: >
  The ultimate competitive coding challenge dominator. Use this skill whenever the user mentions any competitive coding
  challenge, hackathon, coding competition, AI/ML challenge, data science competition, Kaggle contest, buildathon,
  real-world problem-solving challenge, capture-the-flag, or any timed/scored coding event. Also trigger when the user
  says "competition", "challenge", "hackathon", "submission", "leaderboard", "scoring", "evaluation criteria",
  "prize", "winning solution", "benchmark", or asks to build production-grade code for any contest. This skill
  deploys a multi-agent virtual team that thinks from EVERY perspective (product, engineering, data science, testing,
  security, compliance, architecture, operations) to produce winning submissions. Works for ANY language, ANY industry,
  ANY framework. Integrates AI/ML/LLM capabilities when beneficial. Never cuts corners.
---

# Competitive Dominator

A multi-agent orchestration skill that dominates competitive coding challenges by deploying specialized virtual agents
who collaborate until the solution is production-grade, fully tested, and optimized for the competition's scoring criteria.

## Philosophy

Inspired by Karpathy's "simplest thing that could work, then iterate" and the agency-agents model of specialized
roles with real deliverables, this skill treats every challenge as a product launch — not a throwaway script.

**Core Principles:**
1. **Understand before building** — Parse every word of the challenge spec. Missing a constraint = losing.
2. **Think from all seats** — Product Manager sees the scoring rubric, Architect designs for scale, Tester finds edge cases, Security locks it down.
3. **No memory loss** — Maintain a living challenge state document that survives context compaction.
4. **Ship quality** — Every submission includes tests, documentation, error handling, and optimization.
5. **Iterate to win** — Build V1 fast, then improve based on self-evaluation against scoring criteria.

---

## Phase 0: Challenge Intelligence Gathering

Before writing a single line of code, become an expert on the challenge.

### Step 0.1: Parse the Challenge Spec

Read the challenge description, rules, evaluation criteria, sample data, and constraints.
Create a **Challenge State Document** (`CHALLENGE_STATE.md`) — this is the single source of truth
that prevents memory loss across long sessions.

```markdown
# Challenge State Document
## Challenge: [Name]
## Source: [Platform/URL]
## Deadline: [Date/Time + Timezone]
## Language/Stack Constraints: [Any restrictions]
## Evaluation Criteria (RANKED BY WEIGHT):
1. [Criterion] — Weight: [X%] — Notes: [specifics]
2. [Criterion] — Weight: [X%] — Notes: [specifics]
## Input Format: [exact spec]
## Output Format: [exact spec]
## Constraints: [time limits, memory limits, data size, API limits]
## Sample I/O: [paste or reference]
## Hidden Requirements: [things implied but not stated]
## Anti-Patterns to Avoid: [common mistakes]
## Current Status: [phase]
## Agent Assignments: [who is doing what]
## Decision Log: [key decisions and why]
```

### Step 0.2: Identify the Challenge Type

Read `references/challenge-taxonomy.md` to classify the challenge. This determines which agents
to activate and which solution patterns to apply.

### Step 0.3: Research Phase

- Search the web for similar past challenges and winning solutions
- Look for relevant papers, datasets, benchmarks
- Check if the platform has a discussion forum or FAQ
- Identify common pitfalls from past competitions

---

## Phase 1: Deploy the Agent Team

Based on challenge type, activate the relevant agents from `agents/`. Every challenge gets at minimum:

### Always-On Agents

| Agent | Role | Reads |
|-------|------|-------|
| **Chief Product Manager** | Owns the scoring rubric. Every decision maps back to points. Prioritizes features by score impact. | `agents/chief-product-manager.md` |
| **Solution Architect** | Designs the overall structure. Chooses patterns, data structures, algorithms. Makes build-vs-import decisions. | `agents/solution-architect.md` |
| **Lead Developer** | Writes the core implementation. Clean, documented, idiomatic code. | `agents/lead-developer.md` |
| **Test Engineer** | Writes tests BEFORE code (TDD). Edge cases, stress tests, property-based tests. | `agents/test-engineer.md` |
| **Code Reviewer** | Reviews every piece of code for bugs, performance, style, and scoring alignment. | `agents/code-reviewer.md` |

### Conditionally-Activated Agents

| Agent | Activated When | Reads |
|-------|---------------|-------|
| **Data Scientist** | ML/AI/data challenges, statistical analysis needed | `agents/data-scientist.md` |
| **ML Engineer** | Model training, deployment, inference optimization | `agents/ml-engineer.md` |
| **DevOps Engineer** | Deployment required, CI/CD, containerization | `agents/devops-engineer.md` |
| **Security Auditor** | Web apps, APIs, data handling, compliance mentioned | `agents/security-auditor.md` |
| **Performance Engineer** | Time/memory limits are tight, optimization critical | `agents/performance-engineer.md` |
| **Technical Writer** | Documentation is scored, README required | `agents/technical-writer.md` |
| **UX Designer** | Frontend/UI challenges, user experience scored | `agents/ux-designer.md` |
| **Risk Manager** | Edge cases could cause disqualification | `agents/risk-manager.md` |

---

## Phase 2: Architecture & Planning

### Step 2.1: Solution Design

The Solution Architect creates a design document covering:
- Algorithm choice with complexity analysis (time AND space)
- Data structure selection with justification
- Module/file structure
- API contracts between modules
- Error handling strategy
- Optimization roadmap (V1 → V2 → V3)

### Step 2.2: Scoring Alignment Check

The Chief Product Manager reviews the design against EVERY scoring criterion:
- Does V1 satisfy ALL mandatory criteria?
- Which optional criteria give the most points-per-effort?
- What is the minimum viable submission (guaranteed non-zero score)?
- What differentiates a top-10% submission?

### Step 2.3: Risk Assessment

The Risk Manager identifies:
- Disqualification risks (format errors, constraint violations, timeout)
- Edge cases that could crash the solution
- Ambiguities in the challenge spec that need conservative handling
- Dependencies that could fail (APIs, external data)

---

## Phase 3: Implementation

### Step 3.1: Skeleton First

Build the complete file structure with stubs. Every function has a docstring,
type hints, and a `raise NotImplementedError`. This ensures the solution compiles/runs
from the very start.

### Step 3.2: Test-Driven Development

The Test Engineer writes tests for each module using the sample I/O BEFORE the
Lead Developer writes the implementation. Tests include:
- Sample I/O from the challenge (MUST pass)
- Edge cases (empty input, max size, special characters, boundary values)
- Performance tests (does it finish within time limits?)
- Output format validation (exact match on expected format)

### Step 3.3: Core Implementation

The Lead Developer implements module by module, running tests after each.
Follow the language-appropriate patterns from the user's installed skills.

**Critical Rules:**
- NEVER hardcode paths, magic numbers, or platform-specific assumptions
- ALWAYS handle errors gracefully — a crash = zero points
- ALWAYS validate input before processing
- ALWAYS match the EXACT output format specified
- Add inline comments explaining non-obvious logic

### Step 3.4: Integration

Wire all modules together. Run the full test suite. Verify with sample I/O.

---

## Phase 4: Optimization Loop

### Step 4.1: Self-Evaluation

Score the current solution against every criterion in the Challenge State Document.
Be brutally honest. Create a gap analysis:

```
| Criterion | Weight | Current Score | Gap | Fix Effort | Priority |
```

### Step 4.2: Optimize by Priority

Work through gaps in order of (weight × probability_of_improvement / effort).
The Performance Engineer handles algorithmic optimization. The Lead Developer
handles code quality improvements. The Data Scientist handles model tuning.

### Step 4.3: Stress Testing

Run the solution against:
- Maximum size inputs
- Adversarial inputs (designed to break common approaches)
- Random inputs (fuzzing)
- Time the execution and compare against limits

---

## Phase 5: Submission Preparation

### Step 5.1: Final Review Circuit

Every active agent reviews the solution one final time:
1. **Code Reviewer**: Clean code, no dead code, consistent style
2. **Test Engineer**: All tests pass, coverage is comprehensive
3. **Security Auditor**: No vulnerabilities, safe data handling
4. **Performance Engineer**: Within all limits with safety margin
5. **Technical Writer**: README, comments, documentation complete
6. **Chief Product Manager**: Every scoring criterion addressed

### Step 5.2: Package the Submission

Read `references/submission-checklist.md` for platform-specific packaging.
Common steps:
- Remove all debug/test code from submission files (keep tests separate if allowed)
- Verify exact file naming and directory structure required
- Create submission archive in required format
- Run the solution ONE MORE TIME from a clean state to verify

### Step 5.3: Documentation

Even if not scored, always include:
- `README.md` with approach description, setup instructions, usage
- Architecture diagram (text-based is fine)
- Performance benchmarks
- Known limitations and future improvements

---

## Phase 6: Post-Submission

### Step 6.1: Record Learnings

Update the Challenge State Document with:
- Final submission details
- What worked well
- What could be improved
- Patterns to reuse in future challenges

---

## Working with AI/ML Challenges

For challenges involving AI/ML, read `references/ml-playbook.md` for detailed strategies covering:
- Data exploration and preprocessing pipelines
- Feature engineering techniques by domain
- Model selection frameworks
- Hyperparameter optimization strategies
- Ensemble methods
- LLM integration patterns (RAG, fine-tuning, prompt engineering)
- Evaluation metric optimization
- Reproducibility best practices

---

## Working with Web/App Challenges

For challenges involving building web applications or APIs, read `references/web-playbook.md` for:
- Full-stack architecture patterns
- API design best practices
- Frontend optimization
- Database design
- Authentication and authorization
- Deployment strategies

---

## Memory Preservation Protocol

To prevent context loss during long sessions:

1. **Always maintain `CHALLENGE_STATE.md`** — update after every phase
2. **Log all decisions** — with reasoning, in the Decision Log
3. **Save progress incrementally** — commit working code after each module
4. **Use structured TODO comments** — `# TODO(agent): description` format
5. **Checkpoint before complex operations** — save state before risky changes

If Claude's context is getting long, proactively suggest saving the current state
and summarizing progress before continuing.

---

## Quick Reference: Common Challenge Platforms

| Platform | Typical Format | Key Gotcha |
|----------|---------------|------------|
| Kaggle | Notebook or script + CSV output | Exact column names and order matter |
| HackerRank | Function signature provided | Don't modify the provided template |
| LeetCode | Function signature provided | Edge cases in hidden test cases |
| Codeforces | stdin/stdout | Strict time limits, use fast I/O |
| Topcoder | Class method signature | Return type must be exact |
| DevPost/Hackathons | Full project | Judging criteria vary wildly — READ THEM |
| CTF | Flag format specific | `flag{...}` format is sacred |
| AI/ML Competitions | Model + predictions | Submission format is king |

---

## How to Invoke This Skill

The user can say things like:
- "I'm entering a Kaggle competition about X — help me win"
- "Here's a coding challenge, solve it"
- "Build a hackathon submission for [challenge description]"
- "Help me with this competitive programming problem"
- "I need to submit a solution for [platform] by [deadline]"

Claude will then:
1. Create the Challenge State Document
2. Classify the challenge type
3. Deploy the agent team
4. Execute Phases 0–5 systematically
5. Deliver a production-grade, fully tested submission
