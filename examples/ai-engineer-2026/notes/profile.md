# Profile

Written by `selfeval-interview` from [the interview](interview.md). Fictional. Unsure facts are marked `(confirm)`.

## Review

- Type: annual self-evaluation; Staff (L6) conversation expected next year
- Form and limits: see `review.toml` (4 questions, 4,000 characters each, 3 to 5 goals)
- Manager's stated preferences: tie to goals, real dashboard numbers, customer or support-team change, readable
  in two minutes, show cross-team work ([guidance](../materials/manager-guidance.txt))
- Deadline: 2026-12-12

## Role and context

- Title, level, team, product: Senior AI Engineer (L5), Support Assistant team, Customer AI group; the
  AI assistant in the online store's help centre
- Time in role and at the company: 2 years in role, 3 at the company
- What the team is measured on: share of chats resolved without a human handoff, answer quality, cost per
  conversation, availability
- Company priorities the work feeds: lower support cost per order; faster answers for customers

## Day to day

| Share of time | Activity | Who depends on it |
|---|---|---|
| 45% | Building retrieval, tools and evaluation for the assistant | Support assistant team |
| 20% | Design and reviews (211 reviews across 4 teams) | Support assistant, platform, search teams |
| 15% | Data and quality: evaluation runs, go/no-go reports per region | Product, support operations |
| 10% | Mentoring and workshops | Two new engineers; three teams |
| 10% | On-call for AI services | Support operations |

- What would slow down if away for a month: go/no-go quality calls for releases; evaluation-gate changes;
  routing tuning

## Top stories

| # | Story | Your part | Result | Stage | Evidence |
|---|---|---|---|---|---|
| S1 | Assistant rollout to all 4 support regions | Led quality, latency, go/no-go data; Product owned the plan | Handoff-free chats 18% → 31% | Released, measured | E1 |
| S2 | Hybrid retrieval and response cache | Designed and built | p95 latency 6.2 s → 1.9 s; thumbs-up 61% → 74% | Released, measured | E2, E3 |
| S3 | Evaluation gate in CI | Designed and built; support team wrote half of the questions | 420 graded questions on every prompt or model change; 3 regressions caught before release | Released | E4, E5 |
| S4 | Model routing | Designed, built, ran the rollout | Cost per conversation about 38% lower (estimate); quality within 0.05 | Released, estimate | E6, E7 |
| S5 | Prompt registry design | Proposed and designed; platform team built it | 3 teams use it; prompt changes weekly instead of monthly | Adopted | E8, E9 |
| S6 | Mentoring and workshops | Paired; ran workshops | 2 engineers run deployments alone; 4 workshops, about 45 people, 3 teams | Reported | E10, E11 |
| S7 | Fine-tuning experiment stopped | Ran it, stopped it, wrote it up | Product dropped the plan before committing a quarter to it | Recorded in feedback | E12 |
| S8 | On-call runbook and alerts | Wrote them | Sev 2+ incidents 5 in H1 → 1 in H2 | Measured | E13 |

## People and influence

- Mentoring: two engineers who joined in Q2 now run model deployments without help (S6)
- Talks and workshops: 4 LLM evaluation workshops for 3 teams (S6)
- Decisions others made: platform team built the registry (S5); Product dropped fine-tuning (S7)

## Growth

- Skills: evaluation design for LLM features (graders, test sets, tolerances); retrieval engineering (hybrid
  search, caching); cost-aware model routing
- AI tools in daily work: coding assistant for tests and refactors; every change goes through review and the
  evaluation gate

## Values

| Value | Example | Evidence |
|---|---|---|
| Own the outcome | Took the go/no-go data per region, which nobody owned | E1 |
| Raise the bar | Evaluation gate others now use through the registry | E4, E8 |
| Build together | Mentoring and workshops; registry designed with the teams it affects | E8, E10, E11 |
| Be candid | Stopped own fine-tuning experiment and told Product early | E12 |

## Setbacks and limits

- Fine-tuning for intent classification did not beat the prompt baseline after 3 weeks; stopped (S7)
- The cost figure is an estimate: traffic mix changed slightly over the comparison window

## Next year

- Aspirations: Staff (L6). Gaps against the level guide: direction across several teams, results measured in
  business metrics, presenting to senior leaders
- Support needed: a cross-team technical lead role for the shared AI platform; a slot at the quarterly
  leadership review

## Boundaries

- Names and confidential terms to keep out: recorded only in `review.toml` `[privacy]`, which `check.py` enforces.
- Where your documents, repositories and trackers live: recorded only in `review.toml` `[sources]`.
- Claims you do not want to make: no support-cost savings in currency (no finance record)
- Tone and style preferences: plain and direct; UK spelling. From the v3 Word edit: prefers concrete delivery
  verbs ("rolled out") over "took" in lead sentences
