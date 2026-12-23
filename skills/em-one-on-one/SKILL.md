---
name: em-one-on-one
description: Prepare a shared engineering manager 1:1 agenda or recap from authorized notes and follow-ups while keeping private people records out of git.
---

# Prepare or Recap a 1:1

## Use when
- Preparing a shared 1:1 agenda from recent follow-ups, project context, or topics the user pastes.
- Turning raw 1:1 notes into a concise recap with agreed commitments.

## Do not use when
- Drafting formal performance reviews, PIPs, or compensation docs (keep strictly in approved HR systems).
- Drafting a structured growth plan or 30/60/90 onboarding plan (use `em-people-support`).

## Steps

1. Use only the topics, prior commitments, and specific sources the user provides or explicitly authorizes. Default to a **shared agenda** suitable for both participants unless the user specifies otherwise.
2. For an **agenda** (using `templates/one-on-one.md`):
   - Leave space at the top for the engineer's topics.
   - Prioritize 2–4 high-value open questions rather than a long status checklist (status belongs in the tracker).
   - Surface prior commitments due for check-in and concrete support the manager can offer.
3. For a **recap**:
   - Clearly separate **agreed commitments** (with owner and check-in date) from **open ideas / parking lot** items still under discussion.
   - Keep tone constructive, factual, and free of private manager reflections or formal HR judgments.
4. **Output boundary**: Return the draft in chat by default. Write to `/local/scratch/` only if explicitly requested; **never** create or commit 1:1 records inside git-tracked workspace folders.

## Verification checklist
- [ ] Agenda invites dialogue (open questions) rather than turning the 1:1 into a ticket status readout.
- [ ] Agreed actions have an explicit owner and check-in date (or are flagged as needing one).
- [ ] No private performance evidence, compensation, or HR information is written to tracked files.
