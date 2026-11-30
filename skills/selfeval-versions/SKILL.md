---
name: selfeval-versions
description: Keeps a frozen version of the self-evaluation after every accepted edit, and syncs manual changes made outside the agent (edits in the Word copies, text edited in the HR tool, manager or reviewer suggestions) back into the plain-text answers so the next iteration starts from them. Use after any change to the answers, when the user says they edited the Word file or the form directly, pastes revised text, or asks to compare, list or restore versions.
---

# Versions and manual edits

`answers/` is the single source of truth. Every accepted change ends as a snapshot in `versions/vN/`, with a row
in `versions/README.md` saying who changed what. Snapshots are never edited.

Scripts are in the `selfeval` skill's `scripts/` folder.

## After every edit (agent or user)

```bash
python3 check.py <ws>                                  # fix every ERROR first
uv run build_docx.py <ws>                              # Word copies match the answers
python3 snapshot.py <ws> -m "<one line: what changed and why>" --source agent
```

`snapshot.py` copies `answers/` (and `docx/` when it was built from exactly these answers and not edited since) to
the next `vN`, and skips when nothing changed.
Write the message for a reader months later: "Outcome 2 leads with the latency result; adoption moved to skills",
not "updates".

## Sync manual changes

| The user changed | Do |
|---|---|
| A Word copy in `docx/` | `uv run sync_docx.py <ws>` shows the diff; confirm with the user; `--write`; `check.py`; `uv run build_docx.py <ws> --force` (the build otherwise refuses to overwrite the edited file); snapshot with `--source word` |
| Text in the HR tool | Ask them to paste the field; write it to `answers/<id>.txt` unchanged; snapshot with `--source hr-tool` |
| Manager or reviewer comments | Apply only what the user accepts; snapshot with `--source manager` or `--source reviewer` |
| An answer file directly | Snapshot with `--source you` |

Then carry the edit forward so later drafts do not undo it:

1. Read the diff and name the pattern (a word they prefer, a claim they softened, a story they cut).
2. Record it in `notes/profile.md` under "Boundaries" (claims, tone) or in `notes/evidence.md` "Kept out".
3. Update `emphasis.txt` when a phrase it lists was reworded, so the build does not warn.

`sync_docx.py` rebuilds answers only from per-answer Word files. Edits in `report.docx` or in Word pages built
from `answers/*.md` are listed for you to copy by hand.

## Compare, restore, submit

```bash
diff -u <ws>/versions/v3/answers/01-outcomes.txt <ws>/answers/01-outcomes.txt
cp <ws>/versions/v3/answers/01-outcomes.txt <ws>/answers/    # restore, then snapshot -m "Restored outcome 1 from v3"
python3 snapshot.py <ws> -m "As submitted" --source hr-tool --name final
```

Before `final`, ask the user to paste back what the HR tool holds, so the final snapshot matches the submission.
