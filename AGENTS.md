# AGENTS.md

Instructions for coding agents working on the Logbook repository itself. The skills it ships are in `skills/`.

## Map

| Path | What |
|---|---|
| `skills/<name>/SKILL.md` | One Agent Skill each; reference files beside it, loaded on demand |
| `skills/selfeval/scripts/` | All scripts. Standard library only, except `build_docx.py` and `sync_docx.py` (python-docx via PEP 723 and `uv run`) |
| `skills/selfeval/templates/` | Workspace presets and note templates copied by `init_workspace.py` |
| `examples/ai-engineer-2026/` | A complete fictional workspace; `make smoke` checks and builds it |
| `docs/` | User docs; `docs/assets/readme/build.py` generates the README SVGs |
| `tests/` | `unittest`; temporary workspaces; no network |
| `install.sh` | Links or copies skills into `~/.claude/skills` and `~/.agents/skills` |

## Commands

```bash
make test       # unit tests
make lint       # ruff check + ruff format --check + shellcheck
make smoke      # installer in a scratch HOME; example passes check.py and builds
make check      # all three: the pre-push gate
make images     # regenerate the README SVGs
```

## Rules

- Generic only: no employer, HR product, level system or person is assumed. Company specifics arrive through
  `review.toml` and `materials/`.
- One source of truth per fact: the workspace layout lives in `skills/selfeval/SKILL.md`, `review.toml` keys in
  `docs/workspace.md`, the scoring rubric in `skills/selfeval-score/RUBRIC.md`. Link, do not restate.
- `SKILL.md` stays under about 100 lines; move detail into a reference file the skill links to.
- A script change that alters output needs a test that fails without it.
- Example data is fictional; keep its numbers consistent between `materials/`, `notes/evidence.md` and `answers/`.

## Definition of done

`make check` passes; docs and the CHANGELOG updated when behaviour or a setting changes.
