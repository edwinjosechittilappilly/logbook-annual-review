# Evaluation gate: CI history, 2026 (fictional export)

Runs of the evaluation gate that blocked a release, from the CI job's history.

| Date | Change | Gate result | Outcome |
|---|---|---|---|
| 2026-04-17 | Prompt change: shorter return-policy answers | Graded quality 4.12 < 4.25 threshold | Blocked; prompt revised and passed on 2026-04-18 |
| 2026-06-03 | Model version upgrade | Order-status questions regressed (tool call skipped) | Blocked; upgrade pinned until the tool schema was fixed |
| 2026-09-11 | Routing step to 50% traffic | Quality on store-hours questions below tolerance | Blocked; routing rule narrowed, passed on 2026-09-15 |

3 regressions blocked before release.
