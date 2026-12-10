"""The release folder layout (Ben, 2026-12-10).

Markdown in markdown/, PDFs in pdf/, machine records in records/; the Summary
and the Use Table Changes memo at the top. Spec:
specs/2026-12-10-release-folder-layout-design.md
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import release_layout  # noqa: E402
from release_layout import SUBDIRS, arrange, relpath, subdir  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
VER = "v9.9-draft"


def test_memos_stay_at_the_top():
    assert subdir(f"Summary of Changes {VER}.md", "summary") == ""
    assert subdir(f"Summary of Changes {VER}.pdf", "summary") == ""
    assert subdir(f"Use Table Changes {VER}.pdf", "use-table-changes") == ""


def test_records_go_to_records():
    assert subdir("release-plan.json", "record") == "records"
    assert subdir("ships.json", "record") == "records"
    assert subdir("frozen-from.json", "record") == "records"


def test_code_files_go_by_extension():
    for kind in ("integrated", "integrated-redline", "standalone", "standalone-redline"):
        assert subdir("X.md", kind) == "markdown"
        assert subdir("X.pdf", kind) == "pdf"
    assert relpath("X.pdf", "standalone") == "pdf/X.pdf"
    assert relpath(f"Summary of Changes {VER}.md", "summary") == f"Summary of Changes {VER}.md"
    assert SUBDIRS == ("markdown", "pdf", "records")


def _plan():
    return {"version": VER, "artifacts": [
        {"kind": "integrated", "article": None, "files": ["Code.pdf", "Code.md"]},
        {"kind": "summary", "article": None, "files": [f"Summary of Changes {VER}.md"]},
        {"kind": "record", "article": None, "files": ["release-plan.json", "ships.json"]},
    ]}


def test_arrange_moves_planned_files_and_leaves_others(tmp_path):
    for n in ("Code.pdf", "Code.md", f"Summary of Changes {VER}.md", "release-plan.json",
              "ships.json", "stray.txt"):
        (tmp_path / n).write_text("x")
    arrange(_plan(), tmp_path)
    assert (tmp_path / "pdf" / "Code.pdf").is_file()
    assert (tmp_path / "markdown" / "Code.md").is_file()
    assert (tmp_path / "records" / "release-plan.json").is_file()
    assert (tmp_path / "records" / "ships.json").is_file()
    assert (tmp_path / f"Summary of Changes {VER}.md").is_file()
    assert (tmp_path / "stray.txt").is_file()          # the gate judges strays
    assert not (tmp_path / "Code.pdf").exists()


def test_the_cli_arranges_and_refuses_a_malformed_plan(tmp_path):
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(_plan()))
    d = tmp_path / "rel"
    d.mkdir()
    (d / "Code.pdf").write_text("x")
    r = subprocess.run([sys.executable, str(REPO / "build/release_layout.py"), "arrange", str(p), str(d)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert (d / "pdf" / "Code.pdf").is_file()
    p.write_text("[]")
    r = subprocess.run([sys.executable, str(REPO / "build/release_layout.py"), "arrange", str(p), str(d)],
                       capture_output=True, text=True)
    assert r.returncode == 1 and r.stderr.startswith("release_layout: ")
