# Templates

Copy a template or run `scripts/new.py` (via `make`) to scaffold a new record with dated metadata.

## Workspace-tracked records (with YAML frontmatter)

| Template | Destination | Use |
| --- | --- | --- |
| [Team brief](team-brief.md) | `team/README.md` | Team mandate, scope, stakeholder map, cadence, and source-of-truth links |
| [Project brief](project-brief.md) | `projects/<slug>.md` | Initiative outcomes, milestones, dependencies, risks, and decisions |
| [Weekly review](weekly-review.md) | `cadence/YYYY-MM-DD-weekly.md` | Weekly changes, priorities, risks, carried-forward actions, and stakeholder draft |
| [Quarterly plan](quarterly-plan.md) | `cadence/YYYY-QN-plan.md` | Quarterly outcomes, capacity ranges, committed vs. deferred tradeoffs |
| [Quarterly retro](quarterly-retro.md) | `cadence/YYYY-QN-retro.md` | Outcome grading, planned vs. actual capacity/toil, and adjustments |
| [Decision record](decision.md) | `decisions/YYYY-MM-DD-<slug>.md` | Options, rationale, accepted tradeoff, and revisit trigger |
| [Incident follow-up](incident-follow-up.md) | `operations/YYYY-MM-DD-<slug>.md` | Blameless impact summary, systemic conditions, and verified actions |

## Comms & private / local templates

| Template | Where it lives | Use |
| --- | --- | --- |
| [Escalation memo](escalation.md) | Chat draft or `/local/scratch/` | Crisp BLUF escalation with options, recommendation, and decision deadline |
| [Manager profile](manager-profile.md) | `/local/manager-profile.md` *(gitignored)* | Personal timezone, tone/style preferences, and recurring comms preferences |
| [1:1 agenda and recap](one-on-one.md) | Approved notes / HR system | Shared agenda, manager support, and follow-up commitments |
| [Growth plan](growth-plan.md) | Approved HR / career system | Development goal, practice opportunities, support, and evidence |
| [New hire onboarding](new-hire-onboarding.md) | Approved onboarding doc / HR system | First-week setup and 30/60/90-day checkpoints |
