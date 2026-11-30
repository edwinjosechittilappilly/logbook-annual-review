---
name: selfeval-review
description: Critically reviews self-evaluation answers before submission - overclaiming, unsupported numbers, repetition across answers, task-level sentences, privacy (colleague and confidential names), tone, readability and length limits - using check.py plus a manual pass, and writes findings to reviews/review.md. Use before submitting a self-evaluation or performance review, after a redraft, or when the user asks to review, proofread, sanity-check or tighten their answers.
---

# Review the answers

Run the script, then read every sentence as a sceptical manager would. Fix nothing silently: list findings,
agree fixes with the user, then edit.

```bash
python3 <selfeval skill>/scripts/check.py <workspace>
```

ERROR lines block submission (over the limit, a private name, rich formatting, a broken link). WARN lines need a
decision: fix, or note why it stays.

## 1. Claims

For every sentence in `answers/`, find its row in `notes/evidence.md`.

| Risk | Fix |
|---|---|
| Team result written as yours alone | Name your part: proposed, designed, led, reviewed |
| Reported claim presented as measured | First person and plain; no recorded number attached to it |
| Estimate written as a measurement | "By my estimate", with data points in the evidence row |
| Prototype, pilot or merged change written as released or adopted | State the stage |
| Revenue, deals, customer counts without a record | Remove, or "supported the sales pursuit" |
| Drafts (papers, patents, proposals) written as filed, published or approved | "Drafted" |

## 2. Shape

- Every paragraph's first sentence is a result. Read only first sentences: do they tell the year's story?
- No activity lists. Rewrite with [the impact patterns](../selfeval-draft/IMPACT.md) or cut.
- One story, one home; one number, one answer (`check.py` flags repeats).
- The count of paragraphs matches what each question asks for.

## 3. Balance and tone

- At least one honest limit, open risk or lesson; not more than one per answer.
- Credit to others without names; no blame.
- Confident, plain, first person. No hype words, no hedging chains ("helped to support the effort to").

## 4. Privacy

- No colleague names, confidential customers or internal code names (`[privacy]` in `review.toml`).
- Nothing copied from documents the user did not clear for this audience.

## 5. Output

Write `reviews/review.md`:

```markdown
# Review, <date>, against versions/vN
check.py: 0 errors, 3 warnings (listed below with decisions)

| # | Answer ¶ | Finding | Severity (block, fix, consider) | Proposed fix |
|---|---|---|---|---|

Top three fixes: ...
```

After the user accepts fixes, edit `answers/`, rerun `check.py`, then `selfeval-versions` (build and snapshot)
and `selfeval-score`.
