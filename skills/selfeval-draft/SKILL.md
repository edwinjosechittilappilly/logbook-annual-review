---
name: selfeval-draft
description: Drafts self-evaluation answers (business outcomes, skills, behaviors or values, challenges, next-year focus) and goal progress notes from interview notes and the evidence log, then rewrites task-level sentences as impact. Use when writing or restructuring a self-evaluation, performance review or year-end review, or when an answer reads like an activity list.
---

# Draft the answers

## Inputs (read first)

- `review.toml`: each `[[questions]]` entry gives the file (`answers/<id>.txt`), the prompt, the `kind` and the
  number of `items`; `[limits]` gives the length.
- `notes/profile.md`, `notes/goals.md`, `notes/evidence.md`; `materials/values.md` and the level guide if present.
- Missing a story, number or value definition? Ask with `selfeval-interview` format; do not fill the gap yourself.

## Plan before writing

Fill this table in chat and get a yes from the user before drafting:

| Answer | Paragraph | Story | Evidence IDs | Goal it supports |
|---|---|---|---|---|

Order by business weight, not effort: customer and product value first, routine duties as follow-through. Each
story and each number lives in one answer only.

## Rules by kind

| `kind` | Each paragraph carries |
|---|---|
| `outcomes` | The result, your part, the number with its conditions, why it mattered to customers, the product or the company |
| `skills` | The skill, how you built it, where you applied it, what it changed; one sentence on teaching it to others when true |
| `behaviors` | The value's name, a situation, what you did that matches each clause of its definition, the effect on others |
| `challenges` | The obstacle, your decision, what you learned, what you do differently now |
| `focus` | The area, why (level gap, team need), 2 to 3 steps, a partner, then "Success measure:" with a recorded measure and date |
| `free` | Follow the prompt; result first |

## Writing rules

1. First person, plain text. Numbered paragraphs `1.` `2.` `3.` separated by a blank line; no bullets, bold,
   tables or headings when `plain_text = true`.
2. The first sentence of every paragraph is a result someone outside the team would care about. Patterns and
   rewrites in [IMPACT.md](IMPACT.md).
3. Use the space, stay under the limit: aim for 60 to 90% of `[limits]`.
4. No colleague names: "two engineers", "the platform team", "a new hire". Names in `[privacy]` never appear.
5. State the stage and conditions: "in a 6-week pilot", "by my estimate", "in a controlled benchmark".
6. Close an outcome with its effect: start the sentence with a phrase from `emphasis.txt [effects]` (for example
   "As a result") so the Word copy shows it as an "Impact" call-out.
7. Plain words; spell out each acronym once; cut hype words (`check.py` lists them).

## Goal notes

When the form has goals, write `answers/00-goals.md`: one section per goal with its exact title, a first-person
progress note (result first, 2 to 4 sentences) and a one-line "why it matters".

## Finish

1. Run `python3 <selfeval skill>/scripts/check.py <workspace>`; fix every ERROR.
2. Add the answer and paragraph to the "Used in" column of `notes/evidence.md` for every number you used.
3. Hand off to `selfeval-versions` to build and snapshot, then `selfeval-review`.
