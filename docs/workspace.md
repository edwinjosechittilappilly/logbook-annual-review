# Workspace and review.toml

One folder per review period, created by `init_workspace.py` from a preset. The folder layout and which skill
writes each file are in [the selfeval skill](../skills/selfeval/SKILL.md#workspace).

## Presets

| Preset | Questions | Limits |
|---|---|---|
| `default` | Business outcomes, skills, behaviours or values, next-year focus | 4,000 characters each |
| `simple` | Accomplishments, challenges, growth, goals | 400 words each |

Replace the questions with your form's wording; the interview does this when you paste the form.

## review.toml

| Section | Key | Meaning |
|---|---|---|
| `[review]` | `period`, `name`, `role`, `level`, `target_level`, `manager`, `due`, `hr_tool` | Context for drafting, scoring and the report header |
| | `summary` | Optional one-line summary of the year, shown as the report subtitle |
| `[limits]` | `chars`, `words` | Per-answer limits; 0 means none. `check.py` fails an answer over either |
| | `plain_text` | `true` when answers are pasted into a web form: markdown, bullets and tabs are errors |
| `[sources]` | `document_folders` | Local folders with architecture docs, design docs, specs, slides |
| | `repositories`, `git_handles` | Code you worked on and your usernames |
| | `trackers`, `other` | Ticket queries, dashboards, wikis, release notes |
| `[privacy]` | `private_names`, `excluded_terms` | Never allowed in answers; `check.py` fails on whole-word matches |
| `[docx]` | `theme` | `color` (accent headings, labels, table headers) or `mono` (black only) |
| | `accent` | Hex colour for the color theme, default `0B5CAD` |
| | `font`, `size` | Font and size for the Word copies; default Arial 10 pt |
| `[[questions]]` | `id` | Answer file name: `answers/<id>.txt` |
| | `kind` | `outcomes`, `skills`, `behaviors`, `challenges`, `focus` or `free`; selects drafting rules |
| | `title` | Short section heading in the Word report, e.g. "Business outcomes"; the prompt then appears below it |
| | `prompt` | The question exactly as the form asks it; the Word heading when there is no `title` |
| | `items` | How many examples the question asks for; `check.py` warns on fewer numbered paragraphs |

## Other files

- `emphasis.txt`: phrases the Word build emphasises; sections documented in
  [selfeval-docx](../skills/selfeval-docx/SKILL.md#emphasis-emphasistxt).
- `answers/*.md`: pages built into Word as well, such as goal progress notes.
- `versions/README.md`: one row per snapshot with date, source and what changed.
