---
name: selfeval
description: Runs an annual self-evaluation end to end, from the first question to a Word report for your manager. Sets up a private review workspace, works out the next step from what is already there, and hands off to the interview, evidence, drafting, Word, review, scoring and versioning skills. Use when the user wants to write, start, continue or ask "what's next" on a self-evaluation, self-assessment, self-review, performance review, annual review, year-end review or appraisal.
---

# Self-evaluation

You draft; the user decides. Every claim comes from the user or a record they point to; nothing is invented.

## Workspace

One folder per review period, outside any public repository. Create it once:

```bash
python3 <this skill>/scripts/init_workspace.py ~/reviews/2026            # questions: outcomes, skills, behaviors, focus
python3 <this skill>/scripts/init_workspace.py ~/reviews/2026 --preset simple   # accomplishments, challenges, growth, goals
```

| Path | Holds | Written by |
|---|---|---|
| `review.toml` | Form questions, limits, sources, privacy list, Word theme and font | init, then interview |
| `materials/` | What the user drops in: form, goal plan, values, level guide, feedback | the user |
| `notes/profile.md`, `notes/goals.md` | Interview notes: role, day to day, stories, goals | `selfeval-interview` |
| `notes/evidence.md` | Every claim and number, labelled recorded, reported or inference | `selfeval-evidence` |
| `answers/<id>.txt` | Plain text pasted into the form; `answers/*.md` for goal notes | `selfeval-draft` |
| `emphasis.txt`, `docx/` | Emphasis phrases; Word copies and `report.docx` | `selfeval-docx` |
| `reviews/` | `review.md` findings, `score.md` scores | `selfeval-review`, `selfeval-score` |
| `versions/vN/` | Frozen snapshot after every accepted edit | `selfeval-versions` |
| `notes/manager-note.md` | Short note sent with the submission | template from init; filled by `selfeval` at submission |

Scripts live in this skill's `scripts/` folder; other selfeval skills call them from here. Python 3.11+;
`build_docx.py` and `sync_docx.py` run with `uv run` (they need python-docx).

## What's next

Read the workspace, then take the first row that applies. Say which row and why in one line.

| State | Next |
|---|---|
| No `review.toml` | Ask where to create the workspace; run `init_workspace.py`; then `selfeval-interview` |
| Profile, goals or sources thin; form questions unknown | `selfeval-interview` (it asks only for what is missing) |
| Stories without evidence IDs; numbers without a baseline or source | `selfeval-evidence` |
| An answer file missing | `selfeval-draft` |
| Word copies edited by hand, or the user pasted edited text | `selfeval-versions` (sync first, then snapshot) |
| Answers newer than `reviews/review.md` | `selfeval-review` |
| No `reviews/score.md`, or it is older than the answers | `selfeval-score` |
| Score below the submit line | Back to `selfeval-draft` with the top three fixes |
| Ready | `selfeval-docx`, snapshot `--name final`, then the submission checklist |

After any edit to `answers/`: run `check.py`, rebuild Word copies, snapshot. Never leave an edit unversioned.

## Principles

1. **Read before you ask.** Materials and source folders first; interview only for gaps.
2. **Evidence before prose.** No number, customer, revenue, launch or adoption claim without a row in `notes/evidence.md`.
3. **Result first.** Each paragraph opens with what changed and for whom, then how, then why it mattered.
4. **One story, one home.** Outcomes carry the result, skills the capability, behaviors the conduct, focus the plan.
5. **Name your part.** Led, designed, built, reviewed, mentored. Credit teams without naming colleagues.
6. **State the stage.** Prototype, pilot, merged, released, adopted. Drafts are "drafted", never "filed".
7. **Private by default.** The workspace stays local or in a private repository.

## Submission checklist

- [ ] `check.py` passes; `reviews/score.md` at or above the submit line, or the user accepted the gaps
- [ ] Goal titles match the HR tool exactly
- [ ] Each answer pasted from `answers/*.txt` through a plain-text editor; character counts match the form's
- [ ] Saved as a draft first; many HR tools do not let you recall a submitted form
- [ ] Final snapshot: `snapshot.py -m "As submitted" --name final`
- [ ] Note to the manager drafted from `notes/manager-note.md`, with the Word report attached if they want it
