---
name: em-audit
description: Audit the engineering manager workspace for stale project briefs, overdue follow-ups, decisions due for revisit, broken links, index drift, and accidental private data in tracked files.
---

# Workspace Hygiene & Health Audit

## Use when
- Doing a periodic hygiene check (weekly or monthly) to prevent stale docs and silently dropped commitments.
- Before quarterly planning, a handoff, or pushing changes to a shared team repository.

## Do not use when
- Reviewing a single week's delivery updates (use `em-weekly-review`).

## Steps

1. Run the deterministic validator first if shell execution is available:
   ```sh
   python3 scripts/check.py
   ```
   (Use `--stale-days N` if the team's threshold differs from 14 days.) If shell execution is unavailable, perform the same checks manually across `team/`, `projects/`, `cadence/`, `decisions/`, and `operations/`.
2. Review every finding and group the report by actionability:
   - **Privacy / guardrails (fix immediately)**: any potential HR, compensation, PIP, or 1:1 data detected in tracked files.
   - **Overdue commitments**: open follow-ups in the latest weekly review or `operations/` past their due date, or missing owners.
   - **Decisions due for revisit**: `accepted` decisions in `decisions/` whose `revisit_date` has passed or is within 7 days.
   - **Stale briefs**: active projects in `projects/` whose `last_verified` date is older than the threshold, or `done`/`cancelled` briefs still sitting in the active table.
   - **Structural drift**: broken relative links, missing YAML frontmatter, or files missing from `projects/README.md`, `decisions/README.md`, or `operations/README.md`.
   - **Archive candidates**: prior-year weekly reviews in `cadence/` ready to move to `cadence/archive/YYYY/`.
3. Present a concise, prioritized action list with concrete next steps. Do not silently modify briefs or fabricate verification dates — only apply structural fixes (like index sync or archiving) when the user asks.

## Verification checklist
- [ ] Ran `scripts/check.py` (or audited all five tracked folders directly).
- [ ] Clearly separates blocking privacy/structural errors from staleness warnings.
- [ ] Never updates `last_verified` dates without fresh evidence from the user or an authoritative source.
