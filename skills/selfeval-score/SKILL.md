---
name: selfeval-score
description: Scores a self-evaluation report and its goals against a weighted rubric (impact, evidence, alignment, scope and influence, growth, values, balance, forward plan, clarity), calibrates it against the target level's expectations and common top-performer signals, grades this period's goals and the quality of next period's goals, and writes reviews/score.md with a readiness verdict and the top fixes. Use when the user asks to score, rate, grade, benchmark or calibrate a self-evaluation, check if it is ready to submit, or assess goals.
---

# Score the report and the goals

Score what is written, not what the user did. A strong year described weakly scores low; that is the point.

## Inputs

- `answers/*` (the current text), `notes/evidence.md` (labels), `notes/goals.md`.
- `review.toml [review] level` and `target_level`; `materials/` level guide and values, if present.

## Steps

1. **Report score.** Rate each criterion in [RUBRIC.md](RUBRIC.md) 0 to 4 with a one-line reason citing the
   answer and paragraph (O2, S1, B3, F1). Weighted total out of 100.
2. **Level calibration.** With a level guide: one row per expectation of the target level (and the level below),
   Shown, Partial or Gap, citing paragraphs. Without one: use the generic signals in RUBRIC.md.
3. **Goals.** Grade each goal of this period and each draft goal for next period with [GOALS.md](GOALS.md).
4. **Verdict.** Submit at 80 or above with no criterion at 0 or 1; revise at 65 to 79; rework below 65.
5. **Fixes.** The three changes that would raise the score most, each with the criterion it lifts. For every
   Partial or Gap: rewrite if evidence exists (`selfeval-evidence`), otherwise move it into next-year focus or
   list it for the manager to confirm. Never invent evidence to close a gap.

## Output: `reviews/score.md`

```markdown
# Score, <date>, against versions/vN

Verdict: revise (74/100)

| Criterion | Weight | Score 0-4 | Points | Reason |
|---|---|---|---|---|

## Level calibration: <target level>
| Expectation | Where shown | Status |
|---|---|---|

## Goals
| Goal | Status | Evidence | Grade |
|---|---|---|---|

## Top three fixes
1. ...

## Gaps for the manager to confirm
- ...
```

Rescore after every substantial redraft and say what moved. Hand fixes to `selfeval-draft`.
