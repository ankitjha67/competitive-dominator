# Installing Competitive Dominator (Beast Mode v5.2)

## Method 1: Claude.ai Skills Upload (Recommended)

1. Download this repo as a ZIP
2. **Important:** Remove `README.md`, `CONTRIBUTING.md`, `INSTALL.md`, and `MIGRATION_GUIDE.md` from the ZIP
   (Anthropic's skill guide says no README inside the skill folder)
3. Or create a clean zip with only skill contents:
```bash
cd competitive-dominator
zip -r ../competitive-dominator-skill.zip \
  SKILL.md LICENSE .gitignore \
  agents/ frameworks/ references/ scripts/ assets/ \
  -x "*.git*"
```
4. Go to Claude.ai > Settings > Capabilities > Skills > Upload
5. Test: "I'm entering a Kaggle competition to predict house prices. Help me win."

## Method 2: Claude Code

```bash
git clone https://github.com/ankitjha67/competitive-dominator.git
mkdir -p ~/.claude/skills/user/competitive-dominator
cp -r competitive-dominator/SKILL.md competitive-dominator/agents \
      competitive-dominator/frameworks competitive-dominator/references \
      competitive-dominator/scripts competitive-dominator/assets \
      competitive-dominator/LICENSE competitive-dominator/.gitignore \
      ~/.claude/skills/user/competitive-dominator/

# Test
cd your-challenge-directory
claude
# Say: "I'm entering a Kaggle competition. Help me dominate."
```

## Method 3: API with Skills

```python
import anthropic

client = anthropic.Client()

with open("competitive-dominator/SKILL.md") as f:
    skill = f.read()

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    system=f"Follow this skill:\n\n{skill}",
    messages=[{"role": "user", "content": "Help me solve this challenge: ..."}]
)
```

## Method 4: CLAUDE.md Integration

```markdown
# CLAUDE.md
## Skills
When working on competitive challenges, read:
- `skills/competitive-dominator/SKILL.md`
## Rules
- Always create CHALLENGE_STATE.md before writing code
- Always run tests before submitting
- Always verify output format matches spec exactly
```

## Verify Installation

All 7 scripts should run with zero external dependencies (Python 3.8+ stdlib only):

```bash
python scripts/challenge_state.py --help
python scripts/stress_test.py --help
python scripts/experiment_tracker.py --help
python scripts/memory_checkpoint.py --help
python scripts/memory_engine.py --help
python scripts/submission_validator.py --help
python scripts/auto_eda.py --help
```

## What's Inside

| Component | Count |
|-----------|-------|
| Agents | 22 |
| Frameworks | 7 |
| References | 11 |
| Scripts | 7 (zero external deps) |
| Asset templates | 4 |
| Total lines | 12,000+ |
