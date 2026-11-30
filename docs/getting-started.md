# Getting started

## 1. Install

```bash
gh repo clone edwinjosechittilappilly/logbook-annual-review ~/.logbook
~/.logbook/install.sh
```

Check: `ls -l ~/.claude/skills ~/.agents/skills | grep selfeval` lists eight links. Options are in the header of
[install.sh](../install.sh).

## 2. Gather what you have (10 minutes)

None of this is required; each item saves interview questions.

- The form: the exact questions and character or word limits from your HR tool.
- Your goal plan for the period.
- Company values or expected behaviours, with their definitions.
- The level guide for your current and target level.
- Folders where your architecture docs, design docs, specs or slides live.
- Your git usernames and the repositories you worked in; a tracker query for your tickets.
- Feedback, kudos, last year's review, any brag doc.

## 3. First session

Open your agent (Claude Code, Codex, omp) in any folder and say:

> Start my self-evaluation for 2026.

The `selfeval` skill asks where to create the workspace (for example `~/reviews/2026`), creates it, then runs
round 1 of the interview: what the review is for, the form, and where your work lives. Drop files into
`materials/` whenever you like.

## 4. Coming back

Say **"what's next?"**. The agent reads the workspace and picks the step: more interview, evidence, drafting,
review, score, Word report or the submission checklist. See [workflow](workflow.md).

## 5. Submitting

Paste each `answers/*.txt` into its field through a plain-text editor, save as a draft in the HR tool, then
submit. Ask the agent for the final snapshot and the note to your manager.
