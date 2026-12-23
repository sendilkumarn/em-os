---
name: em-decision
description: Record, refine, or supersede a durable team decision with context, options considered, explicit tradeoffs, and a revisit trigger.
---

# Record or Update a Decision

## Use when
- Capturing a meaningful architectural, product-interface, process, or rollout choice from a meeting, RFC, or Slack thread.
- Updating a `proposed` decision to `accepted`, or superseding an older decision with a newer one.

## Do not use when
- Logging routine task-level implementation choices that belong in a PR or issue tracker.

## Steps

1. Read `decisions/README.md` and check whether an existing decision covers the same area. Read any linked project brief in `projects/` for context.
2. Extract or draft the decision using `templates/decision.md` (`decisions/YYYY-MM-DD-<short-title>.md`):
   - **Context**: dated facts, constraints, and why a decision is needed now.
   - **Options considered**: require at least two genuine options (including "status quo / do nothing" when relevant) with honest upsides and downsides. If the user only states a conclusion, briefly surface the implicit alternative and tradeoff so the rationale stays durable.
   - **Decision and rationale**: state who agreed, the choice made, and the tradeoff explicitly accepted.
   - **Follow-through & revisit trigger**: name affected teams, action owners, and a concrete `revisit_date` or triggering condition.
3. **Superseding an old decision**: never delete the old record. Set the old file's frontmatter `status: superseded`, add a link under `Superseded by`, and update its row in `decisions/README.md`.
4. When asked to save:
   - Write `decisions/YYYY-MM-DD-<short-title>.md`.
   - Add or update its row in `decisions/README.md` (matching `date`, `status`, `owner`, `revisit_date`).
   - Add a back-link in any related project brief under `projects/`.

## Verification checklist
- [ ] At least two viable options and an explicit accepted tradeoff are documented.
- [ ] Frontmatter `status`, `owner`, and `revisit_date` match `decisions/README.md`.
- [ ] Related project briefs link to the decision record.
- [ ] Superseded decisions preserve history and link forward to the replacement.
