# How to Install the Competitive Dominator Skill

## Installation Methods

### Method 1: Claude.ai (Skills in Chat Interface)

Claude.ai currently supports **user-uploaded skills** placed in the `/mnt/skills/user/` directory
during a session. However, skills do not persist across sessions natively yet.

**To use this skill in Claude.ai:**

1. At the start of your session, upload the entire `competitive-dominator/` folder
2. Tell Claude: "Read the skill at `/mnt/user-data/uploads/competitive-dominator/SKILL.md` and use it to help me with this challenge"
3. Claude will read the SKILL.md and follow its instructions

**Pro Tip:** You can also paste the SKILL.md content directly into your prompt as context.

---

### Method 2: Claude Code (Recommended — Full Power)

Claude Code natively supports skills. This is the **best way** to use this skill.

**Step 1: Install Claude Code**
```bash
npm install -g @anthropic-ai/claude-code
```

**Step 2: Create the skill directory**
```bash
# Create the skills directory if it doesn't exist
mkdir -p ~/.claude/skills/user/competitive-dominator

# Copy the skill files
cp -r competitive-dominator/* ~/.claude/skills/user/competitive-dominator/
```

**Step 3: Verify the structure**
```
~/.claude/skills/user/competitive-dominator/
├── SKILL.md                          # Main skill instructions
├── agents/
│   ├── chief-product-manager.md      # CPM agent
│   ├── solution-architect.md         # Architecture agent
│   ├── lead-developer.md             # Implementation agent
│   ├── test-engineer.md              # Testing agent
│   ├── code-reviewer.md              # Review agent
│   ├── data-scientist.md             # ML/Data agent
│   ├── ml-engineer.md                # ML Engineering agent
│   └── conditional-agents.md         # Performance, Security, DevOps, etc.
├── references/
│   ├── challenge-taxonomy.md         # Challenge classification guide
│   ├── ml-playbook.md               # ML competition strategies
│   ├── web-playbook.md              # Web/app challenge strategies
│   └── submission-checklist.md       # Pre-submission verification
├── scripts/
│   ├── challenge_state.py            # State document manager
│   └── self_eval.py                  # Self-evaluation scoring engine
└── INSTALL.md                        # This file
```

**Step 4: Use it**
```bash
cd your-challenge-directory
claude
# Then say: "I'm entering [challenge name]. Help me win."
```

Claude Code will automatically detect and load the skill when the trigger description matches.

---

### Method 3: As a Claude Code .skill file

Package the skill as a `.skill` file for easy sharing:

```bash
# From the parent directory of competitive-dominator/
cd /path/to/parent
tar -czf competitive-dominator.skill -C competitive-dominator .
```

To install a `.skill` file:
```bash
mkdir -p ~/.claude/skills/user/competitive-dominator
tar -xzf competitive-dominator.skill -C ~/.claude/skills/user/competitive-dominator/
```

---

### Method 4: CLAUDE.md Integration

If you prefer to integrate with your project's `CLAUDE.md` file:

```markdown
# CLAUDE.md

## Skills
When working on competitive coding challenges, read and follow the instructions in:
- `skills/competitive-dominator/SKILL.md`

## Rules
- Always create a CHALLENGE_STATE.md before writing any code
- Always run tests before submitting
- Always verify output format matches spec exactly
```

---

### Method 5: System Prompt Integration

For API users, include the SKILL.md content in your system prompt:

```python
import anthropic

client = anthropic.Client()

# Read the skill
with open("competitive-dominator/SKILL.md") as f:
    skill_content = f.read()

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    system=f"You are a competitive coding expert. Follow this skill:\n\n{skill_content}",
    messages=[{"role": "user", "content": "Help me solve this challenge: ..."}]
)
```

---

## Usage Examples

### Example 1: Algorithmic Challenge
```
User: "I need to solve this Codeforces problem. Given N integers, find the longest
      subsequence where adjacent elements differ by at most K. N ≤ 10^5, K ≤ 10^9."

Claude: [Reads SKILL.md → Creates Challenge State → Classifies as Algorithmic/DP →
         Deploys Architect + Developer + Tester → Designs O(N log N) solution →
         Implements with tests → Verifies with samples → Optimizes → Submits]
```

### Example 2: Kaggle ML Competition
```
User: "I'm entering a Kaggle competition to predict house prices. Help me build
      a winning solution."

Claude: [Reads SKILL.md → Creates Challenge State → Classifies as Data Science/Tabular →
         Deploys Data Scientist + ML Engineer + Developer → EDA → Feature Engineering →
         LightGBM + XGBoost ensemble → CV validation → Submission format check → Submit]
```

### Example 3: Hackathon
```
User: "We're in a 24-hour hackathon to build an AI-powered sustainability tracker.
      Judged on: innovation (30%), technical execution (30%), impact (20%), demo (20%)."

Claude: [Reads SKILL.md → Creates Challenge State → Classifies as Hackathon/Full-Stack →
         ALL agents activated → CPM allocates time budget → Architect designs stack →
         Developer builds → UX polishes → Technical Writer does README → DevOps deploys →
         Full submission package ready]
```

---

## Customization

### Adding Your Own Agent
Create a new `.md` file in the `agents/` directory following this template:

```markdown
# Agent: [Role Name]

## Identity
[Who are you and what drives you]

## Core Responsibilities
[What you do, in order of priority]

## Deliverables
[What you produce]
```

Then reference it in SKILL.md's agent deployment table.

### Adding Platform-Specific References
Create a new `.md` file in `references/` and add a reference in SKILL.md.

### Modifying Scoring Priorities
Edit the priority formula in `agents/chief-product-manager.md` to match your
competition style preferences.

---

## Troubleshooting

**Skill not triggering in Claude Code?**
- Ensure the SKILL.md is in the correct directory
- Check that the description matches your query keywords
- Try explicitly asking: "Use the competitive-dominator skill"

**Context getting too long?**
- The skill is designed with progressive disclosure — Claude only reads reference files when needed
- Use the CHALLENGE_STATE.md to preserve context across compactions
- Ask Claude to summarize progress before continuing long sessions

**Scripts not running?**
- Ensure Python 3.8+ is available
- Scripts have no external dependencies (stdlib only)
- Make scripts executable: `chmod +x scripts/*.py`
