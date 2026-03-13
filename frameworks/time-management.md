# Time Management Framework

The #1 reason teams lose is not lack of skill — it's poor time allocation.
This framework enforces ruthless time discipline for every competition type.

---

## The Iron Rules

1. **First submission before 20% of time is used** — A terrible score beats no score.
2. **Last submission 30+ minutes before deadline** — Murphy's Law is real.
3. **Never debug for more than 15 minutes** — Rewrite from scratch instead.
4. **Checkpoint every 60 minutes** — If you lose context, you lose everything.
5. **Presentation prep starts at 60% of time** — Not 90%. Not 80%. 60%.

---

## Competitive Programming (2-5 hour contests)

### 2-hour contest (e.g., Codeforces Div 2, 5-6 problems)
| Time | Action |
|------|--------|
| 0:00 - 0:03 | Read ALL problems. Star the easy ones. |
| 0:03 - 0:10 | Solve A (easy). Submit. |
| 0:10 - 0:25 | Solve B. Submit. |
| 0:25 - 0:50 | Solve C. If stuck >10 min, skip to D. |
| 0:50 - 1:20 | Solve D (or return to C). |
| 1:20 - 1:50 | Attempt E/F or optimize earlier solutions. |
| 1:50 - 2:00 | Review all submissions. Fix any WA. |

**Key rule:** Spend at most 2x the expected time on any problem before moving on.

### 5-hour contest (e.g., ICPC regionals)
| Phase | Time | Action |
|-------|------|--------|
| Read | 0:00 - 0:15 | ALL team members read ALL problems. Classify. |
| Distribute | 0:15 - 0:20 | Assign problems by strength. |
| Parallel solve | 0:20 - 2:00 | Each person solves 1-2 problems. |
| Regroup | 2:00 - 2:15 | Status check. Reassign stuck problems. |
| Hard problems | 2:15 - 4:00 | Attack remaining problems in pairs. |
| Cleanup | 4:00 - 4:45 | Optimize for penalties. Fix edge cases. |
| Freeze buffer | 4:45 - 5:00 | Only submit if confident. |

---

## Kaggle / ML Competition (Multi-week)

### Week 1: Foundation
| Day | Focus | Deliverable |
|-----|-------|-------------|
| 1 | Read rules, EDA, understand metric | EDA report + baseline submission |
| 2-3 | Feature engineering v1 | 20+ features, CV pipeline |
| 4-5 | Model experimentation | 3+ model types tested |
| 6-7 | First ensemble, public LB check | Top 50% position (safety net) |

### Week 2: Optimization
| Day | Focus |
|-----|-------|
| 8-9 | Advanced features, domain knowledge |
| 10-11 | Hyperparameter tuning (Optuna) |
| 12-13 | Ensemble optimization |
| 14 | Validate CV/LB correlation |

### Final Week: Closing
| Day | Focus | CRITICAL |
|-----|-------|----------|
| -7 | Freeze feature set | No new features after this |
| -5 | Final ensemble weights | Lock architecture |
| -3 | Select final submissions | 2 submissions: 1 safe (best CV), 1 aggressive |
| -1 | Sanity check, format validation | Run submission_validator.py |
| -0 | Submit 2+ hours before deadline | DO NOT submit at the last second |

---

## 24-Hour Hackathon

### The 24-Hour Battle Plan
| Hour | Phase | Focus |
|------|-------|-------|
| 0-1 | PLAN | Understand judging criteria. PRD. Architecture. Assign roles. |
| 1-2 | SCAFFOLD | Repo setup, CI/CD, database, auth boilerplate. |
| 2-6 | BUILD CORE | MVP feature #1 (the ONE thing that scores highest). |
| 6-8 | BUILD CORE | MVP feature #2. Integration. First working demo. |
| 8-10 | POLISH | UI/UX. Error handling. Edge cases. |
| 10-12 | PRESENT PREP | Slides. Demo script. Backup video recording. |
| 12-14 | EXTEND | Feature #3 if time allows. Otherwise polish. |
| 14-16 | INTEGRATE | Connect everything. End-to-end testing. |
| 16-18 | HARDEN | Load test. Fix crashes. Deploy to production URL. |
| 18-20 | DEMO PREP | Practice presentation 3x. Refine slides. |
| 20-22 | BUFFER | Fix anything broken. Final deployment. |
| 22-23 | FREEZE | Code freeze. Only critical bug fixes. |
| 23-24 | SUBMIT | Submit. Record backup demo. Breathe. |

### Hackathon Critical Rules:
- **Hour 6: If no working demo exists, PANIC. Cut scope immediately.**
- **Hour 12: Slides must exist.** Even if rough. Refine later.
- **Hour 18: Code freeze for risky features.** Only safe changes after this.
- **Demo > Features.** A polished demo of 2 features beats a broken demo of 10.
- **Always have a backup demo video.** WiFi will fail. Projector will break.

---

## 48-Hour Hackathon

Same as 24-hour but with these additions:

| Hour | Extra Phase |
|------|------------|
| 0-2 | Extended planning. User research. Competitive analysis. |
| 8-12 | Sleep rotation (team splits into 2 shifts). |
| 24-30 | Second feature sprint. |
| 30-36 | User testing with other teams if possible. |
| 36-42 | Polish, documentation, README. |
| 42-48 | Same as hours 18-24 of 24-hour plan. |

---

## CTF (Capture the Flag)

### Typical 48-hour CTF
| Phase | Time | Strategy |
|-------|------|----------|
| Triage | 0-1h | Read ALL challenges. Score by difficulty × points. |
| Low-hanging | 1-4h | Solve all easy challenges first (max points/hour). |
| Medium | 4-12h | Work medium challenges. Rotate if stuck >30 min. |
| Hard | 12-36h | Deep focus on high-value challenges. |
| Final push | 36-48h | Re-examine unsolved. Try creative approaches. |

**CTF rule: Never spend more than 30 minutes stuck without switching.**
Fresh eyes solve more challenges than persistence.

---

## Timed Coding Assessments (1-3 hours)

### Job interview / OA format (3-4 problems, 90 minutes)
| Time | Action |
|------|--------|
| 0:00 - 0:05 | Read all problems. Identify the easy one. |
| 0:05 - 0:20 | Solve easiest problem completely. Test. Submit. |
| 0:20 - 0:45 | Solve medium problem. |
| 0:45 - 1:15 | Attempt hard problem. Partial solutions count! |
| 1:15 - 1:30 | Review. Optimize. Handle edge cases. |

**Assessment tips:**
- Partial solutions score points. Always submit something.
- Read constraints carefully — they tell you the expected complexity.
- Test with edge cases BEFORE submitting (empty input, N=1, max N).

---

## Emergency Time Recovery

### "I'm behind schedule" protocol:
1. **STOP.** Take 2 minutes to reassess.
2. **Cut scope ruthlessly.** What's the minimum for a valid submission?
3. **Submit what you have NOW** as a safety net.
4. **Focus on ONE thing** that will improve the score the most.
5. **Skip perfection.** 80% quality submitted beats 100% quality unfinished.

### "I'm stuck on a bug" protocol:
1. Read the error message. Actually read it.
2. Check input/output format (the #1 bug in competitions).
3. Test with the simplest possible input.
4. If 15 minutes pass: REWRITE THE FUNCTION from scratch.
5. If 30 minutes pass: SKIP THIS APPROACH. Try a different algorithm.
