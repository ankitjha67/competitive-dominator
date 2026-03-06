# Submission Checklist

Run through this ENTIRE checklist before every submission. One missed item can mean disqualification.

## Universal Pre-Submission Checks

### 1. Output Format Verification
- [ ] Compare your output against the sample output CHARACTER BY CHARACTER
- [ ] Check for trailing newlines (some judges are strict)
- [ ] Check for trailing spaces
- [ ] Check decimal precision (e.g., "print 6 decimal places")
- [ ] Check column order in CSV submissions
- [ ] Check header row presence/absence
- [ ] Check ID column values match expected exactly
- [ ] Check for BOM characters in UTF-8 files (common on Windows)

### 2. Constraint Compliance
- [ ] Solution runs within time limit (test with worst-case input)
- [ ] Solution runs within memory limit (monitor peak RSS)
- [ ] Solution handles maximum input size without crashing
- [ ] No prohibited libraries or techniques used
- [ ] No network access in offline challenges
- [ ] No reading files outside the allowed directory

### 3. Correctness
- [ ] All provided sample inputs produce exact expected outputs
- [ ] Edge cases tested: empty input, single element, max values
- [ ] No undefined behavior (uninitialized variables, out-of-bounds)
- [ ] No race conditions in concurrent code
- [ ] Random seed fixed for reproducibility

### 4. Code Quality
- [ ] No debug print statements left in submission
- [ ] No TODO/FIXME/HACK comments (looks unprofessional)
- [ ] No commented-out code blocks
- [ ] No hardcoded file paths
- [ ] Clean imports (no unused)

### 5. Packaging
- [ ] File naming matches required convention EXACTLY
- [ ] Directory structure matches required layout
- [ ] Archive format is correct (zip vs tar.gz vs specific)
- [ ] README included (if required or recommended)
- [ ] License file if required

---

## Platform-Specific Checklists

### Kaggle
- [ ] submission.csv has correct column names
- [ ] submission.csv has correct number of rows (match sample_submission.csv)
- [ ] No missing predictions (NaN/null)
- [ ] Predictions are in valid range (e.g., probabilities between 0 and 1)
- [ ] ID column matches test set IDs exactly
- [ ] File size within Kaggle's upload limit

### HackerRank / LeetCode
- [ ] Solution fits in single file
- [ ] Function signature matches template exactly
- [ ] Don't modify main/driver code
- [ ] No additional imports that might not be available
- [ ] Return type matches (list vs array, int vs long)

### Codeforces / AtCoder
- [ ] Reading from stdin, writing to stdout
- [ ] Handle multiple test cases if specified
- [ ] Reset global state between test cases
- [ ] Use fast I/O
- [ ] Language version matches available compiler

### Hackathon / DevPost
- [ ] Demo URL is live and accessible
- [ ] Demo URL doesn't require login (unless auth is the feature)
- [ ] GitHub repo is public (or invite link provided)
- [ ] Video demo uploaded and plays without issues
- [ ] All team members listed
- [ ] Technologies used are listed accurately
- [ ] Challenge category/track selected correctly
- [ ] Submitted before deadline (with buffer)

### AI/ML Challenge
- [ ] Model weights included or downloadable
- [ ] Inference script runs end-to-end on sample data
- [ ] Requirements.txt has exact versions
- [ ] Random seeds fixed for reproducibility
- [ ] GPU/CPU requirements documented
- [ ] Preprocessing pipeline included

---

## Last-Minute Emergency Protocol

If you discover a bug 30 minutes before deadline:
1. **DO** submit the current working version immediately as a safety net
2. **DO** fix the bug on a separate copy
3. **DO** re-run all sample tests after the fix
4. **DO** submit the fixed version if and only if all tests pass
5. **DON'T** make untested changes to a working submission
6. **DON'T** refactor or clean up — only fix the specific bug
7. **DON'T** change anything the judges don't directly evaluate

---

## Post-Submission Verification

After submitting:
- [ ] Confirmation received (screenshot/email/receipt)
- [ ] Test submission scores match expected (if instant feedback)
- [ ] No compilation/runtime errors in submission feedback
- [ ] Note the exact time of submission
- [ ] Save a local copy of exactly what was submitted
