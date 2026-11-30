# Interview topics

Read only the section for the round you are running. Each question lists where its answer goes, how to build
the recommended option, and when to skip it.

## 1. Role and context

| Question | Saved to | Recommended option from | Skip if |
|---|---|---|---|
| Official title, level, team, product? | `review.toml [review]`, profile | job description, HR export, email signature | in `review.toml` |
| How long in this role and at the company? | profile | last review, résumé | known |
| What is your team measured on this year (launches, KPIs, SLAs, revenue targets)? | profile | goal plan, team OKR doc, roadmap | goal plan says it |
| Which company or org priorities does your work feed? | profile | strategy deck, all-hands notes, roadmap | known |
| What does your manager want from this review (format, focus, length)? | profile | `materials/manager-guidance.txt` | file exists |

## 2. Day to day

| Question | Saved to | Recommended option from | Skip if |
|---|---|---|---|
| How does a typical week split? Offer splits like 50% build / 20% design / 15% reviews / 15% support | profile table | commit, review and meeting counts from sources | — |
| What recurs: on-call, releases, reviews, customer calls, interviews? | profile | tracker labels, calendar series | — |
| Who depends on you, and for what? | profile | review requests, mentions, ownership files | — |
| What would stop or slow down if you were away for a month? | profile | the above | — |

## 3. Goals

| Question | Saved to | Recommended option from | Skip if |
|---|---|---|---|
| Paste your goal plan, or confirm the one in `materials/goals.txt` | `notes/goals.md` | materials | — |
| For each goal: exceeded, met, partial, missed, or changed? | goals | stories matched to each goal | — |
| Which 3 goals have your strongest stories? | goals | story-to-goal match count | form has no goals |
| Any goal that changed mid-year, and why? | goals | — | — |

## 4. Stories

Offer candidate stories found in sources as a multi-select ("Which of these were yours this year?"). Then, one
story per round:

| Question | Why |
|---|---|
| What was the problem, and what was at stake? | Context a manager can repeat |
| What was your part: owned, led, designed, built, reviewed, advised? | Attribution |
| What was the key decision or trade-off you made? | Judgment, level signal |
| What changed, for whom? Before → after, if there is a number | Impact |
| What stage is it at: prototype, pilot, merged, released, adopted, measured? | Honesty about stage |
| Where is the record (PR, doc, ticket, dashboard), and who can confirm? | Evidence row |

## 5. Numbers

Offer the number types that fit the story: time saved, latency, cost, quality (eval scores, defect rate,
incidents), adoption (teams, users, calls), delivery (lead time, release cadence), scope (services, models,
customers). For each: baseline, after, how measured, conditions (benchmark, estimate, sample).

## 6. People and influence

| Question | Recommended option from |
|---|---|
| Who did you mentor or onboard, and what can they do now? | review comments, pairing tickets |
| Which reviews or design critiques changed the outcome? | review threads |
| Talks, docs, workshops: audience and what happened after? | slides and doc folders |
| Decisions other teams made because of your work? | design docs, meeting notes |
| Disagreements you resolved, and how? | — |

## 7. Growth

| Question | Recommended option from |
|---|---|
| Which skills did you build, and where did you apply them? | new technologies in repositories and docs |
| Courses, certifications, conference talks? | `materials/` |
| How do you use AI tools in your work, and with what checks? | repository config, the user's workflow |

## 8. Values or behaviors

Paste or confirm the company's values with definitions (`materials/values.md`). For each value the form asks
about, offer the two stories that best show it and ask which fits. Check every clause of the definition, not just
the label. Ask for feedback received that names the behavior (quotes, kudos).

## 9. Setbacks and limits

What did not work, what you changed, what is still open. One honest limit makes the rest believable.

## 10. Next year

| Question | Options to offer |
|---|---|
| Where do you want to grow? | gaps against the target level guide; the user's stated ambitions |
| Which 3 focus areas? | open items from stories, level gaps, team roadmap |
| For each: steps, partner, measure, date? | — |
| What support do you need from your manager? | stretch project, talk slot, training budget, scope change |

## 11. Boundaries

Colleague names and confidential customers or projects to keep out (save to `review.toml [privacy]`), claims
not to make, tone (plain, confident, modest), language and spelling variant.
