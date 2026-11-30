# Evidence log

Maintained by `selfeval-evidence`. Every number and claim in `answers/` has a row here. Fictional.

Labels:

- **Recorded**: a record was inspected (PR, ticket, doc, dashboard, release note, message, test report).
- **Reported**: your own statement; no record found yet. Usable in first person, never dressed up as measured.
- **Inference**: an interpretation. Mark `[INFERENCE]`; keep it out of the answers.

| ID | Claim | Number (before → after, conditions) | Label | Source | Used in |
|---|---|---|---|---|---|
| E1 | Assistant rolled out to all support regions; I owned quality, latency and go/no-go data | handoff-free chats 18% → 31%, 4 regions, 8-week phased rollout | Recorded | [dashboard](../materials/exports/assistant-dashboard.md) | 01-outcomes ¶1 |
| E2 | Hybrid retrieval and response cache | p95 latency 6.2 s → 1.9 s | Recorded | [dashboard](../materials/exports/assistant-dashboard.md) | 01-outcomes ¶1 |
| E3 | Answers rated helpful more often | thumbs-up 61% → 74%, sample of rated answers | Recorded | [dashboard](../materials/exports/assistant-dashboard.md) | not used (one result per paragraph) |
| E4 | Evaluation gate runs on every prompt or model change | 420 graded questions | Recorded | [model routing doc](../materials/design-docs/model-routing.md); 23 merged changes in [PR export](../materials/exports/merged-prs.md) | 02-skills ¶1 |
| E5 | The gate caught regressions before release | 3 regressions | Recorded | [CI history](../materials/exports/eval-gate-history.md) | 02-skills ¶1 |
| E6 | Routing simple intents to a smaller model | cost per conversation about 38% lower; estimate from 4 weeks of billing before vs after; traffic mix changed slightly | Recorded | [model routing doc](../materials/design-docs/model-routing.md) | 01-outcomes ¶2 |
| E7 | Quality held during routing | graded quality 4.31 → 4.29 of 5, tolerance 0.05 | Recorded | [model routing doc](../materials/design-docs/model-routing.md) | 01-outcomes ¶2 |
| E8 | Prompt registry design accepted and built by the platform team | 3 teams use it | Recorded | [prompt registry doc](../materials/design-docs/prompt-registry.md) | 01-outcomes ¶3 |
| E9 | Prompt changes ship more often | monthly → weekly since August | Recorded | [prompt registry doc](../materials/design-docs/prompt-registry.md) | 01-outcomes ¶3 |
| E10 | Two engineers now run deployments alone | 2 engineers | Reported | user; supported by a [feedback](../materials/feedback.txt) quote | 03-behaviors ¶3 |
| E11 | LLM evaluation workshops | 4 workshops, about 45 people, 3 teams | Reported | user (calendar invites not exported) | 02-skills ¶1 |
| E12 | Stopped own fine-tuning experiment; Product dropped the plan before committing to it | — | Recorded | [feedback](../materials/feedback.txt) | 03-behaviors ¶2 |
| E13 | Runbook and alerts cut serious incidents | sev 2+ incidents 5 in H1 → 1 in H2 | Recorded | [dashboard](../materials/exports/assistant-dashboard.md) | 03-behaviors ¶1 |
| E14 | Reviews given across teams | 211 reviews, 4 teams | Recorded | [PR export](../materials/exports/merged-prs.md) | not used (activity count) |
| E15 | The experiment ran 3 weeks before I stopped it | 3 weeks | Reported | user | 03-behaviors ¶2 |

## Kept out of the answers

| Item | Reason |
|---|---|
| Support cost savings in currency | No finance record; the user does not want to claim it |
| 142 merged pull requests | Activity count; outcomes carry the story |
| Thumbs-up rate (E3) | Strong, but one result per paragraph keeps outcome 1 readable; available if the manager asks |
| Colleague names, project codename | Privacy list in `review.toml` |
