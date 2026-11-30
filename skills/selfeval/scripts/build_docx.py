# /// script
# requires-python = ">=3.11"
# dependencies = ["python-docx>=1.1"]
# ///
"""Build Word copies of a self-evaluation workspace's answers, one file per answer plus report.docx.

    uv run build_docx.py [WORKSPACE]                          # answers/ -> docx/
    uv run build_docx.py WORKSPACE --answers A --out D        # any answer folder -> any output folder
    uv run build_docx.py WORKSPACE --force                    # overwrite Word files edited by hand

Layout, modelled on an executive one-pager: a header block (eyebrow, title, accent subtitle, meta line); each
question as an upper-case section heading with an accent rule; each numbered paragraph's lead sentence as a bold
heading with one bullet per further sentence; a sentence starting with an [effects] phrase from emphasis.txt as
an "Impact" or "Success measure" call-out; tables with a filled header row.

Themes (review.toml [docx] theme): "color" uses the accent for the subtitle, section headings, rules, labels and
table headers; "mono" is black bold and italics only, for copies that get pasted into an HR tool's rich-text
field (some count colour, highlight and underline against their storage limit). sync_docx.py reverses the layout.
"""

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

from workspace import (
    NUMBERED,
    Question,
    Workspace,
    edited_since_build,
    file_hash,
    folder_hashes,
    load,
    paragraphs,
    read_stamp,
    write_stamp,
)

THEMES = ("color", "mono")
DEFAULT_ACCENT = "0B5CAD"  # strong blue
DEFAULT_FONT = "Arial"  # present on Windows and macOS; LibreOffice substitutes the metric-compatible Liberation Sans
REPORT = "report.docx"
EFFECT_LABEL, MEASURE_LABEL, MEASURE = "Impact  ", "Success measure  ", "Success measure:"
# Paragraph styles that frame the answers; sync_docx.py skips them when rebuilding answer text.
FRAME_STYLES = ("Title", "Subtitle", "Heading 1", "Eyebrow", "Meta", "Question")
SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"“(])")
NUMBER = r"\b\d[\d,.]*(?:\s?(?:%|x\b|times|hours|days|weeks|months|ms|seconds|minutes))?"
INLINE = re.compile(r"\*\*(.+?)\*\*|\[([^\]]+)\]\([^)]+\)|`([^`]+)`")


@dataclass(frozen=True)
class Look:
    accent: str  # subtitle, section headings and rules, labels, numbers, table header fill
    ink: str  # title and lead sentences
    muted: str  # eyebrow, meta line, question prompts
    header_text: str  # table header text
    grid: str  # table borders
    header_fill: bool


def look_for(theme: str, accent: str) -> Look:
    if theme == "color":
        return Look(accent, "161616", "525252", "FFFFFF", "C6C6C6", True)
    if theme == "mono":
        return Look("000000", "000000", "000000", "000000", "000000", False)
    raise SystemExit(f"[docx] theme = {theme!r}: use one of {', '.join(THEMES)}")


def load_terms(path: Path) -> dict[str, list[str]]:
    """[section] headed lists of literal phrases; '#' starts a comment."""
    terms: dict[str, list[str]] = {}
    section = None
    if not path.exists():
        return terms
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        if line.startswith("[") and line.endswith("]"):
            section = terms.setdefault(line[1:-1], [])
        elif section is not None:
            section.append(line)
    return terms


def alternation(phrases: list[str]) -> str:
    # Longest first so a phrase wins over a shorter one it contains.
    return "|".join(re.escape(p) for p in sorted(phrases, key=len, reverse=True)) or r"(?!)"


def rgb(hex_color: str) -> RGBColor:
    return RGBColor.from_string(hex_color)


def set_font(style, name: str) -> None:
    """Set a style's font and drop theme-font references, which Word would otherwise prefer."""
    style.font.name = name
    rfonts = style.element.get_or_add_rPr().get_or_add_rFonts()
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        rfonts.attrib.pop(qn(attr), None)
    rfonts.set(qn("w:eastAsia"), name)


def bottom_rule(style, color: str) -> None:
    """Replace a paragraph style's borders with one bottom rule."""
    ppr = style.element.get_or_add_pPr()
    for old in ppr.findall(qn("w:pBdr")):
        ppr.remove(old)
    bdr, bottom = OxmlElement("w:pBdr"), OxmlElement("w:bottom")
    for key, value in (("w:val", "single"), ("w:sz", "8"), ("w:space", "1"), ("w:color", color)):
        bottom.set(qn(key), value)
    bdr.append(bottom)
    ppr.append(bdr)


def drop_borders(style) -> None:
    ppr = style.element.get_or_add_pPr()
    for old in ppr.findall(qn("w:pBdr")):
        ppr.remove(old)


def shade(cell, fill: str) -> None:
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    cell._tc.get_or_add_tcPr().append(shd)


def grid_borders(table, color: str) -> None:
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        for key, value in (("w:val", "single"), ("w:sz", "4"), ("w:space", "0"), ("w:color", color)):
            el.set(qn(key), value)
        borders.append(el)
    table._tbl.tblPr.append(borders)


def paragraph_style(doc, name: str, size: float, color: str, bold=False, italic=False, after=0.0, before=0.0):
    style = doc.styles[name] if name in doc.styles else doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    style.base_style = doc.styles["Normal"]
    style.font.size, style.font.color.rgb = Pt(size), rgb(color)
    style.font.bold, style.font.italic = bold, italic
    rpr = style.element.get_or_add_rPr()
    for old in rpr.findall(qn("w:spacing")):  # Word's Subtitle and Title expand letter spacing; keep it normal
        rpr.remove(old)
    fmt = style.paragraph_format
    fmt.space_after, fmt.space_before = Pt(after), Pt(before)
    return style


class Styler:
    """Emphasis rules from emphasis.txt: results, names and bare figures bold; strengths bold italic;
    qualifiers italic. The leftmost match wins; within a group the longest phrase wins."""

    def __init__(self, terms: dict[str, list[str]], font: str, size: float, look: Look) -> None:
        self.terms, self.font, self.size, self.look = terms, font, size, look
        self.highlight = re.compile(
            rf"(?P<bold>{alternation(terms.get('results', []))}"
            rf"|\b(?:{alternation(terms.get('names', []))})\b|{NUMBER})"
            rf"|(?P<strength>{alternation(terms.get('strengths', []))})"
            rf"|(?P<qualifier>{alternation(terms.get('qualifiers', []))})"
        )
        effects = [*terms.get("effects", []), MEASURE]
        self.effect = re.compile(rf"^(?:{alternation(effects)})")

    def new_document(self) -> Document:
        doc = Document()
        for section in doc.sections:
            section.left_margin = section.right_margin = Inches(0.6)
            section.top_margin = section.bottom_margin = Inches(0.5)
        normal = doc.styles["Normal"]
        normal.font.size = Pt(self.size)
        normal.paragraph_format.space_after = Pt(2)
        normal.paragraph_format.line_spacing = 1.08
        lk = self.look
        title = paragraph_style(doc, "Title", 22, lk.ink, bold=True)
        drop_borders(title)
        paragraph_style(doc, "Subtitle", 12.5, lk.accent)
        paragraph_style(doc, "Eyebrow", 8.5, lk.muted, bold=True)
        paragraph_style(doc, "Meta", 8.5, lk.muted, italic=True, after=6)
        paragraph_style(doc, "Question", 9, lk.muted, italic=True, after=3)
        h1 = paragraph_style(doc, "Heading 1", 11, lk.accent, bold=True, before=10, after=3)
        bottom_rule(h1, lk.accent)
        h2 = paragraph_style(doc, "Heading 2", self.size + 0.5, lk.ink, bold=True, before=7, after=1)
        for style in (h1, h2):
            style.paragraph_format.keep_with_next = True
        doc.styles["List Bullet"].paragraph_format.space_after = Pt(1)
        for style in doc.styles:
            if style.type == WD_STYLE_TYPE.PARAGRAPH or style.name == "Normal":
                set_font(style, self.font)
        return doc

    def label(self, par, text: str) -> None:
        run = par.add_run(text)
        run.bold = True
        run.font.color.rgb = rgb(self.look.accent)

    def section(self, doc, title: str, prompt: str = "") -> None:
        doc.add_paragraph(title.upper(), style="Heading 1")
        if prompt:
            doc.add_paragraph(prompt, style="Question")

    def add_highlighted(self, par, text: str, bold: bool = False) -> None:
        pos = 0
        for m in self.highlight.finditer(text):
            if m.start() > pos:
                par.add_run(text[pos : m.start()]).bold = bold
            run = par.add_run(m.group(0))
            run.bold = True
            if m.lastgroup == "strength":
                run.italic = True
            elif m.lastgroup == "qualifier":
                run.bold, run.italic = bold, True
            pos = m.end()
        if pos < len(text):
            par.add_run(text[pos:]).bold = bold

    def add_effect(self, doc, sentence: str) -> None:
        par = doc.add_paragraph()
        par.paragraph_format.left_indent = Pt(18)
        par.paragraph_format.space_before = Pt(2)
        par.paragraph_format.space_after = Pt(4)
        is_measure = sentence.startswith(MEASURE)
        self.label(par, MEASURE_LABEL if is_measure else EFFECT_LABEL)
        start = len(par.runs)
        self.add_highlighted(par, sentence[len(MEASURE) :].strip() if is_measure else sentence)
        for run in par.runs[start:]:
            run.italic = True

    def render_answer(self, doc, question: Question, text: str) -> None:
        if question.title:
            self.section(doc, question.title, question.prompt)
        else:
            self.section(doc, question.prompt)
        for block in paragraphs(text):
            m = NUMBERED.match(block)
            number, body = (m.group(1), m.group(2)) if m else ("", block)
            lead, *rest = SENTENCE.split(" ".join(body.split()))
            head = doc.add_paragraph(style="Heading 2")
            if number:
                self.label(head, f"{number}.  ")
            self.add_highlighted(head, lead, bold=True)
            for sentence in rest:
                if self.effect.match(sentence):
                    self.add_effect(doc, sentence)
                    continue
                self.add_highlighted(doc.add_paragraph(style="List Bullet"), sentence)

    def render_markdown(self, doc, text: str) -> None:
        lines = text.splitlines()
        i = 0
        while i < len(lines):
            line = lines[i].rstrip()
            heading = re.match(r"(#{1,3})\s+(.*)", line)
            if not line:
                i += 1
            elif heading:
                title = re.sub(r"\*\*|`", "", heading.group(2))
                if len(heading.group(1)) == 1:
                    self.section(doc, title)
                else:
                    doc.add_paragraph(title, style="Heading 2")
                i += 1
            elif line.startswith("|"):
                rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                    if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                        rows.append(cells)
                    i += 1
                self.add_table(doc, rows)
            else:
                bullet = re.match(r"\s*[-*]\s+(.*)", line)
                par = doc.add_paragraph(style="List Bullet" if bullet else None)
                self.add_inline(par, bullet.group(1) if bullet else line)
                i += 1

    def add_table(self, doc, rows: list[list[str]]) -> None:
        table = doc.add_table(rows=len(rows), cols=len(rows[0]))
        grid_borders(table, self.look.grid)
        for r, cells in enumerate(rows):
            for c, cell in enumerate(cells[: len(rows[0])]):
                par = table.cell(r, c).paragraphs[0]
                par.paragraph_format.space_after = Pt(0)
                self.add_inline(par, cell)
                for run in par.runs:
                    run.font.size = Pt(self.size - 1)
                    if r == 0:
                        run.bold = True
                        run.font.color.rgb = rgb(self.look.header_text)
                if r == 0 and self.look.header_fill:
                    shade(table.cell(r, c), self.look.accent)
        doc.add_paragraph()

    def add_inline(self, par, text: str) -> None:
        pos = 0
        for m in INLINE.finditer(text):
            if m.start() > pos:
                par.add_run(text[pos : m.start()])
            bold, link, code = m.groups()
            if bold is not None:
                par.add_run(bold).bold = True
            elif link is not None:
                par.add_run(link)
            else:
                par.add_run(code).italic = True
            pos = m.end()
        if pos < len(text):
            par.add_run(text[pos:])


def eyebrow(doc, ws: Workspace) -> None:
    review = ws.section("review")
    parts = [review.get("name", ""), review.get("role", ""), f"Self-evaluation {review.get('period', '')}".strip()]
    doc.add_paragraph(" · ".join(p for p in parts if p), style="Eyebrow")


def header(doc, ws: Workspace) -> None:
    """Report header: eyebrow, title, optional subtitle, meta line."""
    review = ws.section("review")
    eyebrow(doc, ws)
    doc.add_paragraph(f"{review.get('period', '')} self-evaluation".strip().capitalize(), style="Title")
    if review.get("summary"):
        doc.add_paragraph(review["summary"], style="Subtitle")
    meta = [
        f"Level: {review['level']}" if review.get("level") else "",
        f"Target: {review['target_level']}" if review.get("target_level") else "",
        f"Manager: {review['manager']}" if review.get("manager") else "",
        f"Due {review['due']}" if review.get("due") else "",
    ]
    doc.add_paragraph(" · ".join(m for m in meta if m), style="Meta")


def styler_for(ws: Workspace) -> Styler:
    fmt = ws.section("docx")
    return Styler(
        load_terms(ws.root / "emphasis.txt"),
        fmt.get("font", DEFAULT_FONT),
        float(fmt.get("size", 10)),
        look_for(fmt.get("theme", "color"), str(fmt.get("accent", DEFAULT_ACCENT)).lstrip("#").upper()),
    )


def answer_texts(ws: Workspace, src: Path) -> list[tuple[Question, str]]:
    """The answers present in src, in question order."""
    found = [(q, ws.answer_path(q, src)) for q in ws.questions]
    return [(q, path.read_text(encoding="utf-8")) for q, path in found if path.exists()]


def unused_phrases(terms: dict[str, list[str]], texts: list[tuple[Question, str]]) -> list[str]:
    """emphasis.txt phrases that appear in no answer. [effects] are optional sentence openers, so they are exempt."""
    joined = " ".join(text for _, text in texts)
    return [
        f"[{section}] '{phrase}'"
        for section, phrases in terms.items()
        if section != "effects"
        for phrase in phrases
        if phrase not in joined
    ]


def build(ws: Workspace, styler: Styler, src: Path, out: Path, texts: list[tuple[Question, str]]) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    report = styler.new_document()
    header(report, ws)
    written = []
    for md in sorted(src.glob("*.md")):
        doc = styler.new_document()
        eyebrow(doc, ws)
        for target in (doc, report):
            styler.render_markdown(target, md.read_text(encoding="utf-8"))
        doc.save(out / f"{md.stem}.docx")
        written.append(out / f"{md.stem}.docx")
    for q, text in texts:
        doc = styler.new_document()
        eyebrow(doc, ws)
        for target in (doc, report):
            styler.render_answer(target, q, text)
        doc.save(out / f"{q.id}.docx")
        written.append(out / f"{q.id}.docx")
    report.save(out / REPORT)
    written.append(out / REPORT)
    # Files the previous build wrote that this one did not (a removed answer or page) are retired, so a later
    # snapshot does not copy them. main() has already refused to run if any of them was edited by hand.
    names = {p.name for p in written}
    for name in read_stamp(out)["outputs"]:
        if name not in names:
            (out / name).unlink(missing_ok=True)
    write_stamp(out, folder_hashes(src), {p.name: file_hash(p) for p in written})
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("workspace", nargs="?", default=".", type=Path)
    parser.add_argument("--answers", type=Path, help="answer folder (default WORKSPACE/answers)")
    parser.add_argument("--out", type=Path, help="output folder (default WORKSPACE/docx)")
    parser.add_argument("--force", action="store_true", help="overwrite Word files edited by hand since the last build")
    args = parser.parse_args()
    ws = load(args.workspace)
    src, out = args.answers or ws.root / "answers", args.out or ws.root / "docx"
    edited = edited_since_build(out)
    if edited and not args.force:
        names = ", ".join(p.name for p in edited)
        raise SystemExit(
            f"stopped: {names} edited by hand since the last build. Run sync_docx.py to copy the edits into "
            f"{src}, snapshot, then rerun with --force."
        )
    texts = answer_texts(ws, src)
    styler = styler_for(ws)
    for path in build(ws, styler, src, out, texts):
        print(f"wrote {path}")
    for phrase in unused_phrases(styler.terms, texts):
        print(f"warning: {phrase} in emphasis.txt does not appear in the answers")
    return 0


if __name__ == "__main__":
    sys.exit(main())
