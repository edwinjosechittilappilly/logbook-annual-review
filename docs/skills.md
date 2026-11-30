# Skills

Each skill is a folder under [skills/](../skills) with a `SKILL.md` (Agent Skills format: front matter with
`name` and `description`, then instructions) and reference files the agent opens only when a step needs them.
Scripts live in `skills/selfeval/scripts/`.

| Skill | Triggers | Reference files | Scripts it runs |
|---|---|---|---|
| [selfeval](../skills/selfeval/SKILL.md) | start, continue, "what's next", submit | `templates/` | `init_workspace.py` |
| [selfeval-interview](../skills/selfeval-interview/SKILL.md) | not enough context, "interview me", "ask me questions" | `TOPICS.md` | — |
| [selfeval-evidence](../skills/selfeval-evidence/SKILL.md) | before quoting numbers or outcomes, "find evidence" | `QUERIES.md` | — |
| [selfeval-draft](../skills/selfeval-draft/SKILL.md) | write or restructure answers, activity lists | `IMPACT.md` | `check.py` |
| [selfeval-docx](../skills/selfeval-docx/SKILL.md) | Word, report, PDF, colours, fonts, pasting | — | `build_docx.py` |
| [selfeval-review](../skills/selfeval-review/SKILL.md) | review, proofread, tighten, before submitting | — | `check.py` |
| [selfeval-score](../skills/selfeval-score/SKILL.md) | score, rate, calibrate, ready to submit?, goals | `RUBRIC.md`, `GOALS.md` | — |
| [selfeval-versions](../skills/selfeval-versions/SKILL.md) | after any edit, "I edited the Word file", compare, restore | — | `snapshot.py`, `sync_docx.py`, `build_docx.py` |

## Scripts

| Script | Needs | Does |
|---|---|---|
| `init_workspace.py` | Python 3.11+ | Creates a workspace from a preset; never overwrites |
| `check.py` | Python 3.11+ | Limits, privacy terms, plain-text formatting, hype words, claims needing records, repeated figures and phrases, broken links |
| `build_docx.py` | `uv run` (python-docx) | Word copy per answer and `report.docx`; colour or mono theme; refuses to overwrite hand edits |
| `sync_docx.py` | `uv run` (python-docx) | Rebuilds answer text from edited Word copies; dry run by default |
| `snapshot.py` | Python 3.11+ | Copies answers and up-to-date Word copies to the next version; logs source and message |

`workspace.py` is the shared reader for `review.toml`.
