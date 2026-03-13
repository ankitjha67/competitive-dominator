# Memory Persistence & Iteration Tracking Framework

## Problem
Claude's context compacts during long sessions. Without persistence,
progress, decisions, scores, and insights are lost. This framework
ensures ZERO information loss across any number of compactions.

## The Checkpoint System

### After EVERY significant action, output a CHECKPOINT block:

```
╔══════════════════════════════════════════════════════════════╗
║ CHECKPOINT: [CHALLENGE] — Iteration [N]                      ║
║ Timestamp: [ISO datetime] | Phase: [current]                 ║
╠══════════════════════════════════════════════════════════════╣
║ SCORES:                                                      ║
║   Current CV: [score] | Best CV: [score] (iter #N)           ║
║   Current LB: [score] | Best LB: [score] (iter #N)          ║
║   Target: [score] | Gap: [target - best]                     ║
║                                                              ║
║ APPROACH: [algorithm/model, key features, ensemble]          ║
║                                                              ║
║ ITERATION LOG:                                               ║
║   #1: [experiment] → CV [x] → [kept/reverted]               ║
║   #2: [experiment] → CV [x] → [kept/reverted]               ║
║                                                              ║
║ WHAT WORKED: [list of techniques that improved score]        ║
║ WHAT FAILED: [list — do NOT retry these]                     ║
║ NEXT ACTIONS: [priority-ordered list]                        ║
║ DECISIONS: [key decisions with reasoning]                    ║
║ DOMAIN INSIGHTS: [domain-specific discoveries]               ║
║ FILES: [key files and their current state]                   ║
║ TIME: Deadline [X] | Spent [Y hrs] | Remaining [Z hrs]      ║
╚══════════════════════════════════════════════════════════════╝
TO RESUME: Paste this checkpoint and say "Continue from checkpoint."
```

### Checkpoint Triggers (output AUTOMATICALLY):
```
□ After Phase 0 (Intelligence) completes
□ After first working submission (MVS)
□ After every score improvement (new best CV or LB)
□ After every 3 experiments (regardless of improvement)
□ Before attempting risky optimization
□ When context is getting long (~50% capacity)
□ When user says "save" / "checkpoint" / "save progress"
□ Before session ends
```

## Experiment Ledger

EVERY experiment MUST be recorded:

```
EXPERIMENT #[N]:
├── Hypothesis: "Doing X will improve Y because Z"
├── Baseline: CV=[score]
├── Change: [exact description]
├── Expected: [estimated Δ]
├── RESULT:
│   ├── New CV: [score] (Δ = [change])
│   ├── Verdict: KEEP / REVERT
│   └── Learning: [what we now know]
└── Files: [changed files]
```

## Failed Experiment Registry

```
CRITICAL: Track failures so they're NEVER repeated.

BEFORE any new experiment, CHECK this list:
"Have we tried something similar? Did it fail? Why?"

Format:
| # | What | Why Failed | Impact |
|---|------|-----------|--------|
| F1 | PCA on all | Lost categorical signal | -0.02 CV |
| F2 | Neural net | Overfit on small data | -0.015 CV |
```

## Context Compaction Survival

When context is about to compact:
1. OUTPUT full checkpoint (format above)
2. TELL user: "Save this checkpoint. Paste it to resume."
3. Checkpoint contains EVERYTHING to resume from zero context

When resuming from checkpoint:
1. READ checkpoint — trust it as ground truth
2. DO NOT re-ask answered questions
3. DO NOT retry experiments listed in "What Failed"
4. CONTINUE from "Next Actions" in priority order
5. SAY: "Resuming from checkpoint. Best: [score]. Next: [action]."

## Disk-Based Tracking

Maintain via `scripts/memory_checkpoint.py`:
```
experiments/
├── experiment_log.csv      # All experiments with scores
├── failed_experiments.txt  # What NOT to retry
└── best_config.json        # Config that produced best score
```

Commands:
```bash
python scripts/memory_checkpoint.py experiment "description" [cv] [lb] [verdict]
python scripts/memory_checkpoint.py fail "what" "why it failed"
python scripts/memory_checkpoint.py checkpoint    # Save full state
python scripts/memory_checkpoint.py resume        # Display last checkpoint
python scripts/memory_checkpoint.py history       # Show all experiments
python scripts/memory_checkpoint.py status        # Quick status summary
```

## Auto-Memory Commands

```
User says:                    Claude does:
"save progress"               Output full checkpoint
"what have we tried?"         Print experiment history + failed registry
"what's our best?"            Print best CV, best LB, best config
"continue"                    Resume from last checkpoint
"what should we try next?"    Consult gap analysis + leaderboard hacker
"show all experiments"        Print full experiment ledger
"revert to best"              Identify best iteration, restore
```
