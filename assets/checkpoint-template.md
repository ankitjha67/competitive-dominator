# CHECKPOINT TEMPLATE
# Output this after every phase, score improvement, or 3 experiments

╔══════════════════════════════════════════════════════════════╗
║ CHECKPOINT: [CHALLENGE] — Iteration [N]                      ║
║ Timestamp: [datetime] | Phase: [current]                     ║
╠══════════════════════════════════════════════════════════════╣
║ SCORES:                                                      ║
║   Current CV: [score] | Best CV: [score] (iter #N)           ║
║   Current LB: [score] | Best LB: [score] (iter #N)          ║
║   Target: [score] | Gap: [amount]                            ║
║                                                              ║
║ APPROACH: [algorithm/model, key features, ensemble config]   ║
║                                                              ║
║ ITERATION LOG (last 10):                                     ║
║   #N: [experiment] → CV [x] (Δ [±y]) → [kept/reverted]      ║
║                                                              ║
║ WHAT WORKED:                                                 ║
║   • [technique that improved score]                          ║
║                                                              ║
║ WHAT FAILED (DO NOT RETRY):                                  ║
║   • [technique] — [why it failed]                            ║
║                                                              ║
║ NEXT ACTIONS:                                                ║
║   1. [highest priority]                                      ║
║   2. [second priority]                                       ║
║   3. [third priority]                                        ║
║                                                              ║
║ KEY DECISIONS:                                               ║
║   D1: [decision] → because [reason]                          ║
║                                                              ║
║ AGENT STATUS:                                                ║
║   Active: [list] | Deferred: [list + triggers]               ║
║                                                              ║
║ TIME: Deadline [X] | Remaining [Y hrs] | Submissions [N left]║
╚══════════════════════════════════════════════════════════════╝

TO RESUME: Paste this into a new conversation and say "Continue from checkpoint."
