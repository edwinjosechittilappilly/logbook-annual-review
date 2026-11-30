---
name: selfeval-docx
description: Formats self-evaluation answers for submission - paste-safe plain text for the HR form, plus Word copies (one per answer and a combined report.docx) with result-first headings, bold or italic emphasis, a professional colour theme or a black-and-white one, and an optional PDF. Use when the user wants a Word or docx version, a report to send their manager, a PDF, colours or fonts for the report, emphasis on key results, or help pasting answers into Workday, Lattice or another HR tool.
---

# Format and build Word copies

The `.txt` files are what gets pasted. Word copies are for reading, sharing and the manager conversation.

## Plain text for the form

- Numbered paragraphs, a blank line between them; no bullets, tables, headings or markdown.
- Paste through a plain-text editor. Rich-text fields in HR tools can count hidden formatting toward the
  character limit: in one tested tool, pasting text colour, highlight or underline truncated the answer with a
  storage-limit error. If you paste from Word at all, build with `theme = "mono"`: bold and italics only.
- Compare the form's character counter with `check.py`; if they differ, the form wins.

## Build

```bash
uv run <selfeval skill>/scripts/build_docx.py <workspace>
```

Writes `docx/<id>.docx` per answer, `docx/<name>.docx` per `answers/*.md` page, and `docx/report.docx`: every
page and answer in order under one header.

Layout, in the style of an executive one-pager: a header (eyebrow with name and role, title, the `summary` line
as an accent subtitle, a meta line with level, target, manager and due date); each question as an upper-case
section heading with an accent rule and the form's prompt in small italics below; each paragraph's lead sentence
as a numbered bold heading, one bullet per further sentence; a sentence starting with an `[effects]` phrase
becomes an "Impact" call-out, one starting "Success measure:" a "Success measure" call-out; tables get a filled
header row.

## Look (`review.toml [docx]`)

Ask the user once, with a recommendation, and record the answer:

| Setting | Options |
|---|---|
| `theme` | `color` (recommended for the report you send or print). `mono`: black and white (see "Plain text for the form") |
| `accent` | Hex colour, default `0B5CAD` (strong blue) |
| `font`, `size` | Default Arial 10 pt: installed everywhere, so the layout holds on the reader's machine. Aptos, Inter or Source Sans 3 look closer to a modern brand sans, but only if every reader has them |

To match the user's own documents (an architecture doc or one-pager they like), read its font and colours and
copy them into `[docx]`:

```bash
unzip -p <their.docx> word/document.xml | grep -o -E 'w:ascii="[^"]+"|w:color w:val="[^"]+"|w:fill="[^"]+"' | sort | uniq -c | sort -rn | head
```

Use a company font only if the reader's machine has it; otherwise send the PDF, which embeds the fonts. The
`.txt` answers are unaffected by any of this.

## Emphasis (`emphasis.txt`)

Choose by meaning, not by digits. Bare figures are bold anyway.

| Section | Style | Put here |
|---|---|---|
| `[results]` | bold | A figure plus what it measures, or a business result: "cut p95 latency from 6.2 s to 1.9 s" |
| `[strengths]` | bold italic | Leadership and judgment: "the team implemented it", "stopped my own prototype" |
| `[names]` | bold | Products, customers or teams you may name |
| `[qualifiers]` | italic | Conditions the reader must not miss: "by my estimate", "in a 6-week pilot" |
| `[effects]` | call-out | Sentence openers that state the effect: "As a result" |

Each phrase must appear verbatim in the answers; the build warns otherwise. Keep it to 3 to 6 phrases per answer:
emphasis everywhere is emphasis nowhere.

## Hand edits and versions

- The build stops if a Word file it wrote was edited by hand since. Run `selfeval-versions` to sync the edits back
  into `answers/`, then rebuild with `--force`.
- After every build that follows an edit, snapshot with `selfeval-versions`.

## PDF

```bash
soffice --headless --convert-to pdf --outdir <workspace>/docx <workspace>/docx/report.docx
```

Without LibreOffice, open the report in Word and export as PDF.
