# Changelog

All notable changes are recorded here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- Eight skills: `selfeval` (workspace and routing), `selfeval-interview` (progressive interview with recommended
  options and free text), `selfeval-evidence`, `selfeval-draft`, `selfeval-docx`, `selfeval-review`,
  `selfeval-score` (report rubric, level calibration, goal grading) and `selfeval-versions` (snapshots and
  syncing hand edits).
- Scripts: `init_workspace.py` (default and simple presets), `check.py`, `build_docx.py` (colour or mono theme,
  combined `report.docx`), `sync_docx.py`, `snapshot.py`.
- `install.sh`: links or copies the skills into `~/.claude/skills` and `~/.agents/skills`; dry run and uninstall.
- Fictional example workspace for an AI engineer, from interview to submitted version.
- Docs: getting started, workflow, workspace and `review.toml`, skills, privacy; generated README images.
