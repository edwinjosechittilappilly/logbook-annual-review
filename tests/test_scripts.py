"""Tests for the selfeval scripts. Run with `make test` (needs python-docx for the Word round trip)."""

import contextlib
import datetime as dt
import io
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "skills" / "selfeval" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import build_docx
import check
import init_workspace
import snapshot
import sync_docx
from workspace import load

OUTCOMES = (
    "1. Cut answer latency for the support assistant from 6.2 s to 1.9 s. I moved retrieval to a hybrid index. "
    "As a result, agents kept using it during calls.\n\n"
    "2. Shipped an evaluation gate for model releases. I wrote 400 graded questions with the support team.\n\n"
    "3. Grew two engineers into owning deployments. I paired with them on three releases.\n"
)
FOCUS = (
    "1. Take the evaluation gate to every product team. I will run two workshops with the platform team. "
    "Success measure: four teams gate releases on it by June.\n"
)


def run(main, *argv: str) -> tuple[int, str]:
    out = io.StringIO()
    old = sys.argv
    sys.argv = ["prog", *argv]
    try:
        with contextlib.redirect_stdout(out):
            code = main()
    finally:
        sys.argv = old
    return code, out.getvalue()


class WorkspaceCase(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "review"
        init_workspace.init(self.root, "default")
        self.answer("01-outcomes", OUTCOMES)
        self.answer("04-focus", FOCUS)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def answer(self, qid: str, text: str) -> Path:
        path = self.root / "answers" / f"{qid}.txt"
        path.write_text(text, encoding="utf-8")
        return path

    def set_privacy(self, names: str) -> None:
        cfg = self.root / "review.toml"
        cfg.write_text(cfg.read_text().replace("private_names = []", f"private_names = [{names}]"))


class InitTest(WorkspaceCase):
    def test_creates_layout_and_never_overwrites(self) -> None:
        for rel in (
            "review.toml",
            "notes/profile.md",
            "notes/evidence.md",
            "versions/README.md",
            "emphasis.txt",
        ):
            self.assertTrue((self.root / rel).exists(), rel)
        self.assertEqual(load(self.root).questions[0].id, "01-outcomes")
        (self.root / "notes/profile.md").write_text("mine")
        self.assertEqual(init_workspace.init(self.root, "default"), [])
        self.assertEqual((self.root / "notes/profile.md").read_text(), "mine")

    def test_simple_preset_has_word_limit(self) -> None:
        other = Path(self.tmp.name) / "simple"
        init_workspace.init(other, "simple")
        ws = load(other)
        self.assertEqual(ws.section("limits")["words"], 400)
        self.assertIn("02-challenges", [q.id for q in ws.questions])


class CheckTest(WorkspaceCase):
    def test_clean_answers_pass(self) -> None:
        code, out = run(check.main, str(self.root))
        self.assertEqual(code, 0, out)

    def test_over_limit_private_name_and_markdown_fail(self) -> None:
        self.set_privacy('"Priya"')
        self.answer("02-skills", "1. **Built** evals with Priya.\n- a bullet\n" + "x" * 4000)
        code, out = run(check.main, str(self.root))
        self.assertEqual(code, 1)
        self.assertIn("limit 4000 chars", out)
        self.assertIn("'Priya'", out)
        self.assertIn("markdown bold", out)
        self.assertIn("bullet", out)

    def test_repeated_figure_and_phrase_warn(self) -> None:
        self.answer(
            "02-skills",
            "1. I learned hybrid search and cut latency from 6.2 s to 1.9 s for the team.\n",
        )
        self.answer(
            "03-behaviors",
            "1. I paired with them on three releases. I moved retrieval to a hybrid index.\n",
        )
        code, out = run(check.main, str(self.root))
        self.assertEqual(code, 0)
        self.assertIn("figure 6.2 appears in 01-outcomes.txt, 02-skills.txt", out)
        self.assertIn("one story, one home", out)

    def test_private_name_must_be_whole_word(self) -> None:
        self.set_privacy('"Al"')
        self.answer("02-skills", "1. I built all of the alerting.\n")
        code, _ = run(check.main, str(self.root))
        self.assertEqual(code, 0)


class WordRoundTripTest(WorkspaceCase):
    def build(self) -> None:
        run(build_docx.main, str(self.root))

    def test_unedited_copy_syncs_to_same_text(self) -> None:
        self.build()
        for qid in ("01-outcomes", "04-focus"):
            synced = sync_docx.docx_to_text(self.root / "docx" / f"{qid}.docx")
            original = (self.root / "answers" / f"{qid}.txt").read_text()
            self.assertEqual(" ".join(synced.split()), " ".join(original.split()), qid)
        self.assertTrue((self.root / "docx" / "report.docx").exists())

    def test_hand_edit_blocks_build_then_syncs_back(self) -> None:
        self.build()
        path = self.root / "docx" / "01-outcomes.docx"
        doc = build_docx.Document(path)
        bullet = next(p for p in doc.paragraphs if p.text.startswith("I moved retrieval"))
        for run_ in bullet.runs[1:]:
            run_.text = ""
        bullet.runs[0].text = "I moved retrieval to a hybrid index with reranking."
        doc.save(path)  # within the same second as the build: detected by content, not by time
        with self.assertRaises(SystemExit):
            run(build_docx.main, str(self.root))
        draft = snapshot.snapshot(self.root, "Draft", "agent", None, dt.date(2026, 11, 30))
        self.assertFalse((draft / "docx").exists())
        _, out = run(sync_docx.main, str(self.root))
        self.assertIn("dry run", out)
        self.assertNotIn("reranking", (self.root / "answers" / "01-outcomes.txt").read_text())
        _, out = run(sync_docx.main, str(self.root), "--write")
        self.assertIn("build_docx.py --force", out)
        text = (self.root / "answers" / "01-outcomes.txt").read_text()
        self.assertIn("hybrid index with reranking. As a result, agents kept using it", text)
        self.assertTrue(text.startswith("1. Cut answer latency"))

    def test_paragraph_split_in_word_counts_as_an_edit(self) -> None:
        self.build()
        path = self.root / "docx" / "04-focus.docx"
        doc = build_docx.Document(path)
        doc.add_paragraph("Also mentor one engineer.", style="Heading 2")
        doc.save(path)
        run(sync_docx.main, str(self.root), "--write")
        paras = (self.root / "answers" / "04-focus.txt").read_text().split("\n\n")
        self.assertEqual(paras[-1].strip(), "Also mentor one engineer.")

    def test_removed_answer_retires_its_word_copy(self) -> None:
        self.build()
        (self.root / "answers" / "04-focus.txt").unlink()
        run(build_docx.main, str(self.root))
        self.assertFalse((self.root / "docx" / "04-focus.docx").exists())
        self.assertTrue((self.root / "docx" / "01-outcomes.docx").exists())

    def test_sync_writes_back_to_the_folder_the_copies_were_built_from(self) -> None:
        alt = self.root / "versions" / "v9" / "answers"
        alt.mkdir(parents=True)
        (alt / "04-focus.txt").write_text(FOCUS)
        out = self.root / "versions" / "v9" / "docx"
        run(build_docx.main, str(self.root), "--answers", str(alt), "--out", str(out))
        doc = build_docx.Document(out / "04-focus.docx")
        doc.add_paragraph("Also mentor one engineer.", style="Heading 2")
        doc.save(out / "04-focus.docx")
        run(sync_docx.main, str(self.root), "--docx", str(out), "--write")
        self.assertIn("Also mentor one engineer.", (alt / "04-focus.txt").read_text())
        self.assertNotIn("Also mentor", (self.root / "answers" / "04-focus.txt").read_text())

    def test_missing_word_copy_is_not_current(self) -> None:
        self.build()
        (self.root / "docx" / "04-focus.docx").unlink()
        draft = snapshot.snapshot(self.root, "Draft", "agent", None, dt.date(2026, 11, 30))
        self.assertFalse((draft / "docx").exists())

    def test_theme_colours_sections_and_table_headers_unless_mono(self) -> None:
        (self.root / "answers" / "00-goals.md").write_text("# Goals\n\n| Goal | Status |\n|---|---|\n| G1 | Met |\n")
        self.build()
        doc = build_docx.Document(self.root / "docx" / "report.docx")
        self.assertEqual(str(doc.styles["Heading 1"].font.color.rgb), "0B5CAD")
        header = doc.tables[0].cell(0, 0)
        self.assertIn('w:fill="0B5CAD"', header._tc.xml)
        self.assertEqual(str(header.paragraphs[0].runs[0].font.color.rgb), "FFFFFF")
        sections = [p.text for p in doc.paragraphs if p.style.name == "Heading 1"]
        self.assertEqual(sections, ["GOALS", "BUSINESS OUTCOMES", "NEXT-YEAR FOCUS"])
        cfg = self.root / "review.toml"
        cfg.write_text(cfg.read_text().replace('theme = "color"', 'theme = "mono"'))
        run(build_docx.main, str(self.root), "--force")
        doc = build_docx.Document(self.root / "docx" / "report.docx")
        self.assertEqual(str(doc.styles["Heading 1"].font.color.rgb), "000000")
        self.assertNotIn("w:shd", doc.tables[0].cell(0, 0)._tc.xml)


class CheckPagesTest(WorkspaceCase):
    def test_private_name_in_markdown_page_fails(self) -> None:
        self.set_privacy('"Priya"')
        (self.root / "answers" / "00-goals.md").write_text("# Goals\n\nMet, with help from Priya.\n")
        code, out = run(check.main, str(self.root))
        self.assertEqual(code, 1)
        self.assertIn("00-goals.md:3: private name or excluded term: 'Priya'", out)


class SnapshotTest(WorkspaceCase):
    def test_versions_only_on_change_and_logs_source(self) -> None:
        today = dt.date(2026, 11, 30)
        first = snapshot.snapshot(self.root, "First draft", "agent", None, today)
        self.assertEqual(first.name, "v1")
        self.assertFalse((first / "docx").exists())
        self.assertIsNone(snapshot.snapshot(self.root, "No change", "agent", None, today))
        self.answer("04-focus", FOCUS.replace("June", "May"))
        run(build_docx.main, str(self.root))
        second = snapshot.snapshot(self.root, "Manager moved the date", "manager", None, today)
        self.assertEqual(second.name, "v2")
        self.assertTrue((second / "docx" / "04-focus.docx").exists())
        self.assertIn("May", (second / "answers" / "04-focus.txt").read_text())
        self.assertIn("June", (first / "answers" / "04-focus.txt").read_text())
        index = (self.root / "versions" / "README.md").read_text()
        self.assertIn("| v2 | 2026-11-30 | manager | Manager moved the date |", index)

    def test_named_snapshot_marks_a_milestone_without_changes(self) -> None:
        today = dt.date(2026, 11, 30)
        snapshot.snapshot(self.root, "Draft", "agent", None, today)
        final = snapshot.snapshot(self.root, "As submitted", "hr-tool", "final", today)
        self.assertEqual(final.name, "final")
        with self.assertRaises(SystemExit):
            snapshot.snapshot(self.root, "Again", "hr-tool", "final", today)


if __name__ == "__main__":
    unittest.main()
