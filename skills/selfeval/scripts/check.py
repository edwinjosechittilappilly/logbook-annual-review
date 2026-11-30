#!/usr/bin/env python3
"""Mechanical checks for a self-evaluation workspace.

    python3 check.py [WORKSPACE] [--answers FOLDER]

ERROR lines (exit 1): an answer over its character or word limit, a private name or excluded term (in answers or
answers/*.md pages), rich formatting in an answer that is pasted as plain text, a broken local link in notes/.
WARN lines: missing answers, fewer paragraphs than the question asks for, no first person, hype words,
claims that need a record, numbers or long phrases repeated across answers.
Standard library only (Python 3.11+).
"""

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

from workspace import NUMBERED, Workspace, load, paragraphs

# Cut on sight: they make a manager skim past the sentence.
HYPE = [
    "synergy",
    "synergies",
    "leverage",
    "leveraged",
    "leveraging",
    "seamless",
    "seamlessly",
    "cutting-edge",
    "game-changer",
    "game-changing",
    "world-class",
    "best-in-class",
    "revolutionized",
    "revolutionised",
    "unprecedented",
    "delve",
    "utilize",
    "utilized",
    "rockstar",
    "ninja",
    "single-handedly",
]
# Each needs a record in notes/evidence.md, or a softer stage word ("drafted", "supported").
NEEDS_RECORD = [
    "revenue",
    "deal won",
    "won the deal",
    "closed the deal",
    "saved \\$",
    "filed",
    "patented",
    "published",
    "in production",
    "generally available",
    "every customer",
    "all customers",
]
RICH = [
    (re.compile(r"\*\*|__"), "markdown bold"),
    (re.compile(r"^\s*#{1,6}\s", re.M), "markdown heading"),
    (re.compile(r"^\s*[-*•▪●]\s", re.M), "bullet"),
    (re.compile(r"^\s*\|.*\|\s*$", re.M), "table row"),
    (re.compile(r"\t"), "tab"),
]
# Figures worth tracking across answers: two or more characters, or a percentage.
FIGURE = re.compile(r"(?<![\w.])(?:\d[\d,.]*\d|\d)(?:\s?%|x\b)?(?![\w])")
LINK = re.compile(r"\]\(([^)#\s]+)")
SHINGLE = 8


class Report:
    def __init__(self) -> None:
        self.errors = 0

    def error(self, msg: str) -> None:
        self.errors += 1
        print(f"ERROR {msg}")

    def warn(self, msg: str) -> None:
        print(f"WARN  {msg}")

    def ok(self, msg: str) -> None:
        print(f"ok    {msg}")


def words_re(terms: list[str]) -> re.Pattern | None:
    terms = [t for t in terms if t.strip()]
    if not terms:
        return None
    return re.compile(r"(?<![\w])(?:" + "|".join(terms) + r")(?![\w])", re.I)


def figures(text: str, ignore: set[str]) -> set[str]:
    found = set()
    for m in FIGURE.finditer(text):
        f = m.group(0).replace(" ", "")
        if f in ignore or (len(f) < 2 and not f.endswith("%")):
            continue
        found.add(f)
    return found


def shingles(text: str) -> set[str]:
    toks = re.findall(r"[a-z0-9']+", text.lower())
    return {" ".join(toks[i : i + SHINGLE]) for i in range(len(toks) - SHINGLE + 1)}


def scan(name: str, text: str, scans) -> None:
    """Report each match of each (pattern, label, emit) in scans with its line number."""
    for pattern, label, emit in scans:
        if pattern is None:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for m in pattern.finditer(line):
                emit(f"{name}:{lineno}: {label}: '{m.group(0)}'")


def check_answers(ws: Workspace, folder: Path, report: Report) -> None:
    limits, privacy = ws.section("limits"), ws.section("privacy")
    chars, words, plain = (
        int(limits.get("chars", 0)),
        int(limits.get("words", 0)),
        limits.get("plain_text", True),
    )
    private = words_re([re.escape(t) for t in privacy.get("private_names", []) + privacy.get("excluded_terms", [])])
    scans = (
        (private, "private name or excluded term", report.error),
        (words_re([re.escape(w) for w in HYPE]), "hype word", report.warn),
        (words_re(NEEDS_RECORD), "needs a record in notes/evidence.md", report.warn),
    )
    period = str(ws.section("review").get("period", ""))
    texts: dict[str, str] = {}

    print("== Answers")
    for q in ws.questions:
        path = ws.answer_path(q, folder)
        if not path.exists():
            report.warn(f"{q.filename}: missing")
            continue
        text = path.read_text(encoding="utf-8")
        texts[q.filename] = text
        n_chars, n_words = len(text.rstrip("\n")), len(text.split())
        size = f"{n_chars} chars, {n_words} words"
        if chars and n_chars > chars:
            report.error(f"{q.filename}: {size}; limit {chars} chars")
        elif words and n_words > words:
            report.error(f"{q.filename}: {size}; limit {words} words")
        else:
            report.ok(f"{q.filename}: {size}")
        paras = paragraphs(text)
        numbered = [p for p in paras if NUMBERED.match(p)]
        if q.items and len(numbered) < q.items:
            report.warn(f"{q.filename}: {len(numbered)} numbered paragraphs; the question asks for {q.items}")
        if not re.search(r"\b(I|my|me)\b", text):
            report.warn(f"{q.filename}: no first person; the reader cannot tell what you did")
        if plain:
            for pattern, label in RICH:
                if pattern.search(text):
                    report.error(f"{q.filename}: {label} in a plain-text answer")
        scan(q.filename, text, scans)

    # Markdown pages (goal notes) are shared too: same privacy and claim checks, no form limits.
    for page in sorted(folder.glob("*.md")):
        scan(page.name, page.read_text(encoding="utf-8"), scans)

    print("== Repetition across answers")
    repeated = False
    seen_figures: dict[str, list[str]] = defaultdict(list)
    seen_shingles: dict[str, list[str]] = defaultdict(list)
    for name, text in texts.items():
        for f in figures(text, {period}):
            seen_figures[f].append(name)
        for s in shingles(text):
            seen_shingles[s].append(name)
    for f, names in sorted(seen_figures.items()):
        if len(names) > 1:
            repeated = True
            report.warn(f"figure {f} appears in {', '.join(names)}; one number, one answer")
    reported_pairs = set()
    for s, names in sorted(seen_shingles.items()):
        pair = tuple(sorted(set(names)))
        if len(pair) > 1 and pair not in reported_pairs:
            reported_pairs.add(pair)
            repeated = True
            report.warn(f"phrase '{s}…' appears in {', '.join(pair)}; one story, one home")
    if not repeated:
        report.ok("no repeated figures or long phrases")


def check_links(ws: Workspace, report: Report) -> None:
    print("== Local links in notes/")
    broken = False
    for md in sorted((ws.root / "notes").glob("*.md")):
        for target in LINK.findall(md.read_text(encoding="utf-8")):
            if re.match(r"^[a-z]+:", target):
                continue
            if not (md.parent / unquote(target)).exists():
                broken = True
                report.error(f"{md.relative_to(ws.root)} -> {target}: not found")
    if not broken:
        report.ok("all resolve")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("workspace", nargs="?", default=".", type=Path)
    parser.add_argument(
        "--answers",
        type=Path,
        help="answer folder to check (default WORKSPACE/answers)",
    )
    args = parser.parse_args()
    ws = load(args.workspace)
    report = Report()
    check_answers(ws, args.answers or ws.root / "answers", report)
    check_links(ws, report)
    print(f"== {report.errors} error(s)")
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
