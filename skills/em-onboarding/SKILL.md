---
name: em-onboarding
description: Set up this engineering manager workspace for a new manager or team, including the team brief, stakeholder map, source-of-truth links, initial cadence, and optional private manager profile.
---

# Engineering Manager Onboarding

## Use when
- Setting up the workspace for the first time for a manager or team.
- Re-scoping a team's mandate, partners, cadence, or source links after a reorg.

## Do not use when
- Onboarding a new individual hire onto the team (use `em-people-support`).

## Steps

1. Read `README.md`, `team/README.md`, and `cadence/README.md`. Preserve any existing team context instead of wiping it.
2. Gather the minimum context needed to make the setup useful:
   - Team name, manager, tech lead, and timezone.
   - Mandate and clear boundaries (what the team owns vs. adjacent teams).
   - 2–3 current measurable outcomes, key partner teams, and primary stakeholder audiences.
   - Where authoritative facts live (issue tracker, roadmap, dashboards, incidents, HR/1:1 system).
   - Ask only targeted questions for missing details that would change the initial structure; do not interrogate the user with a long form.
3. Draft `team/README.md` using `templates/team-brief.md` and adapt `cadence/README.md` to the team's actual rituals. Label unverified metrics or dates as `[UNVERIFIED]`.
4. Offer to scaffold a private `/local/manager-profile.md` (gitignored, from `templates/manager-profile.md`) to capture personal communication tone and preferences without committing them.
5. Propose the first initiative to track under `projects/` and give the user a ready-to-paste prompt for their first weekly review.
6. Write files only when setup/saving is requested. If the user also asks to create an initial project brief, follow `skills/em-project/SKILL.md`.

## Verification checklist
- [ ] `team/README.md` distinguishes team-owned systems from partner-owned systems.
- [ ] Every source in the source-of-truth matrix names what facts it owns and its access boundary.
- [ ] No private HR, compensation, or individual performance details appear in tracked files.
- [ ] Assumptions and missing targets are explicitly marked.
