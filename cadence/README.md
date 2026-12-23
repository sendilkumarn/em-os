# Operating Cadence

| When | Ritual | Workspace record |
| --- | --- | --- |
| Start of the week | Confirm outcomes, dependencies, and decisions needed this week | `cadence/YYYY-MM-DD-weekly.md` (Monday date) |
| End of the week | Record changes, carry forward overdue actions, draft stakeholder update | Update the same weekly file |
| End of the quarter | Grade prior commitments, measure actual capacity/toil, capture lessons | `cadence/YYYY-QN-retro.md` |
| Start of the quarter | Agree on outcomes, capacity allocation, and deferred tradeoffs | `cadence/YYYY-QN-plan.md` |

Scaffold new records with `make week`, `make quarter Q=YYYY-QN`, or `make retro Q=YYYY-QN`, or copy from [templates/](../templates/README.md).

## Archiving

At the start of a new year (or once `cadence/` exceeds ~20 files), move prior-year weekly reviews into `cadence/archive/YYYY/` so recent reviews and active quarterly plans remain easy to scan.

For 1:1s and coaching, keep records in your approved notes or HR system (use `/local/scratch/` only for ephemeral local drafts).
