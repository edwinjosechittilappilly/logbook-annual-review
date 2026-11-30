---
name: selfeval-evidence
description: Grounds self-evaluation claims and numbers in records (pull requests, reviews, tickets, design and architecture documents, dashboards, release notes, feedback) and labels each as recorded, reported or inference in notes/evidence.md. Use before quoting any number, claiming authorship, adoption, customer or business outcomes, or when the user asks to find evidence or check a claim for a performance review.
---

# Ground the evidence

Find the record behind each story, write one row per claim in `notes/evidence.md`, and keep weak claims out.

## Labels

- **Recorded**: a record was inspected. Cite it (URL, path, ticket ID).
- **Reported**: the user's own statement, no record found. Usable in first person; never dressed up as measured.
- **Inference**: your interpretation. Mark `[INFERENCE]`; never in the answers.

## Where to look

Start with `review.toml [sources]`. Ask with `selfeval-interview` if it is empty.

| Source | What it proves | How |
|---|---|---|
| Document folders (architecture, design, specs, slides) | Authorship, decisions, dates, audiences | List by modified date in the period; read titles, authors, decision sections |
| Git hosts | Delivery, reviews given, lead time | Queries in [QUERIES.md](QUERIES.md) |
| Trackers (Jira, Linear, GitHub Projects) | Scope, ownership, cycle time | Resolved-by-me queries in QUERIES.md |
| Dashboards, benchmarks, eval reports | Before → after numbers | Quote method, environment and the exact value |
| Release notes, changelogs | Stage: released, generally available | Search for the feature name |
| Chat, email, kudos, peer feedback | Influence, behaviors, customer reaction | Ask the user to paste; quote briefly |

Read only what the user pointed to. Do not open personal or HR files they did not name.

## Methods for numbers

- **Before → after**: the same measure, same method, both dates. No baseline, no "improved by".
- **Lead time**: comparable items before and after a change; report the median; name counterexamples.
- **Benchmarks**: quote only reports with method, environment and sample; say "in a controlled benchmark".
- **Estimates**: "by my estimate", with recorded data points in the evidence row.
- **Customer or business outcomes**: need a customer, product or sales record. Without one, state the stage
  ("pilot validated", "integration available"), never the deal or revenue.

## Attribution traps

- A teammate's change built on your design is their change; your part is the design, guidance and review.
- A merged change is not a release; a release is not adoption; adoption is not a business result.
- A closed prototype is not delivery, but stopping it can show judgment.
- Counts of PRs, commits or tickets are activity. Use them only next to the outcome they support.

## Output

One row per claim:

```markdown
| E7 | Cut ticket triage time with the RAG assistant | median 11 min → 4 min, 6-week pilot, 2 support teams | Recorded | dashboard link; pilot report in docs/rag-pilot.md | 01-outcomes ¶1 |
```

Every number in `answers/` must have a row; the "Used in" column must match. Move rejected claims to "Kept out
of the answers" with the reason.
