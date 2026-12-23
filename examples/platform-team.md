# Platform Team Example

This fictional reference shows how one initiative flows from the team brief to a project brief, decision record, incident follow-up, weekly review, and quarterly plan.

For the **full multi-file example** (matching the exact YAML frontmatter and structure used in a live workspace), see [examples/platform-team/](platform-team/README.md).

## Team brief

The Platform team owns the deployment pipeline and the developer experience of shipping backend services. Reliability Engineering owns production alert policy. By June 30, Platform wants to bring the median time from an approved change to a completed production deployment from 42 minutes to 25 minutes for its eight pilot services. The delivery dashboard owns timing data and the issue tracker owns delivery status.

## Project brief

**Deployment pipeline rollout** ([full brief](platform-team/project-deployment-pipeline.md))

- Owner is the Platform technical lead.
- Status as of May 8, 2026 is `on-track` for the eight-service pilot.
- The next milestone is enrolling two more services by May 15.
- Reliability Engineering needs to validate the rollback dashboard by May 13. The Platform technical lead will use the existing dashboard for the pilot if the replacement slips.

## Decision record

**Keep the rollout opt-in through the pilot** ([full decision](platform-team/decision-opt-in-pilot.md))

On May 6, Platform and Reliability Engineering agreed to use opt-in enrollment until rollback had been exercised on two services. This limits the number of teams exposed to failures while the rollout procedure is new. Platform will revisit the decision during the May 15 pilot review.

## Incident follow-up

**Pipeline deploy queue stall** ([full follow-up](platform-team/incident-2026-04-28-deploy-stall.md))

On April 28, a stuck canary lock paused deployments for 38 minutes (SEV2). Follow-up actions add a 15-minute lock TTL and automated alert before scaling beyond four pilot services.

## Weekly review

**Week of May 4, 2026** ([full weekly review](platform-team/weekly-2026-05-04.md))

Two services joined the pilot. Median deployment time for those two services was 29 minutes. Measurements for the other six services are pending.

| Action | Owner | Due |
| --- | --- | --- |
| Confirm the new rollback dashboard is ready for pilot use | Reliability Engineering lead | 2026-05-13 |
| Enroll two additional services | Platform technical lead | 2026-05-15 |
| Review the rollback exercises and decide on expanding enrollment | Platform manager | 2026-05-15 |

### Stakeholder update draft

Two services are now on the new pipeline, with a median deployment time of 29 minutes (down from 42 minutes). We expect to add two services next week. Reliability Engineering, please confirm the new rollback dashboard by May 13 so we can use it in the May 15 expansion review.
