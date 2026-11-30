# /// script
# requires-python = ">=3.11"
# dependencies = ["python-docx>=1.1"]
# ///
"""Copy hand edits made in the Word copies back into the plain-text answers.

    uv run sync_docx.py [WORKSPACE]            # show what changed (dry run)
    uv run sync_docx.py [WORKSPACE] --write    # apply to the answers the Word copies were built from

Reads each Word copy changed since the last build and rebuilds its answer from the layout build_docx.py writes:
heading "N.  lead" -> "N. lead", bullets -> following sentences, "Impact" and "Success measure" call-outs ->
their sentence; section headings, prompts and the report header are skipped. Markdown pages and report.docx
cannot be rebuilt reliably; edits there are listed for you to copy by hand. After --write, rebuild with
build_docx.py --force, then run snapshot.py --source word.
"""

import argparse
import difflib
import sys
from pathlib import Path

from docx import Document

from build_docx import EFFECT_LABEL, FRAME_STYLES, MEASURE, MEASURE_LABEL, REPORT
from workspace import build_source, edited_since_build, load, paragraphs


def docx_to_text(path: Path) -> str:
    """Inverse of build_docx.Styler.render_answer."""
    blocks: list[list[str]] = []
    for par in Document(path).paragraphs:
        text = " ".join(par.text.split())
        style = par.style.name if par.style is not None else ""
        if not text or style in FRAME_STYLES:
            continue
        if style == "Heading 2":
            blocks.append([text])
            continue
        if par.text.startswith(MEASURE_LABEL):
            text = f"{MEASURE} {par.text[len(MEASURE_LABEL) :].strip()}"
        elif par.text.startswith(EFFECT_LABEL):
            text = par.text[len(EFFECT_LABEL) :].strip()
        if not blocks:
            blocks.append([])
        blocks[-1].append(text)
    return "\n\n".join(" ".join(b) for b in blocks) + "\n"


def normalized(text: str) -> list[str]:
    """Paragraphs with whitespace collapsed: line wrapping does not count as an edit, a new paragraph does."""
    return [" ".join(p.split()) for p in paragraphs(text)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("workspace", nargs="?", default=".", type=Path)
    parser.add_argument("--docx", type=Path, help="Word folder (default WORKSPACE/docx)")
    parser.add_argument(
        "--all",
        action="store_true",
        help="compare every answer, not only Word files changed since the last build",
    )
    parser.add_argument("--write", action="store_true", help="write the changes into the answers they were built from")
    args = parser.parse_args()
    ws = load(args.workspace)
    folder = args.docx or ws.root / "docx"
    by_id = {q.id: q for q in ws.questions}
    answers = build_source(folder) or ws.root / "answers"  # the folder the Word copies were built from
    candidates = sorted(folder.glob("*.docx")) if args.all else edited_since_build(folder)
    candidates = [p for p in candidates if not p.name.startswith("~$")]
    if not candidates:
        print("no Word files edited since the last build")
        return 0
    changed = 0
    for path in candidates:
        q = by_id.get(path.stem)
        if q is None:
            label = "the combined report" if path.name == REPORT else "a markdown page"
            print(f"manual: {path.name} is {label}; copy its edits into the source file by hand")
            continue
        target = ws.answer_path(q, answers)
        old = target.read_text(encoding="utf-8") if target.exists() else ""
        new = docx_to_text(path)
        if normalized(old) == normalized(new):
            print(f"same:   {path.name} matches {target.name}")
            continue
        changed += 1
        print(f"edited: {path.name} -> {target}")
        sys.stdout.writelines(
            difflib.unified_diff(
                old.splitlines(True),
                new.splitlines(True),
                f"{target.name} (current)",
                f"{path.name} (Word)",
            )
        )
        if args.write:
            target.write_text(new, encoding="utf-8")
    if changed and not args.write:
        print("dry run: rerun with --write to apply")
    if changed and args.write:
        print("next: build_docx.py --force, then snapshot.py --source word")
    return 0


if __name__ == "__main__":
    sys.exit(main())
