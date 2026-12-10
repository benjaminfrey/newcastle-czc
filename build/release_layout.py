#!/usr/bin/env python3
"""release_layout.py -- where each file of a release lives (Ben, 2026-12-10).

  releases/<version>/
    Summary of Changes <version>.md/.pdf        (kind "summary")
    Use Table Changes <version>.md/.pdf         (kind "use-table-changes")
    markdown/   every other .md
    pdf/        every other .pdf
    records/    kind "record": release-plan.json, ships.json, frozen-from.json

The release plan keeps bare file names; this rule decides the folder, from the
artifact's kind and the file's extension. Leaf builders write flat into
staging, `arrange` moves each planned file into its folder, and the gate
checks the arranged tree.

  release_layout.py arrange PLAN.json DIR
Exit 0 silently; exit 1 with `release_layout: ` lines on a malformed plan or a
failed move.
Spec: specs/2026-12-10-release-folder-layout-design.md
"""
import json
import sys
from pathlib import Path

SUBDIRS = ("markdown", "pdf", "records")
TOP_KINDS = {"summary", "use-table-changes"}


def subdir(name: str, kind: str) -> str:
    """The folder a planned file lives in; "" is the release folder itself."""
    if kind in TOP_KINDS:
        return ""
    if kind == "record":
        return "records"
    low = name.lower()
    if low.endswith(".md"):
        return "markdown"
    if low.endswith(".pdf"):
        return "pdf"
    return ""


def relpath(name: str, kind: str) -> str:
    sub = subdir(name, kind)
    return f"{sub}/{name}" if sub else name


def planned(plan) -> list:
    """[(name, kind)]; raises ValueError on a malformed plan."""
    if not isinstance(plan, dict) or not isinstance(plan.get("artifacts"), list):
        raise ValueError("plan is not a JSON object with an artifacts list")
    out = []
    for i, a in enumerate(plan["artifacts"]):
        if not isinstance(a, dict) or not isinstance(a.get("kind"), str) \
                or not isinstance(a.get("files"), list) \
                or not all(isinstance(f, str) for f in a["files"]):
            raise ValueError(f"plan artifact {i} is malformed")
        out.extend((f, a["kind"]) for f in a["files"])
    return out


def arrange(plan, dir: Path) -> None:
    """Move each planned file found flat in `dir` into its folder."""
    dir = Path(dir)
    for name, kind in planned(plan):
        sub = subdir(name, kind)
        src = dir / name
        if not sub or not src.is_file() or src.is_symlink():
            continue
        (dir / sub).mkdir(exist_ok=True)
        src.rename(dir / sub / name)


def main(argv) -> int:
    if len(argv) != 4 or argv[1] != "arrange":
        print("release_layout: usage: release_layout.py arrange PLAN.json DIR", file=sys.stderr)
        return 1
    try:
        plan = json.loads(Path(argv[2]).read_text(encoding="utf-8"))
        arrange(plan, Path(argv[3]))
    except (OSError, ValueError) as e:
        print(f"release_layout: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
