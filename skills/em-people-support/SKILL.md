---
name: em-people-support
description: Draft growth plans, 30/60/90-day new hire onboarding plans, and coaching/feedback prep while strictly keeping personal records out of git-tracked folders.
---

# People Support, Growth & Onboarding Plans

## Use when
- Drafting a career development / growth plan (`templates/growth-plan.md`).
- Drafting a 30/60/90-day onboarding plan for a new hire (`templates/new-hire-onboarding.md`).
- Structuring constructive, behavior-based feedback (e.g., SBI: Situation–Behavior–Impact) before a coaching conversation.

## Do not use when
- Prepping a routine weekly 1:1 agenda or recap (use `em-one-on-one`).
- Storing official HR records, compensation bands, performance ratings, or PIPs (those belong exclusively in approved HR systems).

## Steps

1. Clarify the artifact needed (growth plan, 30/60/90 onboarding plan, or coaching/feedback prep) and gather the minimum role-level context required (role/level expectations, team systems from `team/README.md`, active initiatives from `projects/README.md` that offer real practice opportunities).
2. Draft using the matching template:
   - **Growth plan (`templates/growth-plan.md`)**: tie the development goal to observable behaviors/outcomes, pair it with real upcoming project/team opportunities, specify concrete manager support (sponsorship, pairing, review, air cover), and define evidence to review at a dated checkpoint.
   - **New hire onboarding (`templates/new-hire-onboarding.md`)**: map week-1 access/walkthroughs/first scoped contribution and realistic 30/60/90 outcomes grounded in `team/README.md` and current systems, plus structured feedback checkpoints (days 14/30/60).
   - **Coaching / feedback prep**: ground every point in observable situations, specific behaviors, concrete impact, and open questions — avoid vague personality labels or unverified hearsay.
3. **Strict privacy boundary**:
   - Return the draft in chat by default, or save to `/local/scratch/` only if explicitly asked.
   - **Never** commit employee-specific plans, names paired with performance assessments, or coaching drafts into git-tracked folders. Remind the user to move the final version into their approved HR or onboarding system.

## Verification checklist
- [ ] Goals and checkpoints use observable behaviors/outcomes rather than vague traits.
- [ ] Opportunities and systems referenced align with `team/README.md` and current team scope.
- [ ] Output stays in chat or gitignored `/local/scratch/` — zero personal data written to tracked files.
