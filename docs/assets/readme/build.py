#!/usr/bin/env python3
"""Generate the README images: banner.svg, skills.svg and workflow.svg in this folder.

    python3 docs/assets/readme/build.py

Standard library only. Edit the content here, not the SVG files.
"""

from itertools import pairwise
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"
INK, BODY, MUTED, FAINT = "#f1f5f9", "#cbd5e1", "#8b9bb4", "#64748b"
INDIGO, CYAN, EMERALD, AMBER, SKY = (
    "#818cf8",
    "#22d3ee",
    "#34d399",
    "#fbbf24",
    "#60a5fa",
)
PILL_BG, PILL_LINE = "#111a33", "#26324f"


def text(x, y, s, size=15, weight=400, fill=BODY, anchor="start", font=FONT, spacing=None) -> str:
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    return (
        f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}"{ls}>{escape(s)}</text>'
    )


def lines(x, y, rows, size=14.5, gap=22, fill=BODY) -> str:
    return "".join(text(x, y + i * gap, r, size=size, fill=fill) for i, r in enumerate(rows))


def card(x, y, w, h, color, opacity=0.08) -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{color}" fill-opacity="{opacity}" '
        f'stroke="{color}" stroke-opacity="0.45"/>'
    )


def pills(x, y, labels, fill=BODY) -> str:
    out, cx = [], x
    for label in labels:
        w = 24 + 7.4 * len(label)
        out.append(
            f'<rect x="{cx}" y="{y}" width="{w:.1f}" height="26" rx="13" fill="{PILL_BG}" stroke="{PILL_LINE}"/>'
        )
        out.append(text(cx + 12, y + 17.5, label, size=13, weight=500, fill=fill))
        cx += w + 8
    return "".join(out)


def frame(w, h, title, desc, body) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
        f'aria-labelledby="t d"><title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc><defs>'
        '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#070b18"/>'
        '<stop offset="1" stop-color="#121a38"/></linearGradient>'
        f'<radialGradient id="g1" cx="0.88" cy="0.08" r="0.65"><stop offset="0" stop-color="{INDIGO}" '
        f'stop-opacity="0.32"/><stop offset="1" stop-color="{INDIGO}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="g2" cx="0.04" cy="1" r="0.6"><stop offset="0" stop-color="{CYAN}" '
        f'stop-opacity="0.18"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>'
        '<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" '
        'fill="none" stroke="#ffffff" stroke-opacity="0.04"/></pattern>'
        f'<linearGradient id="mk" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}"/>'
        f'<stop offset="1" stop-color="{INDIGO}"/></linearGradient>'
        '<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{MUTED}"/></marker>'
        f'</defs><rect width="{w}" height="{h}" rx="18" fill="url(#bg)"/>'
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#g1)"/>'
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#g2)"/>'
        f'<rect width="{w}" height="{h}" rx="18" fill="url(#grid)"/>{body}</svg>\n'
    )


def mark(x, y, scale) -> str:
    """Logo: a logbook with ruled lines and a rising trend that ends in a check."""
    return (
        f'<g transform="translate({x} {y}) scale({scale})">'
        '<rect width="132" height="132" rx="30" fill="#0b1224" stroke="url(#mk)" stroke-width="3"/>'
        '<rect x="30" y="24" width="72" height="88" rx="8" fill="none" stroke="#f8fafc" stroke-opacity="0.85" '
        'stroke-width="4"/><path d="M30 24v88" stroke="url(#mk)" stroke-width="9"/>'
        '<path d="M46 46h42M46 60h42M46 74h30" stroke="#ffffff" stroke-opacity="0.25" stroke-width="3" '
        'stroke-linecap="round"/>'
        f'<path d="M44 98l14-14 10 7 22-24" fill="none" stroke="{EMERALD}" stroke-width="7" stroke-linecap="round" '
        'stroke-linejoin="round"/><circle cx="90" cy="67" r="6" fill="#f8fafc"/></g>'
    )


def banner() -> str:
    b = [mark(72, 70, 0.62)]
    b.append(text(170, 125, "Logbook", size=64, weight=700, fill=INK, font=SERIF))
    b.append(text(74, 210, "Your year, written up.", size=40, weight=800, fill=INK))
    b.append(
        lines(
            74,
            256,
            [
                "Agent skills that interview you about your work, ground every claim,",
                "draft, review and score your annual self-evaluation, then build",
                "the Word report for your manager. Every edit kept as a version.",
            ],
            size=20,
            gap=30,
        )
    )
    b.append(text(74, 386, "WORKS WITH", size=12, weight=700, fill=FAINT, spacing=1.8))
    b.append(pills(74, 398, ["Claude Code", "Codex", "omp", "any Agent Skills reader"]))
    b.append(text(74, 462, "FOR", size=12, weight=700, fill=FAINT, spacing=1.8))
    b.append(pills(74, 474, ["any company", "any role", "any HR tool", "any level guide"]))
    b.append(
        text(
            74,
            590,
            "8 skills · interview → evidence → draft → review → score → Word → versions",
            size=15,
            fill=MUTED,
        )
    )
    # Report mock-up
    x, y = 800, 70
    b.append(f'<rect x="{x}" y="{y}" width="400" height="500" rx="16" fill="#f8fafc" fill-opacity="0.96"/>')
    b.append(text(x + 32, y + 56, "Self-evaluation 2026", size=24, weight=700, fill="#0B5CAD"))
    b.append(text(x + 32, y + 82, "Senior AI Engineer · Staff case", size=13, fill="#475569"))
    rows = [
        ("1.", "Handoff-free chats 18% → 31%", "#0B5CAD"),
        ("2.", "Cost per conversation −38% (est.)", "#0B5CAD"),
        ("3.", "Prompt registry adopted by 3 teams", "#0B5CAD"),
    ]
    for i, (n, label, color) in enumerate(rows):
        ry = y + 124 + i * 70
        b.append(text(x + 32, ry, f"{n} {label}", size=15, weight=700, fill=color))
        b.append(f'<rect x="{x + 48}" y="{ry + 14}" width="300" height="7" rx="3.5" fill="#cbd5e1"/>')
        b.append(f'<rect x="{x + 48}" y="{ry + 30}" width="230" height="7" rx="3.5" fill="#e2e8f0"/>')
    b.append(f'<rect x="{x + 32}" y="{y + 344}" width="336" height="58" rx="10" fill="#0B5CAD" fill-opacity="0.08"/>')
    b.append(text(x + 48, y + 370, "Score", size=13, weight=700, fill="#0B5CAD"))
    b.append(text(x + 48, y + 392, "86 / 100 · submit", size=18, weight=800, fill="#0f172a"))
    for i, (v, c) in enumerate([("v1", "#94a3b8"), ("v2", "#94a3b8"), ("v3", "#94a3b8"), ("final", "#059669")]):
        px = x + 32 + i * 84
        b.append(
            f'<rect x="{px}" y="{y + 432}" width="72" height="30" rx="15" fill="{c}" fill-opacity="0.15" stroke="{c}"/>'
        )
        b.append(
            text(
                px + 36,
                y + 452,
                v,
                size=13,
                weight=700,
                fill=c if v == "final" else "#475569",
                anchor="middle",
            )
        )
    return frame(
        1280,
        640,
        "Logbook",
        "Logbook: agent skills that interview you, ground every claim, draft, review and score your annual "
        "self-evaluation and build the Word report for your manager, keeping every edit as a version. Works with "
        "Claude Code, Codex and omp, for any company, role, HR tool and level guide.",
        "".join(b),
    )


SKILLS = [
    (
        "GATHER",
        CYAN,
        [
            (
                "Interview",
                [
                    "Reads your docs first, asks only about gaps:",
                    "a recommended answer, options, free text.",
                ],
                ["selfeval-interview", "3–5 questions a round"],
            ),
            (
                "Evidence",
                [
                    "Every claim and number gets a row, labelled",
                    "recorded, reported or inference.",
                ],
                ["selfeval-evidence", "PRs", "docs", "tickets"],
            ),
            (
                "Workspace",
                [
                    "One private folder per review; works out",
                    "the next step each time you come back.",
                ],
                ["selfeval", "review.toml"],
            ),
        ],
    ),
    (
        "WRITE",
        INDIGO,
        [
            (
                "Draft",
                [
                    "Result first, one story per answer, your",
                    "part named, within the form's limit.",
                ],
                ["selfeval-draft", "impact rewrites"],
            ),
            (
                "Review",
                [
                    "Limits, colleague names, HR-unsafe formatting,",
                    "hype, repeats; then overclaiming by hand.",
                ],
                ["selfeval-review", "check.py"],
            ),
            (
                "Score",
                [
                    "Weighted rubric out of 100, target-level",
                    "calibration, grades for every goal.",
                ],
                ["selfeval-score", "rubric", "goals"],
            ),
        ],
    ),
    (
        "SHIP",
        EMERALD,
        [
            (
                "Word report",
                [
                    "One file per answer plus report.docx,",
                    "colour theme or black and white.",
                ],
                ["selfeval-docx", "theme", "PDF"],
            ),
            (
                "Versions",
                ["A snapshot after every accepted edit,", "with who changed what."],
                ["selfeval-versions", "snapshot.py"],
            ),
            (
                "Manual edits",
                [
                    "Edit in Word or the HR form; the agent syncs",
                    "it back so the next draft keeps it.",
                ],
                ["sync_docx.py", "hr-tool"],
            ),
        ],
    ),
]


def skills() -> str:
    b = [mark(44, 34, 0.3939)]
    b.append(text(114, 64, "Logbook · Skills", size=30, weight=800, fill=INK))
    b.append(
        text(
            114,
            88,
            "Eight Agent Skills and five local scripts. Your review data stays on your machine.",
            size=16,
            fill=MUTED,
        )
    )
    stats = [
        ("8", "skills"),
        ("11", "interview topics"),
        ("100", "point rubric"),
        ("1", "version per edit"),
        ("0", "network calls in scripts"),
    ]
    for i, (n, label) in enumerate(stats):
        x = 44 + i * 265.6
        b.append(card(x, 112, 249.6, 92, INDIGO, 0.07))
        b.append(text(x + 22, 160, n, size=36, weight=800, fill="#a5b4fc"))
        b.append(text(x + 22, 188, label, size=15, fill=MUTED))
    y = 244
    for group, color, items in SKILLS:
        b.append(text(44, y, group, size=13, weight=700, fill=MUTED, spacing=2.2))
        for i, (title, desc, chips) in enumerate(items):
            x = 44 + i * 444
            b.append(card(x, y + 16, 424, 170, color))
            b.append(text(x + 22, y + 54, title, size=20, weight=700, fill=INK))
            b.append(lines(x + 22, y + 84, desc))
            b.append(pills(x + 22, y + 134, chips))
        y += 216
    return frame(
        1400,
        y + 10,
        "Logbook skills",
        "Gather: interview, evidence, workspace. Write: draft, review, score. Ship: Word report, versions, manual "
        "edits synced back.",
        "".join(b),
    )


def node(x, y, w, title, sub, color) -> str:
    return (
        card(x, y, w, 76, color, 0.1)
        + text(x + w / 2, y + 33, title, size=17, weight=700, fill=INK, anchor="middle")
        + text(x + w / 2, y + 56, sub, size=12.5, fill=MUTED, anchor="middle")
    )


def arrow(x1, y1, x2, y2, dashed=False, color=MUTED) -> str:
    dash = ' stroke-dasharray="6 6"' if dashed else ""
    return (
        f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" stroke-width="2"{dash} fill="none" marker-end="url(#arrow)"/>'
    )


def workflow() -> str:
    b = [mark(44, 34, 0.3939)]
    b.append(text(114, 64, "Logbook · Workflow", size=30, weight=800, fill=INK))
    b.append(
        text(
            114,
            88,
            'Ask "what\'s next?" any time: the selfeval skill reads the workspace and picks the step.',
            size=16,
            fill=MUTED,
        )
    )
    steps = [
        ("Interview", "gaps only", CYAN),
        ("Evidence", "labelled claims", CYAN),
        ("Draft", "result first", INDIGO),
        ("Review", "check.py + manual", INDIGO),
        ("Score", "rubric /100", INDIGO),
        ("Word", "report.docx", EMERALD),
        ("Final", "as submitted", EMERALD),
    ]
    w, gap, y = 160, 30, 150
    xs = [44 + i * (w + gap) for i in range(len(steps))]
    for x, (title, sub, color) in zip(xs, steps, strict=True):
        b.append(node(x, y, w, title, sub, color))
    for a, c in pairwise(xs):
        b.append(arrow(a + w + 2, y + 38, c - 4, y + 38))
    # A "revise" verdict loops back to Draft.
    sx, dx = xs[4] + w / 2, xs[2] + w / 2
    b.append(
        f'<path d="M{sx} {y}C{sx} {y - 50} {dx} {y - 50} {dx} {y - 4}" stroke="{AMBER}" stroke-width="2" '
        'fill="none" marker-end="url(#arrow)"/>'
    )
    b.append(
        text(
            (sx + dx) / 2,
            y - 44,
            "revise: top three fixes",
            size=13,
            weight=600,
            fill=AMBER,
            anchor="middle",
        )
    )
    # Versions lane.
    vy = 330
    b.append(card(xs[2], vy, xs[6] + w - xs[2], 70, SKY, 0.08))
    b.append(text(xs[2] + 22, vy + 30, "versions/", size=17, weight=700, fill=INK))
    b.append(
        text(
            xs[2] + 22,
            vy + 52,
            "v1 → v2 → v3 → final, each with its source: agent, reviewer, word, hr-tool, manager",
            size=13.5,
            fill=BODY,
        )
    )
    for i in (2, 3, 5, 6):
        b.append(arrow(xs[i] + w / 2, y + 78, xs[i] + w / 2, vy - 4, dashed=True, color=SKY))
    # Manual edits sync back.
    hx, hy = xs[0], 330
    b.append(card(hx, hy, 2 * w + gap, 70, AMBER, 0.08))
    b.append(text(hx + 22, hy + 30, "Hand edits", size=17, weight=700, fill=INK))
    b.append(
        text(
            hx + 22,
            hy + 52,
            "in Word or the HR form, synced back",
            size=13.5,
            fill=BODY,
        )
    )
    b.append(arrow(hx + 2 * w + gap + 2, hy + 35, xs[2] - 4, vy + 35, color=AMBER))
    b.append(
        text(
            44,
            460,
            "Materials and sources you point to (goal plan, level guide, values, design and architecture docs, "
            "repositories, trackers) feed the interview and the evidence log.",
            size=13.5,
            fill=MUTED,
        )
    )
    return frame(
        1400,
        490,
        "Logbook workflow",
        "Interview, evidence, draft, review, score, Word report, final. A revise verdict loops back to the draft "
        "with the top three fixes. Every edit is snapshotted in versions; hand edits in Word or the HR form are "
        "synced back.",
        "".join(b),
    )


def main() -> None:
    for name, svg in (
        ("banner.svg", banner()),
        ("skills.svg", skills()),
        ("workflow.svg", workflow()),
    ):
        (OUT / name).write_text(svg, encoding="utf-8")
        print(f"wrote {OUT / name}")


if __name__ == "__main__":
    main()
