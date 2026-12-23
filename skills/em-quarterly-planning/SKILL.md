---
name: em-quarterly-planning
description: Draft or revise an engineering team's quarterly plan with measurable outcomes, realistic capacity allocations, dependencies, and explicit deferred tradeoffs.
---

# Quarterly Planning

## Use when
- Drafting a new quarterly plan (`cadence/YYYY-QN-plan.md`).
- Revisiting quarterly commitments mid-quarter after a staffing, priority, or operational load shift.

## Do not use when
- Grading a completed quarter's outcomes and actuals (run `em-retro` first, then feed it here).

## Steps

1. Read `team/README.md`, `projects/README.md`, `operations/README.md`, the latest weekly review, the prior quarter's retrospective (`cadence/YYYY-QN-retro.md` if available), and any existing draft for the target quarter.
2. Establish realistic team-level capacity *before* committing initiatives:
   - Budget explicitly for operational load, on-call, maintenance/tech debt, and an unplanned buffer using ranges where uncertain (grounded in `operations/README.md` and prior retro actuals).
   - Keep capacity assumptions at the **team level** — never expose private individual leave or HR details in shared plans.
3. Draft using `templates/quarterly-plan.md`:
   - Define measurable outcomes with baseline, target, owner, and mid-quarter checkpoint. Mark missing baselines `[UNVERIFIED]`.
   - Classify initiatives clearly into **Committed**, **Proposed**, and **Deferred**, stating what gets cut or delayed if a proposed item is pulled in.
   - List cross-team dependencies and open decisions with owners, needed-by dates, and a fallback if missed.
4. Keep `status: draft` until the user confirms the plan is agreed. When revising an already-agreed plan, preserve what was originally agreed and highlight the delta explicitly.
5. When asked to save, write or update `cadence/YYYY-QN-plan.md`.

## Verification checklist
- [ ] Capacity explicitly budgets for ops/on-call, maintenance, and unplanned work (not 100% feature allocation).
- [ ] Deferred work is named explicitly so stakeholders see the real tradeoff.
- [ ] Every cross-team dependency has an owner, needed-by date, and fallback plan.
- [ ] Team-level capacity only; zero individual HR/leave details included.
