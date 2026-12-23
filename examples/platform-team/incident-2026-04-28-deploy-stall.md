---
type: incident-follow-up
incident_id: "INC-412"
date: 2026-04-28
severity: SEV2
owner: "Samira Patel"
status: open
next_review: 2026-05-13
---

# Incident Follow-up: Deploy Queue Stall on Canary Lock

- **Official incident record**: Incident.io `INC-412` (2026-04-28)

## Impact and recovery

Backend deployments on Pipeline v2 paused for **38 minutes** (14:12–14:50 UTC) affecting 2 pilot services. No customer-facing traffic outage occurred; recovery completed after clearing the stale lock manually.

## Contributing conditions

- **Confirmed conditions**: A worker terminated mid-canary without releasing its distributed lock; the lock had no TTL, and queue-age alerting fired only after 30 minutes.
- **Open questions**: Confirm whether legacy Pipeline v1 shares the same lock storage keyspace (owner: Samira Patel, check by 2026-05-11).

## Systemic corrective actions

| Action | Owner | Due | How we will verify it | Status |
| --- | --- | --- | --- | --- |
| Add 15-minute TTL + heartbeat renewal to canary locks | Samira Patel | 2026-05-12 | Fault-injection test killing worker mid-canary auto-recovers in <= 15m | In progress |
| Lower queue-age page threshold from 30m to 10m | RE Lead | 2026-05-13 | Synthetic alert drill triggers page in staging | Open |

## Capacity & communication

- **Capacity impact**: Absorbed inside Q2's 15–20% operational load budget; no slip to the 2026-06-30 pilot target.
- **Communication**: Shared reviewed findings with Reliability Engineering and pilot service leads on 2026-05-01.
