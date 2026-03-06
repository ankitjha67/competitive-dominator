# 🏆 Competitive Dominator

> **A Claude Skill that deploys a multi-agent virtual team to dominate competitive coding challenges.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Claude Code](https://img.shields.io/badge/Claude-Code%20Skill-blueviolet)](https://docs.anthropic.com)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://makeapullrequest.com)

---

## What Is This?

A production-grade **Claude Skill** that transforms how you approach competitive coding challenges, hackathons, Kaggle competitions, and any scored coding event. Instead of writing code directly, it deploys a **virtual team of specialized agents** — each thinking from a different perspective — to produce winning submissions.

**Works for:** Any language, any industry, any platform, any challenge type.

---

## 🧠 How It Works

When you tell Claude about a challenge, the skill kicks off a **6-phase pipeline**:

```
Phase 0: Challenge Intelligence    → Parse rules, scoring, constraints
Phase 1: Deploy Agent Team         → Activate relevant specialists
Phase 2: Architecture & Planning   → Design before code
Phase 3: Implementation            → TDD, clean code, tests first
Phase 4: Optimization Loop         → Self-evaluate, close scoring gaps
Phase 5: Submission Preparation    → Checklist-verified, format-perfect
```

A **Challenge State Document** (`CHALLENGE_STATE.md`) is maintained throughout to prevent memory loss during long sessions.

---

## 👥 The Agent Team

### Always-On Agents
| Agent | Thinks Like |
|-------|------------|
| 🎯 **Chief Product Manager** | Scoring rubric owner. Every decision maps to points. |
| 🏗️ **Solution Architect** | Algorithm selection, complexity analysis, design docs. |
| 💻 **Lead Developer** | Clean, idiomatic, documented implementation. |
| 🧪 **Test Engineer** | TDD, edge cases, fuzzing, stress tests. |
| 🔍 **Code Reviewer** | Bug patterns, performance, scoring alignment. |

### Activated When Needed
| Agent | Triggered By |
|-------|-------------|
| 📊 **Data Scientist** | ML/AI/data challenges |
| 🤖 **ML Engineer** | Model training, LLM integration, deployment |
| 🚀 **DevOps Engineer** | Deployment, CI/CD, containerization |
| 🔒 **Security Auditor** | Web apps, APIs, compliance |
| ⚡ **Performance Engineer** | Tight time/memory limits |
| 📝 **Technical Writer** | Documentation is scored |
| 🎨 **UX Designer** | Frontend/UI challenges |
| ⚠️ **Risk Manager** | Disqualification prevention |

---

## 📁 Repository Structure

```
competitive-dominator/
├── SKILL.md                              # Main skill (Claude reads this first)
├── INSTALL.md                            # Installation guide (5 methods)
├── README.md                             # This file
├── LICENSE                               # MIT License
├── .gitignore
│
├── agents/                               # Agent role definitions
│   ├── chief-product-manager.md          # Scoring & prioritization
│   ├── solution-architect.md             # Design & algorithms
│   ├── lead-developer.md                 # Implementation standards
│   ├── test-engineer.md                  # Testing & TDD
│   ├── code-reviewer.md                  # Quality gates
│   ├── data-scientist.md                 # ML/Data strategies
│   ├── ml-engineer.md                    # ML pipelines & LLM integration
│   └── conditional-agents.md             # Performance, Security, DevOps, etc.
│
├── references/                           # Deep playbooks (loaded on demand)
│   ├── challenge-taxonomy.md             # 6 challenge categories & strategies
│   ├── ml-playbook.md                    # ML competition winning framework
│   ├── web-playbook.md                   # Hackathon speed architecture
│   └── submission-checklist.md           # Platform-specific verification
│
└── scripts/                              # Zero-dependency Python tools
    ├── challenge_state.py                # State document manager
    └── self_eval.py                      # Gap analysis scoring engine
```

### Why This Structure?

The skill uses **progressive disclosure** — Claude reads only what's needed:

1. **Level 1:** `SKILL.md` (~200 lines of instructions) — always loaded
2. **Level 2:** Relevant `agents/*.md` — loaded based on challenge type
3. **Level 3:** `references/*.md` — loaded only for specific challenge categories
4. **Level 4:** `scripts/*.py` — executed when needed for state tracking

This keeps Claude's context lean while having deep expertise available on demand.

---

## 🚀 Quick Start

### For Claude Code (Recommended)

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/competitive-dominator.git

# Install as a Claude Code skill
mkdir -p ~/.claude/skills/user/competitive-dominator
cp -r competitive-dominator/* ~/.claude/skills/user/competitive-dominator/

# Start using it
cd your-challenge-directory
claude
# Say: "I'm entering [challenge name]. Help me win."
```

### For Claude.ai (Web/Mobile)

1. Download the repo as a ZIP
2. Upload the files in your chat session
3. Tell Claude: *"Read the SKILL.md I uploaded and use it for this challenge"*

See [INSTALL.md](INSTALL.md) for all 5 installation methods.

---

## 🎯 Supported Challenge Types

| Category | Examples | Key Strategy |
|----------|----------|-------------|
| **Algorithmic** | Codeforces, LeetCode, HackerRank, ICPC | Algorithm + complexity + edge cases |
| **Data Science / ML** | Kaggle, DrivenData, Zindi | Feature engineering + ensembling + CV |
| **Hackathons** | DevPost, MLH, company hackathons | Ship fast + polish demo + great README |
| **CTF** | HackTheBox, PicoCTF, CTFtime | Security tooling + lateral thinking |
| **Real-World / Industry** | Government RFPs, corporate challenges | Domain expertise + business impact |
| **LLM / AI Agent** | Prompt engineering, RAG, agent contests | Prompt design + evaluation + cost control |

---

## 🛠 Built-In Tools

### Challenge State Manager
```bash
python scripts/challenge_state.py init "Kaggle Housing Prices" "Kaggle" "2026-04-01"
python scripts/challenge_state.py update-status "Phase 3: Implementation"
python scripts/challenge_state.py add-decision "Using LightGBM" "Fastest training, best for tabular"
python scripts/challenge_state.py show
```

### Self-Evaluation Scoring Engine
```bash
python scripts/self_eval.py template --output criteria.json
# Edit criteria.json to match your challenge scoring
python scripts/self_eval.py evaluate --criteria criteria.json
```

Output:
```
==========================================================================================
SELF-EVALUATION GAP ANALYSIS
==========================================================================================
Criterion                      Weight  Score    Max    Gap   Effort Priority
------------------------------------------------------------------------------------------
Correctness                      40.0   35.0   40.0    5.0   medium    100.0
Code Quality                     15.0   10.0   15.0    5.0      low     75.0
Performance                      20.0   15.0   20.0    5.0     high     25.0
...
TOP PRIORITIES (highest ROI):
  1. Correctness — 5.0 point gap, medium effort
  2. Code Quality — 5.0 point gap, low effort
```

---

## 🌟 Inspired By

| Repo | What We Took |
|------|-------------|
| [agency-agents](https://github.com/msitarzewski/agency-agents) | Multi-agent team model with specialized roles & personalities |
| [everything-claude-code](https://github.com/affaan-m/everything-claude-code) | Skill structure, hooks, memory persistence patterns |
| [ruflo](https://github.com/ruvnet/ruflo) | Agent orchestration, swarm coordination concepts |
| [karpathy](https://github.com/karpathy) | "Simplest thing that works, then iterate" philosophy |

---

## 🤝 Contributing

Contributions welcome! You can:
- Add new agent roles in `agents/`
- Add platform-specific references in `references/`
- Improve existing strategies based on competition experience
- Add scripts for common competition tasks

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.
