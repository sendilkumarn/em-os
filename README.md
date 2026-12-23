# EM OS

> A zero-dependency, Markdown-first operating system for Engineering Managers using AI coding agents (Codex, Claude Code, Antigravity, Cursor, and others).

Keep your team's mandate, initiatives, decisions, operational health, and cadence together so every planning cycle and status update starts from the same durable context. Works out of the box with plain Markdown and copy-pasted notes, or plugs into live tools via optional MCP connectors.

## Quick start

1. **Initialize locally** (creates gitignored `/local/` scratch folders and links skills for your agent):
   ```sh
   ./scripts/setup.sh            # links .agents/skills/ (Codex, Antigravity, open standard)
   ./scripts/setup.sh --claude   # also links .claude/skills/ (Claude Code)
   ./scripts/setup.sh --hooks    # also installs the git pre-commit hygiene & privacy hook
   ```
2. **Onboard your team**: Open this folder in your agent and say:
   > *"Onboard me as the engineering manager for my team."*
   The agent runs [em-onboarding](skills/em-onboarding/SKILL.md) to populate [team/README.md](team/README.md), map your cadence, and optionally set up your private `/local/manager-profile.md`.
3. **Run your weekly loop**: Add an initiative (`make project SLUG=billing-migration`), scaffold your week (`make week`), or paste raw notes and ask your agent to triage them. See [the Platform team example](examples/platform-team.md) and its [multi-file walkthrough](examples/platform-team/README.md).

## Workspace map

| Folder | What belongs there |
| --- | --- |
| [team/](team/README.md) | Team mandate, ownership boundaries, stakeholder map, cadence, and source-of-truth links |
| [projects/](projects/README.md) | Active and archived initiative briefs, milestones, dependencies, and risks |
| [cadence/](cadence/README.md) | Weekly reviews, quarterly plans, and quarterly retrospectives |
| [decisions/](decisions/README.md) | Durable decisions (ADRs/RFCs), rationale, tradeoffs, and revisit dates |
| [operations/](operations/README.md) | Incident follow-ups, systemic corrective actions, and recurring operational load |
| [templates/](templates/README.md) | Standardized Markdown templates with lightweight YAML frontmatter |
| [skills/](skills/README.md) | Agent workflows for 12 recurring engineering management loops |
| [scripts/](scripts/) | Zero-dependency CLI helpers for scaffolding, link/index checks, staleness, and privacy guardrails |
| [docs/](docs/integrations.md) | Optional live-tool integration guide (MCP connectors for Linear, Jira, GitHub, Slack, PagerDuty) |
| `/local/` *(gitignored)* | Raw meeting transcripts (`/local/inbox/`), personal style profile (`/local/manager-profile.md`), and ephemeral drafts (`/local/scratch/`) |

## Prompts to try

| Ask your agent | Skill invoked |
| --- | --- |
| *"Onboard me as the engineering manager for the Payments team."* | [em-onboarding](skills/em-onboarding/SKILL.md) |
| *"Triage these raw staff-meeting notes into project updates, decisions, and weekly follow-ups."* | [em-triage](skills/em-triage/SKILL.md) |
| *"Prepare my weekly review for the week of May 4 and draft an exec update."* | [em-weekly-review](skills/em-weekly-review/SKILL.md) |
| *"Turn the current project risks into an escalation memo for VP Engineering."* | [em-comms](skills/em-comms/SKILL.md) |
| *"Create a project brief for the billing migration from these notes."* | [em-project](skills/em-project/SKILL.md) |
| *"Record our decision to keep the rollout opt-in and link it to the pipeline brief."* | [em-decision](skills/em-decision/SKILL.md) |
| *"Summarize this SEV2 postmortem into blameless systemic follow-ups."* | [em-incident-review](skills/em-incident-review/SKILL.md) |
| *"Run our Q2 retrospective and grade our committed outcomes."* | [em-retro](skills/em-retro/SKILL.md) |
| *"Draft the Q3 plan from the Q2 retro, active projects, and these capacity assumptions."* | [em-quarterly-planning](skills/em-quarterly-planning/SKILL.md) |
| *"Prep a shared 1:1 agenda from these three follow-ups."* | [em-one-on-one](skills/em-one-on-one/SKILL.md) |
| *"Help me draft a 30/60/90 onboarding plan for a senior backend hire."* | [em-people-support](skills/em-people-support/SKILL.md) |
| *"Audit the workspace for stale briefs, overdue actions, and decisions due for revisit."* | [em-audit](skills/em-audit/SKILL.md) |

## CLI shortcuts

Run `make help` or invoke the Python stdlib scripts directly (no packages to install):

```sh
make week                              # scaffold this Monday's weekly review
make project SLUG=billing-migration    # create project brief + index row
make decision SLUG=opt-in-rollout      # create dated decision + index row
make incident SLUG=deploy-stall        # create dated incident follow-up + index row
make quarter Q=2026-Q3                 # create quarterly plan
make retro Q=2026-Q2                   # create quarterly retrospective
make profile                           # scaffold private /local/manager-profile.md
make check                             # validate links, frontmatter, index sync, staleness & privacy
```

## Handling people & private information

Use your company's approved systems for private 1:1 records, performance reviews, compensation, PIPs, and HR matters. Never commit identifiable personnel records into git-tracked folders.

- Keep raw transcripts, coaching prep, and personal preferences inside `/local/` (gitignored).
- Run `python3 scripts/check.py --staged` (or install via `./scripts/setup.sh --hooks`) to catch accidental PII/HR terms before committing.
- Copy [one-on-one.md](templates/one-on-one.md), [growth-plan.md](templates/growth-plan.md), and [new-hire-onboarding.md](templates/new-hire-onboarding.md) into your approved notes or HR system once drafted.
