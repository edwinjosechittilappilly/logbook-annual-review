#!/usr/bin/env python3
"""Create a self-evaluation workspace from the selfeval templates.

    python3 init_workspace.py ~/reviews/2026                 # default preset
    python3 init_workspace.py ~/reviews/2026 --preset simple

Existing files are never overwritten. Standard library only (Python 3.11+).
"""

import argparse
import shutil
import sys
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "templates"
PRESETS = sorted(p.stem.removeprefix("review.") for p in TEMPLATES.glob("review.*.toml"))
# Template path -> workspace path. Everything else under templates/ keeps its relative path.
RENAMES = {"manager-note.md": "notes/manager-note.md"}
EMPTY_DIRS = ("answers", "docx", "reviews", "materials/exports")


def plan(preset: str) -> list[tuple[Path, Path]]:
    pairs = [(TEMPLATES / f"review.{preset}.toml", Path("review.toml"))]
    for src in sorted(TEMPLATES.rglob("*")):
        if src.is_dir() or src.name.startswith("review."):
            continue
        rel = src.relative_to(TEMPLATES).as_posix()
        pairs.append((src, Path(RENAMES.get(rel, rel))))
    return pairs


def init(root: Path, preset: str) -> list[Path]:
    """Copy templates into root; return the paths written."""
    written = []
    for src, rel in plan(preset):
        dest = root / rel
        if dest.exists():
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
        written.append(rel)
    for d in EMPTY_DIRS:
        (root / d).mkdir(parents=True, exist_ok=True)
    gitignore = root / ".gitignore"
    if not gitignore.exists():
        gitignore.write_text("# Personal review data: never push this workspace to a public remote.\n~$*\n.DS_Store\n")
        written.append(Path(".gitignore"))
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("workspace", type=Path)
    parser.add_argument("--preset", default="default", choices=PRESETS)
    args = parser.parse_args()
    root = args.workspace.expanduser()
    written = init(root, args.preset)
    for rel in written:
        print(f"created {root / rel}")
    if not written:
        print(f"{root} already set up; nothing changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
