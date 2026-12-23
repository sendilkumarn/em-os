---
name: em-comms
description: Draft audience-adapted engineering communications including executive briefs, cross-functional partner updates, team announcements, and structured escalation memos.
---

# Audience-Adapted Comms & Escalations

## Use when
- Drafting an executive/leadership status brief, cross-functional partner update, team-wide announcement, or escalation memo from workspace facts.
- Rewriting technical delivery or incident status for a specific audience.

## Do not use when
- Running the full weekly review bookkeeping loop (use `em-weekly-review` first, then `em-comms` if you need multiple audience variants).

## Steps

1. Identify the **audience**, **goal** (inform, align, celebrate, or escalate for a decision), and **channel**. Check `team/README.md` (`Stakeholder communication map`) and `/local/manager-profile.md` (if present) for tone and formatting preferences.
2. Read only the relevant source records (`projects/`, `cadence/`, `decisions/`, `operations/`) and any user-provided updates. Never fabricate numbers, dates, or status — mark gaps `[UNVERIFIED]`.
3. Shape the draft to the audience:
   - **Executive / Leadership**: BLUF (bottom line up front), explicit status (`On track` / `At risk` / `Blocked`), impact on company goals, and any ask or decision needed with a deadline. Cut implementation detail.
   - **Cross-functional partners (Product, Design, Support, GTM)**: customer/launch impact, upcoming handoffs, dependencies needed from them (with owner + date), and fallback plan.
   - **Engineering team**: clear context on *why*, priorities for the period, wins/progress, and systemic blockers being cleared (no individual blame).
   - **Escalation memo**: use `templates/escalation.md` — crisp BLUF, verified facts, 2–3 concrete options with tradeoffs, clear recommendation, decision owner, and default outcome if undecided by the deadline.
4. **Draft-first rule**: always present the message in chat (or `/local/scratch/` if requested) for user review. Never send Slack messages, emails, or external posts without explicit user authorization.

## Verification checklist
- [ ] Opens with the single most important takeaway (BLUF).
- [ ] Every ask names *who* needs to act and *by when*.
- [ ] Audience-appropriate detail level (no internal ticket noise for execs; no private people details anywhere).
- [ ] All dates and metrics trace back to verified workspace records or cited inputs.
