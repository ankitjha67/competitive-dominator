# Contributing to Competitive Dominator

## Ways to Contribute

### Add a New Agent
1. Create a new `.md` file in `agents/`
2. Follow the template: Identity → Core Responsibilities → Deliverables
3. Add to SKILL.md's Agent Directory table
4. Add cross-references from War Room Commander (`agents/war-room-commander.md`)

### Add a Framework
1. Create a new `.md` file in `frameworks/`
2. Frameworks encode reusable methodologies (not domain knowledge — that goes in references)
3. Add to SKILL.md's Frameworks & References table

### Add a Reference
1. Create or update files in `references/`
2. Include concrete, copy-paste-ready code where applicable
3. Platform-specific tips, gotchas, and submission formats welcome

### Improve Strategies
Won or lost a competition? Update the relevant reference with your insights.
Real competition experience is the most valuable input.

### Add a Script
Scripts in `scripts/` must have **zero external dependencies** (Python 3.8+ stdlib only).
They should be useful across multiple challenge types.

### Add an Asset Template
Templates in `assets/` should be fill-in-the-blank Markdown for common competition artifacts.

## Guidelines
- Keep SKILL.md under 5000 words (currently ~2000) — use progressive disclosure
- Every agent must explain "why" not just "what"
- No hardcoded paths or platform-specific assumptions
- Test scripts with Python 3.8+
- Zero hallucination: never include made-up benchmarks or claims
- No README.md inside the skill folder (Anthropic compliance)
- No XML tags (<>) in YAML frontmatter (Anthropic compliance)
- All internal file references in SKILL.md must resolve to actual files

## Pull Request Process
1. Fork the repo
2. Create a feature branch
3. Make changes
4. Verify all scripts run:
```bash
for s in scripts/*.py; do python "$s" --help || echo "FAIL: $s"; done
```
5. Verify all SKILL.md references resolve:
```bash
grep -oE '`[a-z][a-z/_.-]*\.(md|py)`' SKILL.md | tr -d '`' | while read f; do
  test -f "$f" || echo "BROKEN: $f"
done
```
6. Submit PR with clear description
