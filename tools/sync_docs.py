"""Regenerate file tables in folder READMEs and the branch tree in the root README.

Only text between marker comments is rewritten:
  <!-- FILES_START --> ... <!-- FILES_END -->   in each folder README
  <!-- TREE_START -->  ... <!-- TREE_END -->    in the root README

Run (the Action does this for you):
    python tools/sync_docs.py --write
"""
from __future__ import annotations
import ast
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".venv", "__pycache__", "node_modules", ".github", "tools"}
FILES_START, FILES_END = "<!-- FILES_START -->", "<!-- FILES_END -->"
TREE_START, TREE_END = "<!-- TREE_START -->", "<!-- TREE_END -->"


def branch() -> str:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"], text=True
        ).strip()
    except Exception:
        return "unknown"


def visible(folder: Path):
    return sorted(
        (p for p in folder.iterdir()
         if p.name not in SKIP_DIRS and not p.name.startswith(".")),
        key=lambda p: (p.is_file(), p.name.lower()),
    )


def first_doc_line(py: Path) -> str:
    try:
        doc = ast.get_docstring(ast.parse(py.read_text(encoding="utf-8")))
        if doc:
            return doc.strip().splitlines()[0]
    except (SyntaxError, UnicodeDecodeError, OSError):
        pass
    return ""


def describe(p: Path) -> str:
    if p.is_dir():
        return "folder"
    if p.suffix == ".py":
        return first_doc_line(p) or "—"
    return "—"


def render_table(folder: Path) -> str:
    lines = ["| File | Purpose |", "|---|---|"]
    for e in visible(folder):
        name = f"{e.name}/" if e.is_dir() else f"`{e.name}`"
        lines.append(f"| {name} | {describe(e)} |")
    return "\n".join(lines)


def render_tree(folder: Path, prefix: str = "") -> list[str]:
    out, entries = [], visible(folder)
    for i, e in enumerate(entries):
        last = i == len(entries) - 1
        out.append(f"{prefix}{'└── ' if last else '├── '}{e.name}{'/' if e.is_dir() else ''}")
        if e.is_dir():
            out.extend(render_tree(e, prefix + ("    " if last else "│   ")))
    return out


def inject(path: Path, start: str, end: str, body: str, write: bool) -> bool:
    text = path.read_text(encoding="utf-8")
    pat = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pat.search(text):
        return False
    new = pat.sub(lambda m: f"{start}\n{body}\n{end}", text)
    if new == text:
        return False
    if write:
        path.write_text(new, encoding="utf-8")
    return True


def main() -> None:
    write = "--write" in sys.argv

    for readme in ROOT.rglob("README.md"):
        rel = readme.relative_to(ROOT)
        if any(s in rel.parts for s in SKIP_DIRS):
            continue
        if inject(readme, FILES_START, FILES_END, render_table(readme.parent), write):
            print(("updated " if write else "would update ") + str(rel))

    root_readme = ROOT / "README.md"
    if root_readme.exists():
        tree = "\n".join([f"python-drafts/ (branch: {branch()})"] + render_tree(ROOT))
        body = "```text\n" + tree + "\n```"
        if inject(root_readme, TREE_START, TREE_END, body, write):
            print(("updated " if write else "would update ") + "README.md")

    if not write:
        print("\nPreview only. Re-run with --write to apply.")


if __name__ == "__main__":
    main()
