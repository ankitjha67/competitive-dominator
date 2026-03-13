# Team Coordination Protocol

Most hackathons and ICPC regionals are team events.
A mediocre team with great coordination beats a brilliant team with chaos.

---

## Role Assignment Matrix

### 2-Person Team (Kaggle, Pair Hackathon)
| Role | Person A | Person B |
|------|----------|----------|
| Primary | Feature engineering + modeling | Infrastructure + submission pipeline |
| Secondary | Ensemble blending | EDA + external data |
| Shared | Code review each other's work before submit |

### 3-Person Team (ICPC, Most Hackathons)
| Role | Person 1 | Person 2 | Person 3 |
|------|----------|----------|----------|
| ICPC | Easy/medium problems, fast coder | Hard problems, algorithm expert | Debug + type while others think |
| Hackathon | Backend + API + DB | Frontend + UI + Demo | ML/AI + Presentation + Docs |
| Kaggle | Feature eng + domain | Modeling + tuning | Ensemble + submission + post-processing |

### 4-5 Person Team (Large Hackathons)
| Role | Focus |
|------|-------|
| Tech Lead | Architecture decisions, code review, unblocking |
| Backend Dev | API, database, authentication, business logic |
| Frontend Dev | UI, UX, responsive design, animations |
| ML/AI Engineer | Models, data pipeline, AI features |
| Product/Demo | User research, slides, demo script, README, video |

**Critical rule:** EVERY team needs exactly ONE person who owns the demo/presentation.
Not "everyone helps with slides at the end." One owner from hour 1.

---

## Git Workflow for Competitions

### ICPC (3 people, 1 computer)
No git needed. Designate one typist per problem. Others think on paper.

### Hackathon (2-5 people, parallel development)

**Setup (first 10 minutes):**
```bash
# Person 1 (Tech Lead) creates the repo
git init
git checkout -b main
# Create basic structure
mkdir -p src tests docs
echo "# Project Name" > README.md
git add . && git commit -m "init"
git remote add origin <url>
git push -u origin main
```

**Branching model (KEEP IT SIMPLE):**
```
main          ← deployable at all times
├── feat/backend-api     ← Person 2
├── feat/frontend-ui     ← Person 3
├── feat/ml-pipeline     ← Person 4
└── feat/demo-slides     ← Person 5
```

**Rules:**
1. Never push directly to main. Always PR.
2. One person merges PRs (Tech Lead). Quick review, no blocking.
3. If merge conflict: the person with the conflict fixes it, NOT the Tech Lead.
4. Commit every 30 minutes minimum. Small, working commits.
5. Prefix commits: `feat:`, `fix:`, `docs:`, `style:`, `refactor:`

### Kaggle (2-3 people, Notebooks)

**Problem:** Kaggle notebooks don't work well with git.

**Solution: Shared experiment tracker**
```bash
# Use experiment_tracker.py as the single source of truth
python scripts/experiment_tracker.py log \
  --name "lgbm_v3_new_features" \
  --cv 0.856 \
  --lb 0.851 \
  --notes "Added city_mean_target, customer_recency. Person: Ankit"
```

**Notebook naming convention:**
```
001_eda_baseline_[person].ipynb
002_feature_eng_v1_[person].ipynb
003_lgbm_tuning_[person].ipynb
004_ensemble_final_[person].ipynb
```

**Division of work:**
- Each person owns 1-2 model types (Person A: LightGBM+XGBoost, Person B: NN+CatBoost)
- OOF predictions saved to shared location
- ONE person owns the final ensemble notebook
- ONE person owns submission validation

---

## Communication Protocol

### Standup Cadence
| Competition Length | Standup Frequency |
|-------------------|-------------------|
| 2-5 hours | Every 30-45 minutes, 2-min sync |
| 12 hours | Every 2 hours, 5-min sync |
| 24 hours | Every 3 hours, 5-min sync + food break |
| 48 hours | Every 4 hours + shift handoff notes |
| Multi-week | Daily 10-min sync + async chat |

### Standup Format (60 seconds per person)
1. What I finished since last sync
2. What I'm doing next
3. Am I blocked on anything?

### Escalation Protocol
| Situation | Action |
|-----------|--------|
| Stuck > 15 min | Ask teammate for a second pair of eyes |
| Stuck > 30 min | Pivot approach or reassign to someone else |
| Scope creep | Tech Lead cuts the feature immediately |
| Integration failing | Stop all feature work. Fix integration first. |
| Demo broken at hour 20 | Code freeze. Fix demo ONLY. |

---

## Merge Day Protocol (Multi-Week Kaggle)

### 3 days before deadline:
1. **Freeze experiments.** No new feature engineering.
2. **Share all OOF/test predictions** in one shared folder.
3. **One person builds the final ensemble.** Others review.

### 1 day before deadline:
1. **Lock ensemble weights.** No more changes.
2. **Select final submissions:**
   - Sub 1: Best CV (safe pick)
   - Sub 2: Best single-model + Post-processed (aggressive pick)
3. **Run submission_validator.py** on both.
4. **Write approach summary** (for post-competition sharing).

### Day of deadline:
1. **Submit 2+ hours early.** Not 30 minutes. 2 hours.
2. **Double-check selected submissions** in the Kaggle "My Submissions" page.
3. **Do NOT make last-minute changes.** The version you tested is the version you submit.

---

## Conflict Resolution

### Technical Disagreements
1. State both approaches in 30 seconds each.
2. If data exists (benchmarks, past results), data wins.
3. If no data: spend 15 minutes on EACH approach, compare results.
4. If still tied: Tech Lead decides. Move on. Revisit later if time allows.

**Never:** Argue for more than 5 minutes. Fork, test, measure, compare.

### Workload Imbalance
- If one person is idle: pair-program with the busiest person.
- If one person is overwhelmed: redistribute immediately. Don't wait.
- Track who's doing what in the Competition PRD agent status table.

---

## Demo / Presentation Coordination

### Demo Prep Timeline (24-hour hackathon)
| Hour | Action | Owner |
|------|--------|-------|
| 0 | Assign demo owner | Team decision |
| 6 | Draft slide outline (5 bullets) | Demo owner |
| 10 | First draft slides (even with placeholder screenshots) | Demo owner |
| 14 | Record backup demo video (even if incomplete) | Demo owner |
| 18 | Full slide deck + talking points | Demo owner |
| 20 | Practice run #1 (time it) | Entire team |
| 22 | Practice run #2 + cut anything over time | Entire team |
| 23 | Final slides + backup video + deploy | Demo owner |

### Presentation Structure (5-minute pitch)
| Slide | Time | Content |
|-------|------|---------|
| 1 | 0:00-0:15 | Problem (one sentence + one stat) |
| 2 | 0:15-0:45 | Solution (demo starts here, not slide 4) |
| 3 | 0:45-2:00 | Live demo (the most important 75 seconds) |
| 4 | 2:00-3:00 | How it works (architecture, 1 diagram) |
| 5 | 3:00-3:30 | Impact / business model |
| 6 | 3:30-4:00 | Tech stack + what's next |
| 7 | 4:00-4:30 | Team + ask |
| - | 4:30-5:00 | Buffer for Q&A |

**The #1 presentation mistake:** Showing slides for 4 minutes and demo for 1 minute.
Flip it. Demo for 2+ minutes. Slides supporting the demo.

---

## Cheat Sheet: First 15 Minutes of Any Team Competition

```
Minute 0-2:   Read the FULL problem/rules together (all members)
Minute 2-5:   Assign roles (use matrix above)
Minute 5-8:   Set up repo / notebook / communication channel
Minute 8-10:  Each person writes down their first 3 tasks
Minute 10-12: Quick sync: "Here's what I'm doing first"
Minute 12-15: START WORKING. No more planning.
```

**Over-planning is the #2 team failure mode.** 15 minutes of planning max.
Then execute, sync, adjust.
