---
name: em-weekly-review
description: Prepare an engineering manager's weekly review using project briefs, operational follow-ups, decisions due for revisit, and prior open actions.
---

# Weekly Review

## Use when
- Starting a week (confirming priorities, risks, and decisions needed) or closing a week (recording changes, carrying forward actions, and drafting a short update).

## Do not use when
- Drafting a standalone executive memo, escalation, or multi-audience comms pack (use `em-comms`).
- Re-planning quarterly capacity or outcomes (use `em-quarterly-planning`).

## Steps

1. Resolve the target Monday date (`YYYY-MM-DD`) in the team's timezone (check `team/README.md` or `/local/manager-profile.md` if present).
2. Read only what is in scope:
   - `team/README.md` and `cadence/README.md`
   - The previous weekly review in `cadence/` (to carry forward unresolved actions)
   - Active briefs in `projects/`
   - Open items in `operations/README.md` and decisions approaching `revisit_date` in `decisions/README.md`
   - Any dated tracker/dashboard/notes inputs provided by the user (or read-only MCP queries if configured and authorized)
3. Synthesize using `templates/weekly-review.md` (including YAML frontmatter):
   - **Changes since last week**: concrete deltas (shipped, slipped, scope/date changes) with dated source links. Mark stale or conflicting status `[UNVERIFIED]` and name the next check.
   - **This week's priorities**: outcome-oriented rows with owner and concrete checkpoint.
   - **Risks, operational load, and decisions needed**: surface delivery blockers, open incident actions, and decisions past or near their revisit date.
   - **Follow-ups**: carry forward every unresolved item from last week with its *original* due date; explicitly tag overdue items (`OVERDUE`) and missing owners (`MISSING OWNER`).
   - **Stakeholder update draft**: if requested, lead with the outcome, state the next milestone, and end with specific asks (owner + date), tailored to the named audience.
4. When asked to save, create or update `cadence/YYYY-MM-DD-weekly.md`. Preserve earlier notes recorded during that same week rather than overwriting history.

## Verification checklist
- [ ] YAML frontmatter (`week_of`, `team`, `reviewed_on`) uses `YYYY-MM-DD` dates.
- [ ] No unresolved action from last week was silently dropped.
- [ ] Every consequential status claim cites a dated source or is labeled `[UNVERIFIED]`.
- [ ] Stakeholder draft excludes private people details and internal jargon inappropriate for the audience.
