---
type: project
owner: "Samira Patel"
status: on-track
last_verified: 2026-05-08
next_milestone: 2026-05-15
quarter: 2026-Q2
---

# Deployment Pipeline Rollout

- **Source links**: Linear Epic `PLAT-104`, Delivery Dashboard (`pilot-v2`), [Opt-in rollout decision](decision-opt-in-pilot.md), [April 28 deploy stall follow-up](incident-2026-04-28-deploy-stall.md)

## Outcome and scope

Reduce median time from approved PR to completed production deployment from **42 minutes to 25 minutes** across 8 pilot backend services by **2026-06-30** without increasing rollback recovery time.

- **In scope**: Pipeline runner v2, automated canary rollback hook, onboarding 8 pilot services.
- **Out of scope (deferred to Q3)**: Frontend static builds, mandatory org-wide migration.

## Milestones

| Milestone | Owner | Target date | Status | Evidence of completion |
| --- | --- | --- | --- | --- |
| First 2 pilot services live | Samira Patel | 2026-05-04 | Done | Delivery Dashboard (2026-05-08): 29m median |
| Rollback dashboard validated | RE Lead | 2026-05-13 | At risk | Sign-off comment in `PLAT-142` |
| Enroll 2 additional services (4 total) | Samira Patel | 2026-05-15 | On track | Services deploying via v2 with green rollback drill |
| Full 8-service pilot at <= 25m median | Samira Patel | 2026-06-30 | On track | 14-day rolling median in Delivery Dashboard |

## Risks and dependencies

| Risk or dependency | Impact | Owner | Mitigation or next check |
| --- | --- | --- | --- |
| New rollback dashboard from Reliability Engineering slips past May 13 | Delays automated visibility for next 2 services | RE Lead | Fallback: use legacy rollback dashboard for pilot; check 2026-05-13 |
| Canary lock timeout from April 28 incident | Could pause deploys as concurrency rises | Samira Patel | 15m lock TTL shipping by 2026-05-12 before expanding to 4 services |

## Open decisions and next actions

- **2026-05-15 (Jordan Lee)**: Pilot expansion gate — decide whether to expand from 4 to 8 services or stay opt-in ([decision record](decision-opt-in-pilot.md)).

## Decision & status log

- **2026-05-08**: Verified 29m median deploy time on first 2 services; flagged RE rollback dashboard dependency.
- **2026-05-06**: Agreed with RE to keep rollout opt-in until 2 rollback drills complete.
- **2026-04-28**: Added canary lock TTL prerequisite following SEV2 deploy stall.
