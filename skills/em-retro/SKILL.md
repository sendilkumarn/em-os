---
name: em-retro
description: Run an end-of-quarter engineering retrospective to grade committed outcomes, compare planned vs. actual capacity and operational load, and feed lessons into next quarter's plan.
---

# Quarterly Retrospective & Closeout

## Use when
- Closing out a quarter before running `em-quarterly-planning` for the next quarter.
- Auditing whether a quarter's capacity assumptions matched reality.

## Do not use when
- Running a sprint-level tactical retro (keep lightweight) or drafting forward commitments (use `em-quarterly-planning`).

## Steps

1. Read `cadence/YYYY-QN-plan.md`, all linked briefs in `projects/`, relevant weekly reviews in `cadence/`, and `operations/README.md` for the quarter being closed.
2. Grade every originally committed outcome honestly using `templates/quarterly-retro.md`:
   - Classify each as `Hit`, `Partial`, `Missed`, or `Deprioritized`.
   - Cite dated evidence (metrics, launch dates, decision records) rather than subjective impressions; flag missing measurements as `[UNVERIFIED]`.
   - Explain *why* systemically (scope growth, dependency slip, unplanned ops load, under-estimated complexity) without blaming individuals.
3. Reconcile **planned vs. actual capacity**:
   - Compare the planned allocation buckets from `cadence/YYYY-QN-plan.md` against actual incidents, toil (`operations/README.md`), and unplanned escalations.
   - Produce concrete adjusted allocation ranges to feed directly into next quarter's plan.
4. Capture **Keep / Change / Inputs to next quarter**, including any deferred items or decisions that should be reopened and any completed projects ready to archive in `projects/README.md`.
5. When asked to save, write `cadence/YYYY-QN-retro.md`.

## Verification checklist
- [ ] Every committed outcome from `cadence/YYYY-QN-plan.md` is accounted for (none silently omitted).
- [ ] Grades are backed by dated evidence or explicitly marked `[UNVERIFIED]`.
- [ ] Planned vs. actual capacity highlights unplanned/operational load so next quarter's plan is realistic.
- [ ] Identifies finished initiatives ready to move to `projects/README.md` Archive.
