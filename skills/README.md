# Skills

Open this workspace in any AGENTS.md-compatible coding agent (Codex, Claude Code, Antigravity, Cursor, Gemini CLI) and ask in plain language. [AGENTS.md](../AGENTS.md) routes each request to the right workflow.

| Skill | When to use | Example prompt |
| --- | --- | --- |
| [em-onboarding](em-onboarding/SKILL.md) | Set up a new manager or team | *"Onboard me as the manager of the Platform team."* |
| [em-triage](em-triage/SKILL.md) | Route raw meeting notes, transcripts, or Slack dumps | *"Triage these raw staff-meeting notes into workspace updates."* |
| [em-weekly-review](em-weekly-review/SKILL.md) | Run weekly review and carry forward actions | *"Review the week of May 4 and flag overdue items."* |
| [em-comms](em-comms/SKILL.md) | Draft exec, partner, team, or escalation comms | *"Draft an escalation memo to VP Eng on the rollback delay."* |
| [em-project](em-project/SKILL.md) | Create, refresh, or archive a project brief | *"Create a project brief for the billing migration."* |
| [em-decision](em-decision/SKILL.md) | Record, update, or supersede a durable decision | *"Record our decision to keep the pilot opt-in."* |
| [em-incident-review](em-incident-review/SKILL.md) | Turn a postmortem into blameless systemic follow-ups | *"Summarize SEV2-412 into operational follow-ups."* |
| [em-quarterly-planning](em-quarterly-planning/SKILL.md) | Draft or revise quarterly outcomes & capacity | *"Draft Q3 around these outcomes and 20% ops load."* |
| [em-retro](em-retro/SKILL.md) | Close out a quarter and grade commitments | *"Run our Q2 retrospective from the plan and briefs."* |
| [em-one-on-one](em-one-on-one/SKILL.md) | Prep a shared 1:1 agenda or clean recap | *"Prep a shared 1:1 agenda from these follow-ups."* |
| [em-people-support](em-people-support/SKILL.md) | Draft growth plans, 30/60/90 onboarding, or coaching prep | *"Draft a 30/60/90 plan for a senior backend hire."* |
| [em-audit](em-audit/SKILL.md) | Check staleness, overdue actions, index drift, and privacy | *"Audit the workspace and tell me what needs attention."* |

## Skill picker setup (Codex, Antigravity, Claude Code)

Run `./scripts/setup.sh` from the workspace root to link all skills into `.agents/skills/` (the cross-agent standard used by Codex, Antigravity, and others):

```sh
./scripts/setup.sh            # links .agents/skills/em-*
./scripts/setup.sh --claude   # also links .claude/skills/em-* for Claude Code
```

Once linked, you can invoke workflows directly via your agent's skill picker (e.g., `$em-weekly-review` or `/em-weekly-review`) or keep using ordinary language via [AGENTS.md](../AGENTS.md).
