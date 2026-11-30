# Example: a 2026 self-evaluation for an AI engineer

A complete workspace produced with the selfeval skills, from the first interview question to the submitted
version. Alex Rivera, the company, the colleagues and every number are fictional.

**Role:** Senior AI Engineer (L5) on a support-assistant team at an online retailer, aiming for Staff (L6).
**Form:** outcomes, skills, behaviours, next-year focus; 4,000 characters each; 3 to 5 goals.

## Read in this order

| Step | Skill | File |
|---|---|---|
| 1. Materials the user dropped in | — | [materials/](materials/) (form, goal plan, values, level guide, design docs, exports) |
| 2. Interview: round 1, gap map, then rounds with recommended options | `selfeval-interview` | [notes/interview.md](notes/interview.md) |
| 3. Profile and goals from the interview | `selfeval-interview` | [notes/profile.md](notes/profile.md), [notes/goals.md](notes/goals.md) |
| 4. Every claim and number, labelled | `selfeval-evidence` | [notes/evidence.md](notes/evidence.md) |
| 5. First draft | `selfeval-draft` | [versions/v1/answers/](versions/v1/answers/) |
| 6. Review of v1, fixes applied in v2 | `selfeval-review` | [reviews/review.md](reviews/review.md) |
| 7. Score of v2 against the rubric and the Staff level | `selfeval-score` | [reviews/score.md](reviews/score.md) |
| 8. The user's Word edit synced back as v3 | `selfeval-versions` | [versions/README.md](versions/README.md) |
| 9. Word copies, the combined report (colour theme) and its PDF | `selfeval-docx` | [docx/report.docx](docx/report.docx), [docx/report.pdf](docx/report.pdf) |
| 10. Submitted version and the note to the manager | `selfeval` | [versions/final/](versions/final/), [notes/manager-note.md](notes/manager-note.md) |

<p align="center"><img src="report-preview.png" alt="First page of the example report: eyebrow line, title, blue summary subtitle and meta line, then upper-case blue section headings with a rule, bold numbered lead sentences, bullets, bold results, italic qualifiers and Impact call-outs" width="80%"></p>

## How the versions moved

```mermaid
flowchart LR
  v1["v1 draft<br/>source: agent"] -->|"review: 6 fixes"| v2["v2<br/>source: reviewer"]
  v2 -->|"score 86/100: submit"| v3["v3<br/>source: word"]
  v3 -->|"pasted back from the HR portal"| final["final<br/>source: hr-tool"]
```

Compare any two versions:

```bash
diff -u versions/v1/answers/02-skills.txt versions/v2/answers/02-skills.txt
```

## Rebuild it yourself

From the repository root:

```bash
python3 skills/selfeval/scripts/check.py examples/ai-engineer-2026
uv run skills/selfeval/scripts/build_docx.py examples/ai-engineer-2026 --out /tmp/alex-docx
```
