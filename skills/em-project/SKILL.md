---
name: em-project
description: Create, refresh, or archive an engineering initiative brief with measurable success criteria, milestones, risks, dependencies, and synchronized index metadata.
---

# Create, Refresh, or Archive a Project Brief

## Use when
- Starting a new initiative brief under `projects/`.
- Updating milestones, status, risks, or scope on an existing initiative.
- Archiving a completed or cancelled initiative while preserving outcome history.

## Do not use when
- Recording a standalone architectural or process choice with options/tradeoffs (use `em-decision`).
- Planning multi-project quarterly capacity tradeoffs (use `em-quarterly-planning`).

## Steps

1. Read `projects/README.md`, the existing brief (if any), and relevant source notes or tracker records provided by the user. Reuse the existing file for an ongoing initiative rather than creating duplicates.
2. Use `templates/project-brief.md` with accurate YAML frontmatter (`owner`, `status`, `last_verified`, `next_milestone`, `quarter`):
   - Reject vague outcomes ("improve performance"); push for measurable baseline -> target and explicit non-goals.
   - Capture milestones with owners, target dates, status, and concrete evidence of completion.
   - Distinguish agreed dates from proposed dates (`[PROPOSED]`) and flag missing owners or disputed commitments.
3. Cross-link related records in `decisions/` and `operations/`. If a blocking decision is still open, name the decision maker and deadline.
4. Preserve commitment history: when scope, target dates, or status change, append a dated entry to `## Decision & status log` rather than erasing what was previously committed.
5. When asked to save:
   - Write or update `projects/<project-slug>.md`.
   - Sync the corresponding row in `projects/README.md` (`Active initiatives` table, or move to `Archive` with final outcome summary if `status` is `done` or `cancelled`).

## Verification checklist
- [ ] YAML frontmatter matches the row in `projects/README.md` (owner, status, next milestone, last verified).
- [ ] Outcome has a measurable target (or explicitly marks baseline/target as `[UNVERIFIED]`).
- [ ] Prior milestone/scope changes are preserved in `## Decision & status log`.
- [ ] Every risk or dependency names an owner and a mitigation or next check date.
