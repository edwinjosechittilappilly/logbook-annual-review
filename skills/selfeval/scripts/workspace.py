"""Read a self-evaluation workspace: review.toml and the answer files it names.

Shared by every script in this folder. Standard library only (Python 3.11+).
"""

import hashlib
import json
import os
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

CONFIG = "review.toml"
ANSWERS = "answers"
# Written into the Word folder by build_docx.py: content hashes of the answers it read and the files it wrote.
STAMP = ".last-build"


@dataclass(frozen=True)
class Question:
    id: str
    kind: str
    prompt: str
    items: int
    title: str = ""  # short section heading for the Word report, e.g. "Business outcomes"

    @property
    def filename(self) -> str:
        return f"{self.id}.txt"


@dataclass(frozen=True)
class Workspace:
    root: Path
    config: dict

    @property
    def questions(self) -> list[Question]:
        return [
            Question(
                q["id"],
                q.get("kind", "free"),
                q.get("prompt", q["id"]),
                int(q.get("items", 0)),
                q.get("title", ""),
            )
            for q in self.config.get("questions", [])
        ]

    def section(self, name: str) -> dict:
        return self.config.get(name, {})

    def answer_path(self, question: Question, folder: Path | None = None) -> Path:
        return (folder or self.root / ANSWERS) / question.filename


def load(root: Path) -> Workspace:
    path = root / CONFIG
    if not path.exists():
        raise SystemExit(f"{path} not found: run init_workspace.py first, or pass the workspace folder")
    with path.open("rb") as f:
        return Workspace(root, tomllib.load(f))


# Paragraphs are separated by a blank line; a numbered paragraph starts "1. ".
NUMBERED = re.compile(r"(\d+)\.\s+(.*)", re.S)


def paragraphs(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def folder_hashes(folder: Path) -> dict[str, str]:
    """Hashes of the files directly in folder (hidden and Word lock files excluded)."""
    if not folder.is_dir():
        return {}
    return {
        p.name: file_hash(p) for p in sorted(folder.iterdir()) if p.is_file() and not p.name.startswith((".", "~$"))
    }


def read_stamp(out: Path) -> dict:
    """{"source": answer folder relative to out, "answers": {name: hash}, "outputs": {name: hash}} from the last
    build, or empty values."""
    try:
        data = json.loads((out / STAMP).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = {}
    return {"source": data.get("source", ""), "answers": data.get("answers", {}), "outputs": data.get("outputs", {})}


def write_stamp(out: Path, src: Path, outputs: dict[str, str]) -> None:
    data = {"source": os.path.relpath(src, out), "answers": folder_hashes(src), "outputs": outputs}
    (out / STAMP).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def build_source(out: Path) -> Path | None:
    """The answer folder the Word copies in out/ were built from."""
    source = read_stamp(out)["source"]
    return (out / source).resolve() if source else None


def edited_since_build(out: Path) -> list[Path]:
    """Files the last build wrote whose content has changed since: Word copies edited by hand."""
    outputs = read_stamp(out)["outputs"]
    return [out / name for name, h in sorted(outputs.items()) if (out / name).exists() and file_hash(out / name) != h]


def outputs_current(out: Path, answers: Path) -> bool:
    """True when out/ holds every file the last build wrote, built from exactly the answers now in answers/."""
    stamp = read_stamp(out)
    complete = bool(stamp["outputs"]) and all((out / name).exists() for name in stamp["outputs"])
    return complete and stamp["answers"] == folder_hashes(answers)
