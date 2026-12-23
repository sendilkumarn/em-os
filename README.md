# EM OS

[![Validate EM OS](https://github.com/sendilkumarn/em-os/actions/workflows/validate.yml/badge.svg)](https://github.com/sendilkumarn/em-os/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen.svg)
![Agents](https://img.shields.io/badge/agents-Codex%20%7C%20Claude%20Code%20%7C%20Antigravity%20%7C%20Cursor-black.svg)

> A zero-dependency, Markdown-first operating system for Engineering Managers using AI coding agents.

Keep your team's mandate, initiatives, decisions, operational health, and cadence together so every planning cycle and status update starts from the same durable context. Works out of the box with plain Markdown and copy-pasted notes, or plugs into live tools via optional MCP connectors.

**Prefer Notion?** [EM OS for Notion](https://sendilkumarn.gumroad.com/l/em-os-notion) is the same system as a ready-made template, with linked databases, live alerts and a private hub for 1:1s. There is a free Lite version and paid full versions.

**[Use this template](https://github.com/sendilkumarn/em-os/generate)** · **[Full worked example](examples/platform-team/README.md)** · **[12 EM Skills](skills/README.md)** · **[Share an idea / Discussions](https://github.com/sendilkumarn/em-os/discussions)**

---

## Why EM OS?

Most engineering management context dies in scattered Slack threads, stale docs, and forgotten Friday notes. EM OS gives you—and your AI agent—a durable operating loop built on three principles:

- **Evidence over vibes**: Consequential claims cite dated sources, unconfirmed items are explicitly labeled `[UNVERIFIED]`, and prior commitments are preserved in decision logs instead of silently overwritten.
- **Privacy by construction**: Private 1:1s, coaching prep, and raw transcripts stay in gitignored `/local/` (or your approved HR system). A built-in pre-commit check (`scripts/check.py --staged`) blocks accidental HR/PII leaks before they ever touch git.
- **Zero lock-in**: Plain Markdown, lightweight YAML frontmatter, and Python stdlib scripts. Works with **Codex**, **Claude Code**, **Antigravity**, **Cursor**, or any editor—no SaaS subscription or framework required.

## How the loop fits together

```mermaid
flowchart LR
  Inbox["Raw notes & /local/inbox"] --> Triage["em-triage"]
  Triage --> Projects["projects/ (briefs)"]
  Triage --> Decisions["decisions/ (ADRs)"]
  Triage --> Ops["operations/ (incidents & toil)"]
  Projects --> Weekly["em-weekly-review"]
  Decisions --> Weekly
  Ops --> Weekly
  Weekly --> Comms["em-comms (exec / partner / escalation)"]
  Weekly --> Retro["em-retro (quarterly closeout)"]
  Retro --> Plan["em-quarterly-planning"]
  Plan --> Projects
```

## Before → After (`em-triage`)

<details>
<summary><strong>See how a messy 4-line staff sync turns into structured updates + an exec blurb</strong></summary>

**Input (pasted in chat or dropped in `/local/inbox/`):**
> *"2 pilot services are live on Pipeline v2, median deploy down to 29m (was 42m). RE might slip the rollback dashboard past May 13 — if so we'll use the legacy dashboard. Agreed with RE to stay opt-in until 2 rollback drills pass, revisit May 15. Also remind me to talk to Alex about career level expectations in our 1:1."*

**Output from `em-triage`:**
- **Project update (`projects/deployment-pipeline.md`)**: Updates `last_verified`, logs `42m -> 29m` on 2 pilot services, flags RE rollback dashboard risk with fallback plan.
- **Decision record (`decisions/2026-05-06-keep-pilot-opt-in.md`)**: Captures opt-in vs. default-on options, accepted tradeoff, and `revisit_date: 2026-05-15`.
- **Weekly follow-up (`cadence/2026-05-04-weekly.md`)**: Adds owner + due date (`May 13`) for RE dashboard confirmation.
- **Privacy filter**: Withholds the 1:1 career-level note from tracked files and returns it privately in chat for your approved 1:1 system.

</details>

---

## Quick start

1. **Create your repo**: Click **[Use this template](https://github.com/sendilkumarn/em-os/generate)** (use a **private** repo for your real team workspace), then clone it locally.
2. **Initialize locally** (creates gitignored `/local/` scratch folders and links skills for your agent):
   ```sh
   ./scripts/setup.sh            # links .agents/skills/ (Codex, Antigravity, open standard)
   ./scripts/setup.sh --claude   # also links .claude/skills/ (Claude Code)
   ./scripts/setup.sh --hooks    # also installs the git pre-commit hygiene & privacy hook
   ./scripts/setup.sh --profile  # scaffolds private /local/manager-profile.md
   ```
3. **Onboard your team**: Open this folder in your agent and say:
   > *"Onboard me as the engineering manager for my team."*
   The agent runs [em-onboarding](skills/em-onboarding/SKILL.md) to populate [team/README.md](team/README.md), map your cadence, and optionally set up your private `/local/manager-profile.md`.
4. **Run your weekly loop**: Add an initiative (`make project SLUG=billing-migration`), scaffold your week (`make week`), or paste raw notes and ask your agent to triage them. See [the Platform team example](examples/platform-team.md) and its [multi-file walkthrough](examples/platform-team/README.md).

## Requirements & optional plugins

- **Required (zero plugins)**: Git, Python 3.9+ (stdlib only), and any AI coding agent that reads `AGENTS.md` / `CLAUDE.md` / `.agents/skills/` (**Codex**, **Claude Code**, **Antigravity**, **Cursor**, **Gemini CLI**).
- **Optional MCP servers** *(for pulling live data instead of pasting)*: **Linear**, **Atlassian (Jira/Confluence)**, **GitHub**, **Slack** *(read-only channels)*, **PagerDuty / Incident.io / Datadog**, and **Notion / Google Calendar**.
- **Optional editor plugins**: VS Code/Cursor (*Markdown All in One*, *Markdown Preview Mermaid Support*, *Foam*) or open the folder directly in **Obsidian** (*Dataview* queries YAML frontmatter natively).

See [docs/integrations.md](docs/integrations.md) for the full plugin matrix, safety rules, and `team/README.md` query map.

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

---

## Contributing, ideas & reach out

What's the #1 recurring EM workflow that should be **Skill #13** (hiring loop rubrics, skip-level prep, org-design RFCs, vendor evals)?

- **Share how you use EM OS or ask a question**: Open a thread in [GitHub Discussions](https://github.com/sendilkumarn/em-os/discussions).
- **Propose a new skill or report an issue**: Use the [Skill Proposal](https://github.com/sendilkumarn/em-os/issues/new?template=skill-proposal.yml) or [Bug Report](https://github.com/sendilkumarn/em-os/issues/new?template=bug-report.yml) forms.
- **Contribute a skill, template, or script improvement**: See [CONTRIBUTING.md](CONTRIBUTING.md) — adding a new skill is just one Markdown file plus `make check`.
- **Reach out directly**: Connect with [@sendilkumarn](https://github.com/sendilkumarn) on GitHub if you're using EM OS with your team or want to trade notes on AI-assisted engineering management.

Inspired by the durable context and reusable skills in [jxnl/personal-monorepo-template](https://github.com/jxnl/personal-monorepo-template).
