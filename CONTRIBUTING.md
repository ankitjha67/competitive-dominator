# Contributing to Competitive Dominator

Thanks for your interest in improving this skill! Here's how to contribute.

## Ways to Contribute

### Add a New Agent
1. Create a new `.md` file in `agents/`
2. Follow the existing agent template: Identity → Core Responsibilities → Deliverables
3. Add a row in `SKILL.md`'s agent deployment table (always-on or conditional)

### Add a Platform Reference
1. Create a new `.md` file in `references/`
2. Include platform-specific tips, gotchas, and submission formats
3. Reference it from `SKILL.md` with guidance on when to read it

### Improve Existing Strategies
If you've won (or lost) a competition and learned something, update the relevant
reference file with your insights. Real competition experience is the most valuable input.

### Add a Script
Scripts in `scripts/` must have **zero external dependencies** (stdlib only).
They should be useful across multiple challenge types.

## Guidelines

- Keep `SKILL.md` under 500 lines — use references for deep content
- Every agent should explain "why" not just "what"
- No hardcoded paths or platform-specific assumptions
- Test scripts with Python 3.8+

## Pull Request Process

1. Fork the repo
2. Create a feature branch (`git checkout -b add-ctf-agent`)
3. Make your changes
4. Test that all scripts still run: `python scripts/challenge_state.py --help && python scripts/self_eval.py --help`
5. Submit a PR with a clear description of what you added and why
