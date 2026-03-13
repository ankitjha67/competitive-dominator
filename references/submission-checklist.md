# Submission Checklist

Run through this ENTIRE checklist before EVERY submission.
One missed item can mean disqualification or zero score.

## Universal Pre-Submission Checks

### 1. Output Format (THE #1 cause of zero scores)
```
□ Compare output against sample output CHARACTER BY CHARACTER
□ Trailing newline: Required? Present? Extra?
□ Trailing spaces: Some judges reject them
□ Decimal precision: "6 decimal places" = exactly 6 (e.g., f"{x:.6f}")
□ Column order: CSV submissions — EXACT order from sample_submission
□ Header row: Present or absent per spec
□ ID column: Values match expected IDs exactly
□ BOM characters: No UTF-8 BOM (common on Windows — check with hexdump)
□ Line endings: \n not \r\n (unless spec requires Windows-style)
□ Delimiter: Space? Tab? Comma? Match EXACTLY
□ Case sensitivity: "Yes" vs "YES" vs "yes" — match spec
```

### 2. Constraint Compliance
```
□ Time: Solution runs within limit on WORST case (not just samples)
□ Memory: Peak RSS within memory limit (use resource module or /usr/bin/time -v)
□ File size: Submission file within size limit
□ No prohibited libraries used
□ No network access in offline challenges
□ No reading files outside allowed directory
□ No external data sources used (unless allowed)
```

### 3. Correctness
```
□ ALL provided sample inputs → exact expected outputs
□ Edge cases tested: empty, single, max, boundary, special chars
□ No undefined behavior (uninitialized vars, out-of-bounds, null deref)
□ No race conditions in concurrent code
□ Random seed fixed for reproducibility
□ State reset between test cases (if multi-case)
```

### 4. Code Hygiene
```
□ No debug/print/log statements left in submission
□ No TODO/FIXME/HACK comments
□ No commented-out code blocks
□ No hardcoded file paths or test-specific values
□ Clean imports (no unused)
□ No personal info in code (name, email — unless required)
```

### 5. Packaging
```
□ File naming matches EXACT required convention
□ Directory structure matches required layout
□ Archive format correct (zip vs tar.gz vs none)
□ README included (if required or recommended)
□ License file if required
□ requirements.txt / package.json included
```

## Platform-Specific

### Kaggle
```
□ submission.csv correct column names (case-sensitive)
□ submission.csv correct row count (match sample_submission.csv)
□ No NaN/null/inf in predictions
□ Predictions in valid range (probabilities: [0,1])
□ ID column matches test set IDs exactly (same order)
□ File size within upload limit (typically 100MB)
```

### HackerRank / LeetCode
```
□ Solution in single file
□ Function signature matches template EXACTLY
□ Don't modify main/driver code
□ No imports that might be unavailable
□ Return type matches (list vs tuple, int vs long)
```

### Codeforces / AtCoder
```
□ stdin/stdout (not file I/O)
□ Handle multiple test cases if specified
□ Reset ALL state between test cases
□ Use fast I/O (sys.stdin in Python, ios_base::sync in C++)
□ Language version matches available compiler (check before submitting)
```

### Hackathon / DevPost
```
□ Demo URL live and accessible (no login required unless auth is the feature)
□ GitHub repo public (or invite link provided)
□ Video demo uploaded and plays (backup for live demo failure)
□ All team members listed
□ Technologies listed accurately
□ Category/track selected correctly
□ Submitted before deadline WITH BUFFER (30+ minutes early)
```

### AI/ML Challenge
```
□ Model weights included or downloadable
□ Inference script runs end-to-end on sample data
□ requirements.txt has exact versions (pip freeze)
□ Random seeds fixed everywhere
□ GPU/CPU requirements documented
□ Preprocessing pipeline included (don't assume judges have your processed data)
```

## Emergency Protocol (Bug Found 30 Min Before Deadline)

```
1. ✅ SUBMIT current working version IMMEDIATELY (safety net)
2. ✅ Fix bug on SEPARATE COPY (never edit submitted version)
3. ✅ Re-run ALL sample tests after fix
4. ✅ Submit fixed version ONLY if all tests pass
5. ❌ DON'T make untested changes to working submission
6. ❌ DON'T refactor or "clean up" under time pressure
7. ❌ DON'T change anything judges don't directly evaluate
```

## Post-Submission Verification

```
□ Confirmation received (screenshot/email/receipt)
□ Test submission scores match expected (if instant feedback)
□ No compilation/runtime errors in submission feedback
□ Exact time of submission noted
□ Local copy of EXACTLY what was submitted saved
□ If platform allows resubmission: Continue improving and resubmit
```
