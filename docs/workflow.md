# Workflow

The `selfeval` skill holds the routing table; this page explains each step's inputs and outputs.

| Step | Skill | Reads | Writes | Done when |
|---|---|---|---|---|
| Set up | `selfeval` | — | the workspace from a preset | `review.toml` exists |
| Interview | `selfeval-interview` | `materials/`, `[sources]` folders and repositories | `notes/profile.md`, `notes/goals.md`, `review.toml` | the interview's exit check passes |
| Evidence | `selfeval-evidence` | records in `[sources]`, `materials/exports/` | `notes/evidence.md` | every story has evidence IDs; every number a baseline and source |
| Draft | `selfeval-draft` | notes, values, level guide | `answers/*.txt`, `answers/00-goals.md` | `check.py` has no errors |
| Versions | `selfeval-versions` | `answers/`, `docx/` | `versions/vN/`, `versions/README.md` | after every accepted edit |
| Review | `selfeval-review` | answers, evidence | `reviews/review.md` | the user accepted or rejected each finding |
| Score | `selfeval-score` | answers, evidence, goals, level guide | `reviews/score.md` | verdict "submit", or the user accepts the gaps |
| Word | `selfeval-docx` | answers, `emphasis.txt`, `[docx]` | `docx/*.docx`, `docx/report.docx` | builds without warnings |
| Submit | `selfeval` | everything | `versions/final/`, `notes/manager-note.md` | the checklist is ticked |

## Loops

- **Verdict "revise" or "rework"** from [selfeval-score](../skills/selfeval-score/SKILL.md): back to drafting
  with the top three fixes.
- **Missing story or number** while drafting: a short interview round on that gap only.
- **Hand edits** in Word or the HR form: `selfeval-versions` syncs them into `answers/`, snapshots with the right
  source, and records the preference so later drafts keep it.

## Progressive interview

Round 1 asks three things (purpose, form, where your work lives). The agent reads everything named there, shows
a gap map, then asks the most valuable gap next. Each question offers a recommended answer built from your
material, two to four alternatives and a free-text option. A worked log is in
[the example](../examples/ai-engineer-2026/notes/interview.md).
