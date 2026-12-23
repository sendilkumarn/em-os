---
type: quarterly-plan
quarter: 2026-Q2
owner: "Jordan Lee"
status: agreed
last_reviewed: 2026-04-03
---

# Platform 2026-Q2 Plan

- **Inputs checked**: Q1 operational load log, Org Q2 Roadmap, team-level capacity estimate

## Outcomes

| Outcome | Baseline | Target | Owner | Checkpoint |
| --- | --- | --- | --- | --- |
| Faster production deployments (pilot) | 42m median | <= 25m median across 8 services | Samira Patel | 2026-05-15 |
| Automated canary rollback reliability | Manual intervention required | 100% clean drill pass on pilot services | Samira Patel | 2026-05-15 |

## Capacity & allocation

| Bucket | Planned allocation | Notes / assumptions |
| --- | --- | --- |
| Planned initiatives | 55–60% | Primarily Deployment Pipeline Rollout |
| Operational load & on-call | 15–20% | Matches Q1 average of 18% including incident follow-ups |
| Maintenance & tech debt | 15% | Runner image patching and CI cache hygiene |
| Unplanned buffer | 10% | Absorbs cross-team migration support |

## Commitments and deferred work

| Initiative | Tier | Reason and tradeoff | Linked brief |
| --- | --- | --- | --- |
| Deployment pipeline rollout (8 pilot services) | Committed | Top Q2 developer-velocity goal | [Brief](project-deployment-pipeline.md) |
| Legacy CI runner deprecation | Proposed | Pull in only if pilot completes ahead of schedule | — |
| Frontend static build migration | Deferred | Deferred to Q3 to avoid splitting review/on-call focus | — |

## Dependencies and open decisions

| Dependency or decision | Owner | Needed by | Fallback if missed |
| --- | --- | --- | --- |
| Rollback dashboard v2 | RE Lead | 2026-05-13 | Use existing dashboard for pilot duration |

## Review cadence

Mid-quarter capacity & outcome review scheduled for **2026-05-15**; Q2 retrospective scheduled for **2026-06-29**.
