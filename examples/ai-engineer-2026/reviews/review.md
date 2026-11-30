# Review, 2026-11-30, against versions/v1

Written by `selfeval-review`. All fixes below were accepted by the user and applied in v2.

check.py: 1 error (the link to `reviews/score.md`, which did not exist yet) and 2 warnings: the hype word
"leveraged" (row 2) and figure 420 in two answers (row 3). Rows 1 and 4 to 7 come from the manual pass.

| # | Answer ¶ | Finding | Severity | Fix applied in v2 |
|---|---|---|---|---|
| 1 | S3 | "I merged 142 pull requests across 6 repositories" is an activity count with no outcome | fix | Cut; the paragraph now ends with what the checked workflow changed |
| 2 | S2 | Hype word "leveraged"; the paragraph says what was learned but not what it changed | fix | Rewritten around the decision it enabled; hype word removed |
| 3 | O2, S1 | Figure 420 appears in two answers | fix | Kept in skills (the gate is the skill); outcome 2 now says "on the evaluation gate" |
| 4 | S1 | "3 regressions" was Reported only | block until confirmed | User confirmed from CI history; evidence E5 now Recorded |
| 5 | B3 | Ends on what I did, not the effect on the team | fix | Adds that deployments no longer wait for me |
| 6 | B1 | "Own the outcome" definition includes "until customers feel the change"; the example stops at incident counts | consider | Adds one clause on what the lower incident count meant for support agents |
| 7 | all | Answers use 25 to 46% of the limit | consider | Kept short: the manager asked for a two-minute read |

Top three fixes: 1, 3, 4.

Claims check: every number in the answers has a row in `notes/evidence.md`; the 38% figure is labelled an
estimate in the text; no colleague names; no revenue or currency claims.
