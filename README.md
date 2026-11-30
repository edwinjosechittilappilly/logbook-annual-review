<div align="center">

<img src="docs/assets/readme/banner.svg" alt="Logbook: your year, written up. Agent skills that interview you, ground every claim, draft, review and score your annual self-evaluation, then build the Word report for your manager. Works with Claude Code, Codex and omp." width="100%">

### Your annual self-evaluation, drafted with an agent that asks before it writes

Interview, evidence, draft, review, score, Word report. Every edit kept as a version.

<p>
  <a href="LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/badge/license-Apache--2.0-blue"></a>
  <img alt="Python 3.11+" src="https://img.shields.io/badge/python-3.11%2B-3776AB?logo=python&amp;logoColor=white">
  <img alt="Works with Claude Code, Codex, omp" src="https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20omp-6366F1">
  <img alt="8 skills" src="https://img.shields.io/badge/skills-8-22D3EE">
  <img alt="Private by default" src="https://img.shields.io/badge/data-stays%20local-34D399">
</p>

[Why](#why-logbook) · [Skills](#skills) · [Workflow](#workflow) · [Install](#install) · [Example](#example) ·
[Docs](#documentation)

</div>

---

## Why Logbook

Most self-evaluations are written the night before, from memory, as a list of tasks. Logbook turns the year's
records into a review your manager can read in two minutes.

- **Asks only what it cannot find.** The agent reads your goal plan, design and architecture folders,
  repositories, trackers and feedback first. Then it interviews you about the gaps, 3 to 5 questions a round,
  each with a recommended answer, alternatives and a free-text option.
- **No claim without a record.** Every number and outcome gets a row in an evidence log, labelled recorded,
  reported or inference. Revenue, adoption and launch claims need a record or they stay out.
- **Written like a top performer, checked like a sceptic.** Result-first paragraphs, one story per answer, your
  part named. `check.py` catches limits, colleague names, HR-unsafe formatting, hype and repeated numbers; a
  100-point rubric scores the report and calibrates it against your target level.
- **Your edits survive.** A snapshot after every accepted change. Edit the Word copy or the HR form by hand and
  the agent syncs it back, so the next iteration builds on your wording.
- **Generic.** Any company, role, HR tool or level system: you bring the form, values and level guide.

## Skills

<p align="center">
  <img src="docs/assets/readme/skills.svg" alt="Logbook skills. Gather: interview (reads docs first, asks about gaps with a recommended answer, options and free text), evidence (labelled claims from PRs, docs and tickets), workspace (selfeval router). Write: draft (result first), review (check.py plus manual pass), score (rubric out of 100, level calibration, goal grades). Ship: Word report (colour or black and white), versions (snapshot per edit), manual edits synced back." width="100%">
</p>

| Skill | Use it to |
|---|---|
| `selfeval` | Start or continue a review: creates the workspace, picks the next step, runs the submission checklist |
| `selfeval-interview` | Fill gaps in what the agent knows about your role, day to day, goals, wins, growth and next year |
| `selfeval-evidence` | Ground claims in PRs, reviews, tickets, design docs and dashboards; label each |
| `selfeval-draft` | Draft the answers and goal notes; turn activity into impact |
| `selfeval-docx` | Paste-safe plain text; Word copies and `report.docx` in a colour or mono theme; PDF |
| `selfeval-review` | Find overclaiming, repetition, privacy leaks, tone problems and limit breaches |
| `selfeval-score` | Score the report out of 100, calibrate against your target level, grade the goals |
| `selfeval-versions` | Snapshot every edit; sync hand edits from Word or the HR form; compare and restore |

Details: [docs/skills.md](docs/skills.md).

## Workflow

<p align="center">
  <img src="docs/assets/readme/workflow.svg" alt="Workflow: interview, evidence, draft, review, score, Word, final. A revise verdict loops back to the draft with the top three fixes. Draft, review, Word and final each write a snapshot to versions; hand edits in Word or the HR form are synced back into versions." width="100%">
</p>

Open your agent anywhere and say **"Start my self-evaluation"**, or **"what's next?"** when you come back. The
`selfeval` skill reads the workspace and picks the step.

## Install

```bash
# The repository is private: `gh auth login` with an account that can read it
gh repo clone edwinjosechittilappilly/logbook-annual-review ~/.logbook
~/.logbook/install.sh --dry-run     # preview: changes nothing
~/.logbook/install.sh               # link the skills
```

The installer links the eight skills into `~/.claude/skills` (Claude Code) and `~/.agents/skills` (Codex, omp,
Pi and other Agent Skills readers). `--target claude` or `--target agents` picks one, `--copy` copies instead of
linking, `--uninstall` removes only what it installed. Update with `git -C ~/.logbook pull`.

Scripts need Python 3.11+; Word copies need [uv](https://docs.astral.sh/uv/) (it fetches `python-docx` on first
use).

## Example

[examples/ai-engineer-2026](examples/ai-engineer-2026/README.md) is a complete workspace for a fictional AI
engineer, generated with these skills: materials, the interview log with its options, the evidence log, four
versions (draft, review fixes, a synced Word edit, final), the review, the score and the Word report.

## Documentation

| Page | Covers |
|---|---|
| [Getting started](docs/getting-started.md) | Install, first session, what to prepare |
| [Workflow](docs/workflow.md) | Each step, what it reads and writes, when to loop back |
| [Workspace and review.toml](docs/workspace.md) | Folder layout and every setting |
| [Skills](docs/skills.md) | What each skill does and its triggers |
| [Privacy](docs/privacy.md) | Where your data lives and what to keep out |
| [Contributing](AGENTS.md) | Repository map, commands, rules |

## Privacy

Your workspace holds your performance data. It stays on your machine, or in a private repository you choose;
Logbook's scripts make no network calls. Keep workspaces out of this repository.

Apache-2.0. [Changelog](CHANGELOG.md).
