#!/usr/bin/env python3
"""Freeze the current answers (and their Word copies) as the next version.

    python3 snapshot.py [WORKSPACE] -m "Outcome 2 now leads with the latency result"
    python3 snapshot.py [WORKSPACE] -m "Manager's edits from the 1:1" --source manager
    python3 snapshot.py [WORKSPACE] -m "As submitted" --name final

Writes versions/vN/answers/, plus versions/vN/docx/ when the Word copies were built from exactly these answers
and not edited since; then adds a row to versions/README.md. Without --name, does nothing when the answers match
the latest vN.
Standard library only (Python 3.11+).
"""

import argparse
import datetime as dt
import re
import shutil
import sys
from pathlib import Path

from workspace import STAMP, edited_since_build, folder_hashes, load, outputs_current

SOURCES = ("agent", "you", "word", "hr-tool", "manager", "reviewer")
INDEX_TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "versions" / "README.md"


def versions(folder: Path) -> list[Path]:
    found = [p for p in folder.glob("v*") if re.fullmatch(r"v\d+", p.name) and p.is_dir()]
    return sorted(found, key=lambda p: int(p.name[1:]))


def snapshot(root: Path, message: str, source: str, name: str | None, today: dt.date) -> Path | None:
    answers, docx, folder = root / "answers", root / "docx", root / "versions"
    if not answers.is_dir() or not any(answers.iterdir()):
        raise SystemExit(f"{answers} is empty: nothing to snapshot")
    folder.mkdir(exist_ok=True)
    existing = versions(folder)
    # A named snapshot (for example "final") marks a milestone, so it is written even when nothing changed.
    if existing and not name and folder_hashes(answers) == folder_hashes(existing[-1] / "answers"):
        print(f"answers match {existing[-1].name}; no snapshot written")
        return None
    label = name or f"v{int(existing[-1].name[1:]) + 1 if existing else 1}"
    dest = folder / label
    if dest.exists():
        raise SystemExit(f"{dest} exists; snapshots are never overwritten")
    shutil.copytree(answers, dest / "answers")
    if outputs_current(docx, answers) and not edited_since_build(docx):
        shutil.copytree(docx, dest / "docx", ignore=shutil.ignore_patterns("~$*", STAMP))
    else:
        print("note: Word copies were not built from these answers, or were edited since; not included")
    index = folder / "README.md"
    if not index.exists():
        shutil.copyfile(INDEX_TEMPLATE, index)
    text = index.read_text(encoding="utf-8")
    row = f"| {label} | {today.isoformat()} | {source} | {' '.join(message.split())} |\n"
    index.write_text(text.rstrip("\n") + "\n" + row, encoding="utf-8")
    return dest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("workspace", nargs="?", default=".", type=Path)
    parser.add_argument("-m", "--message", required=True, help="what changed, in one line")
    parser.add_argument("--source", default="agent", choices=SOURCES, help="who made the edit")
    parser.add_argument("--name", help="folder name instead of the next vN, e.g. final")
    args = parser.parse_args()
    ws = load(args.workspace)
    dest = snapshot(ws.root, args.message, args.source, args.name, dt.date.today())
    if dest:
        print(f"wrote {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
