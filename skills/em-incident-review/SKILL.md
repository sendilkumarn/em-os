---
name: em-incident-review
description: Turn an incident timeline or postmortem into a blameless engineering management follow-up with systemic actions, verification criteria, and capacity impact.
---

# Incident Follow-up & Operational Review

## Use when
- Turning a SEV1/SEV2/SEV3 incident timeline or postmortem into tracked management follow-ups under `operations/`.
- Logging recurring operational toil or unplanned load patterns into `operations/README.md`.

## Do not use when
- Writing real-time incident status comms during an active outage (keep those in the incident tool; use `em-comms` if drafting a stakeholder summary).

## Steps

1. Read `operations/README.md`, `team/README.md`, and any linked project brief affected by the incident.
2. Treat the official incident record/timeline as authoritative for timestamps and customer impact. Never invent metrics or root causes not supported by evidence.
3. Draft using `templates/incident-follow-up.md` (`operations/YYYY-MM-DD-<short-title>.md`):
   - **Blameless framing**: focus on system, tooling, observability, and process conditions — never attribute blame to individuals.
   - **Evidence hygiene**: separate confirmed contributing conditions from unresolved open questions.
   - **Systemic corrective actions**: push back on weak actions like "be more careful" or "remind engineers to check"; replace with durable guardrails (automated checks, alerts, circuit breakers, runbooks), each with an owner, due date, and concrete **verification criterion**.
   - **Capacity & communication**: explicitly call out if corrective work displaces current sprint or quarterly commitments, and list partner teams needing an update.
4. When asked to save:
   - Write `operations/YYYY-MM-DD-<short-title>.md`.
   - Add or update the row in `operations/README.md` (and log any systemic toil pattern under `## Recurring operational load & toil`).
   - Flag any overdue or high-impact actions so they flow into the next weekly review.

## Verification checklist
- [ ] Language is strictly blameless and cites the official incident record.
- [ ] Confirmed conditions and open questions are separated.
- [ ] Every corrective action has an owner, due date, and measurable verification check.
- [ ] Frontmatter matches the `operations/README.md` index row.
