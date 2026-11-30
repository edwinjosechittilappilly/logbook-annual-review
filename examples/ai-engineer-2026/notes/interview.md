# Interview log (selfeval-interview)

Condensed record of the interview that produced `profile.md`, `goals.md` and the Reported rows in `evidence.md`.
Each round shows the gap map or questions the agent asked, the options it offered, and what the user chose.
Everything is fictional.

## Round 1: what unlocks everything else

The workspace was empty apart from `review.toml`, so the agent asked open questions with examples.

```text
Q1. What is this review for?
  1. Annual self-evaluation (recommended: the usual case in November and December)
  2. Mid-year check-in
  3. Promotion case
  4. Something else (type it)
> 1, but my manager mentioned the Staff conversation for next year

Q2. Which form are you filling in?
  1. Paste the questions and limits from your HR tool (recommended: exact wording drives the drafts)
  2. Use the default preset: outcomes, skills, behaviors, next-year focus, 4,000 characters each
  3. Use the simple preset: accomplishments, challenges, growth, goals
  4. Something else (type it)
> pasted -> materials/form.txt (matches the default preset; 4,000 characters; 3 to 5 goals)

Q3. Where does your work live? (choose all that apply; add paths)
  [x] Design or architecture docs: materials/design-docs
  [x] Repositories and git username: northwind/support-assistant, northwind/ai-platform; arivera
  [x] Ticket tracker: Jira project ASSIST
  [x] Dashboards: support assistant dashboard (exported to materials/exports)
  [ ] Brag doc
  [ ] Other (type it)

Q4. Anything else to drop in materials/? goal plan, values, level guide, last review, feedback
> goals.txt, values.md, ladder.md, manager-guidance.txt, feedback.txt
```

The agent then read every file named in round 1 before choosing round 2.

## Gap map after reading

| Topic | Status | From |
|---|---|---|
| Form and limits | Known | `materials/form.txt` |
| Role and level | Known | `review.toml`, `ladder.md` |
| Goals | Partial: plan known, status unknown | `goals.txt` |
| Stories | Partial: 4 candidates from the design docs and the dashboard | `design-docs/`, `exports/` |
| Numbers | Partial: dashboard has before and after values | `assistant-dashboard.md` |
| People and influence | Partial: feedback quotes only | `feedback.txt` |
| Values | Definitions known, examples missing | `values.md` |
| Setbacks, next year, boundaries | Missing | — |

## Round 2: stories (recommendations built from the sources)

```text
Q5. Which of these were yours this year? (choose all that apply)
  [x] Support assistant rollout to all 4 regions: handoff-free chats 18% -> 31% (recommended: largest measured
      customer result, on the dashboard)
  [x] Latency cut from 6.2 s to 1.9 s p95 after hybrid retrieval and caching
  [x] Model routing: cost per conversation down about 38% (design doc says estimate)
  [x] Prompt registry design adopted by the platform team, used by 3 teams
  [ ] Something else (type it)
> all four, plus the evaluation gate and mentoring two new engineers

Q6. For the rollout, what was your part?
  1. Led the technical work end to end (recommended: you authored the retrieval and caching changes)
  2. Built parts of it
  3. Advised another team
  4. Something else (type it)
> 1. Product owned the rollout plan; I owned the assistant's quality, latency and the go/no-go data per region

Q7. The cost figure is an estimate in the design doc. How should we state it?
  1. "about 38% by my estimate, from 4 weeks of billing before and after" (recommended: matches the record)
  2. Leave the number out
  3. Something else (type it)
> 1
```

## Round 3: people and influence

```text
Q8. Who did you grow, and what can they do now? (choose all that apply)
  [x] Two engineers who joined in Q2 now run model deployments alone (recommended: the September feedback quote)
  [x] LLM evaluation workshops for other teams
  [ ] Something else (type it)
> 4 workshops, about 45 people from 3 teams; no record except the calendar invites

Q9. Did a decision outside your team change because of your work?
  1. Platform team accepted and built the prompt registry (recommended: the design doc records it)
  2. Product dropped the fine-tuning plan after your write-up (from the October feedback quote)
  3. Both
  4. Something else (type it)
> 3
```

## Round 4: values, setbacks, next year, boundaries

```text
Q10. Which story best shows "Be candid"?
  1. Stopping the fine-tuning experiment and telling Product before they planned around it (recommended: the
     October quote names it)
  2. Reporting the quality dip during model routing
  3. Something else (type it)
> 1

Q11. Where do you want to grow next year? (choose up to 3)
  [x] Lead technical direction across teams (recommended: first Staff expectation you have the least evidence for)
  [x] Present to senior leaders (recommended: Staff expectation with no evidence yet)
  [x] Measure business results, not only feature delivery
  [ ] Something else (type it)

Q12. Names and terms to keep out of the answers?
> colleagues Priya, Marco, Dana; the codename Project Falcon. Saved in review.toml [privacy]
```

Exit check passed after round 4. Handed off to `selfeval-evidence`.
