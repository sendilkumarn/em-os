---
type: decision
date: 2026-05-06
owner: "Jordan Lee"
status: accepted
revisit_date: 2026-05-15
related: "project-deployment-pipeline.md"
---

# Keep Deployment Pipeline Rollout Opt-In Through Pilot

- **Source / discussion link**: Platform/RE Weekly Sync (2026-05-06), Linear `PLAT-104`
- **Superseded by**:

## Context

Two pilot services are live on Pipeline v2, and an April 28 canary lock stall ([incident follow-up](incident-2026-04-28-deploy-stall.md)) showed that automated rollback paths have not yet been exercised under production load.

## Options considered

| Option | Upside | Downside / risk |
| --- | --- | --- |
| **Opt-in enrollment until 2 rollback drills pass** | Limits blast radius while rollback tooling matures | Slower adoption curve; requires active coordination with pilot teams |
| Default-on migration for all 8 pilot services immediately | Faster progress toward Q2 target | Exposes 6 additional teams to untested rollback paths |

## Decision and rationale

Platform and Reliability Engineering agreed to keep enrollment **opt-in** until automated rollback has been exercised cleanly on two live services and the 15-minute canary lock TTL is deployed. We accepted ~1 week of slower onboarding in exchange for lower operational risk.

## Follow-through & revisit trigger

- **Affected teams**: Platform, Reliability Engineering, Pilot Service Owners.
- **Revisit trigger**: Revisit at the **2026-05-15** pilot review once 2 rollback exercises and the lock TTL verification are complete.
