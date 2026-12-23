# Platform Team Brief

- **Engineering manager**: Jordan Lee
- **Technical lead**: Samira Patel
- **Timezone**: America/New_York
- **Last reviewed**: 2026-05-04
- **Planning horizon**: Q2 2026

## Mandate

Platform owns the CI/CD deployment pipeline, service templates, and deployment developer experience for backend services. Reliability Engineering owns production alert policy and incident paging infrastructure; product engineering teams own service-level tests and runtime SLOs.

## Current outcomes

| Outcome | Metric (baseline -> target) | Target or review date | Owner |
| --- | --- | --- | --- |
| Faster safe production deploys for pilot services | Median approved-change-to-prod time: 42m -> 25m across 8 pilot services | 2026-06-30 | Samira Patel |
| Eliminate manual rollback intervention | Auto-rollback exercised cleanly on >= 2 pilot services | 2026-05-15 | Samira Patel |

## Partners and interfaces

| Partner team | What we coordinate | Where decisions happen |
| --- | --- | --- |
| Reliability Engineering | Rollback dashboards, alert hooks, SEV2 postmortems | Weekly Platform/RE sync |
| Core Product Engineering | Pilot service onboarding and migration timing | `#proj-deploy-pilot` + bi-weekly review |

## Stakeholder communication map

| Audience | What they care about | Cadence & channel | Format / tone |
| --- | --- | --- | --- |
| VP Engineering | Pilot velocity, risk to Q2 goal, cross-team escalations | Weekly Friday in `#eng-leadership` | BLUF, 4 bullets max |
| Reliability & Product leads | Onboarding schedule, dashboard dependencies, asks | Weekly Friday in `#proj-deploy-pilot` | Milestones + asks with dates |

## Operating cadence

- **Monday 9:30 AM**: Weekly priorities & blocker check (`cadence/YYYY-MM-DD-weekly.md`)
- **Wednesday 2:00 PM**: Platform/RE dependency & operations review
- **Friday 3:00 PM**: Close weekly review & send stakeholder update
- **Quarterly**: Retro (`YYYY-QN-retro.md`) followed by capacity-grounded plan (`YYYY-QN-plan.md`)

## Source-of-truth matrix

| Domain | System & link | Authority / notes | Access boundary |
| --- | --- | --- | --- |
| Issue tracking | Linear (`PLAT`) | Owns ticket status and assignees | Engineering |
| Roadmap | Org Roadmap Q2 | Owns committed external dates | Company |
| Metrics / dashboards | Delivery Dashboard | Owns deploy-time and failure-rate metrics | Engineering |
| Incidents / alerts | Incident.io (`deploy-runner`) | Owns incident timelines and severity | Engineering |
| People & 1:1s | Approved HR & 1:1 System | Owns 1:1s, growth plans, reviews, comp | Restricted (never in git) |
