# Contributing to EM OS

Contributions from Engineering Managers, Staff+ engineers, and AI-workflow builders are very welcome—whether you code every day or haven't opened a terminal in months.

## High-impact ways to contribute

1. **Propose or add a new skill** (`skills/em-<name>/SKILL.md`) — e.g., hiring loop design, skip-level prep, vendor evaluations, or reorg readiness.
2. **Improve templates or worked examples** — sharpen tables, frontmatter fields, or anonymized examples under `examples/`.
3. **Strengthen guardrails & scripts** — improve link checking, frontmatter validation, staleness detection, or privacy patterns in `scripts/check.py` (keep zero external dependencies: Python 3 stdlib + POSIX shell only).
4. **Share MCP / tool integration recipes** in `docs/integrations.md`.

## Adding a new skill

Every skill is a single concise Markdown file (~35–60 lines):

1. Create `skills/em-<name>/SKILL.md` with YAML frontmatter (`name` matching the folder name and a clear `description`), `## Use when`, `## Do not use when`, `## Steps`, and `## Verification checklist`.
2. Add a routing row to [AGENTS.md](AGENTS.md) and an entry to [skills/README.md](skills/README.md) (and [README.md](README.md) if it is a core loop).
3. If the skill uses a new template, add it to `templates/` and list it in [templates/README.md](templates/README.md).
4. Run the validator before opening a PR:
   ```sh
   python3 scripts/check.py --strict
   ```

## Design rules to preserve

- **Zero dependencies**: Plain Markdown, Python 3 stdlib, and POSIX shell only.
- **Agent-agnostic**: Write workflows that work across Codex, Claude Code, Antigravity, Cursor, and plain editors.
- **Privacy & safety first**: Never include real company names, employee names, 1:1 records, or HR data in PRs, issues, or examples. Keep people-record workflows strictly chat/local-only.
- **Evidence discipline**: Preserve `[UNVERIFIED]` tagging, dated sources, and read-only-by-default external tool rules.

## Questions or ideas?

Not sure if an idea fits? Start a quick thread in [GitHub Discussions](https://github.com/sendilkumarn/em-os/discussions) or open a [Skill Proposal](https://github.com/sendilkumarn/em-os/issues/new?template=skill-proposal.yml) before writing anything.
