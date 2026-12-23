# Changelog

All notable changes to **EM OS** are documented here.

## [0.1.0] - 2026-12-23

### Added
- **12 agent skills** under `skills/` covering the full EM operating loop: `em-onboarding`, `em-triage`, `em-weekly-review`, `em-comms`, `em-project`, `em-decision`, `em-incident-review`, `em-quarterly-planning`, `em-retro`, `em-one-on-one`, `em-people-support`, and `em-audit`.
- **12 standardized templates** under `templates/` with lightweight YAML frontmatter for tracked records (`project-brief`, `weekly-review`, `quarterly-plan`, `quarterly-retro`, `decision`, `incident-follow-up`) plus comms and private/local templates (`team-brief`, `escalation`, `manager-profile`, `one-on-one`, `growth-plan`, `new-hire-onboarding`).
- **Operations & lifecycle structure**: `operations/README.md` for incident follow-ups and recurring toil, archive sections in `projects/README.md` and `cadence/README.md`, and documented gitignored `/local/` scratchpad.
- **Zero-dependency CLI & guardrails**: `scripts/setup.sh`, `scripts/new.py`, `scripts/check.py` (link checking, skill routing verification, frontmatter/index sync, staleness & overdue action detection, and pre-commit privacy/HR leak blocking), and `Makefile` shortcuts.
- **Multi-agent support**: `AGENTS.md`, `CLAUDE.md`, `.agents/skills/` and `.claude/skills/` linking, plus optional read-only MCP integration guide in `docs/integrations.md`.
- **Full multi-file worked example** under `examples/platform-team/` and GitHub Actions validation workflow in `.github/workflows/validate.yml`.
- **Community files**: `CONTRIBUTING.md`, `LICENSE` (MIT), and GitHub issue templates.
