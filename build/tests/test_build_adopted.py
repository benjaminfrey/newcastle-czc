"""The adopted edition: same content as the voters saw, different chrome only."""
import json
import os
import shutil
import subprocess
import sys
from contextlib import contextmanager
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "build"))


def meeting_name(version):
    """The meeting edition's filename, from the one shared shell definition, so
    these tests break loudly if the producer is renamed without them."""
    r = subprocess.run(
        ["bash", "-c",
         f'source "{REPO}/build/adoption-name.sh"; czc_integrated_name meeting "{version}"'],
        capture_output=True, text=True, check=True)
    return r.stdout


def lay_out(meeting_dir):
    """Move a flat build's .md and .pdf into markdown/ and pdf/, as the release
    driver lays out a Town Meeting packet (Ben, 2026-12-10)."""
    for p in list(meeting_dir.iterdir()):
        sub = {".md": "markdown", ".pdf": "pdf"}.get(p.suffix) if p.is_file() else None
        if sub and not p.name.startswith("Summary of Changes"):
            (meeting_dir / sub).mkdir(exist_ok=True)
            p.rename(meeting_dir / sub / p.name)


def write_provenance(meeting_dir, version, tree=None):
    """Stand in for build-adoption.sh's freeze record.

    build-adopted.sh now requires it: it is the only thing tying the tag to the
    content the voters saw. These tests exercise the gates DOWNSTREAM of the
    freeze, so they synthesise the record rather than paying for a real
    freeze (which builds the packet, the baseline redline and the standalone).
    Pass `tree` to simulate a tag that was moved after the freeze."""
    if tree is None:
        tree = subprocess.run(
            ["git", "rev-parse", f"{version}^{{commit}}:source"],
            cwd=REPO, capture_output=True, text=True, check=True).stdout.strip()
    meeting_dir.mkdir(parents=True, exist_ok=True)
    lay_out(meeting_dir)
    (meeting_dir / "records").mkdir(exist_ok=True)
    (meeting_dir / "records" / "frozen-from.json").write_text(json.dumps({
        "version": version,
        "meeting_date": "March 1, 2099",
        "frozen_on": "March 1, 2099",
        "frozen_from_commit": "0" * 40,
        "frozen_source_tree": tree,
    }))


@contextmanager
def _temp_tag(version):
    """A real, LOCAL git tag + the releases/<version>[-adopted] dirs it can
    produce, torn down afterward regardless of test outcome. Uses version
    numbers no real release would ever use, to make a leftover from a failed
    test run unmistakable rather than confusable with a real draft/adoption."""
    meeting_dir = REPO / "releases" / version
    adopted_dir = REPO / "releases" / f"{version}-adopted"
    assert not meeting_dir.exists(), f"{meeting_dir} already exists — leftover from a prior run?"
    assert not adopted_dir.exists(), f"{adopted_dir} already exists — leftover from a prior run?"
    subprocess.run(["git", "tag", version], cwd=REPO, check=True)
    try:
        yield meeting_dir, adopted_dir
    finally:
        subprocess.run(["git", "tag", "-d", version], cwd=REPO, capture_output=True)
        for d in (meeting_dir, adopted_dir):
            if d.exists():
                shutil.rmtree(d)


def test_refuses_a_decimal_version():
    r = subprocess.run(["bash", "build/build-adopted.sh", "v1.1-draft", "March 15, 2027"],
                       cwd=REPO, capture_output=True, text=True)
    assert r.returncode != 0


def test_refuses_when_the_meeting_edition_tag_does_not_exist():
    r = subprocess.run(["bash", "build/build-adopted.sh", "v9.0", "March 15, 2027"],
                       cwd=REPO, capture_output=True, text=True)
    assert r.returncode != 0
    assert "tag" in (r.stdout + r.stderr).lower()


def test_residue_gate_targets_chrome_not_the_word_draft():
    """The Code's own text says 'the Planning Board ... drafts the official map'.
    A gate that fails on that would be deleted the first time it fired."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "residue", REPO / "build" / "adopted_residue.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    ok_text = "The Planning Board, or its designnee, drafts the official map."
    assert mod.find_residue(ok_text) == []

    bad = "INTEGRATED DRAFT — NOT ADOPTED"
    assert mod.find_residue(bad) != []

    bad2 = "Draft v1.0"
    assert mod.find_residue(bad2) != []


def test_residue_gate_checks_the_filename_too():
    """Page-text scanning alone cannot see the artifact's own filename (Task 8
    review, Important 1) — the gate must also flag chrome carried in a path."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "residue", REPO / "build" / "adopted_residue.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    clean_text = "The Planning Board, or its designnee, drafts the official map."
    residue, damage = mod.check(clean_text, ["/tmp/x/Newcastle CZC (Adopted v1.0).pdf"])
    assert residue == []
    assert damage == []

    residue, _ = mod.check(clean_text, ["/tmp/x/Newcastle CZC (Integrated Draft v1.0).pdf"])
    assert residue != []


def test_refuses_and_leaves_no_release_dir_when_meeting_edition_is_missing():
    """The identity gate has nothing to compare against if the meeting edition
    was never built (or was pruned). This must refuse with a legible message
    naming the meeting edition — not a bare traceback — and, since the check
    happens before the (otherwise expensive) render, must leave no
    releases/<version>-adopted/ directory behind at all."""
    version = "v918.0"
    with _temp_tag(version) as (_meeting_dir, adopted_dir):
        r = subprocess.run(["bash", "build/build-adopted.sh", version, "March 1, 2099"],
                           cwd=REPO, capture_output=True, text=True)
        assert r.returncode != 0
        assert "meeting edition" in (r.stdout + r.stderr).lower()
        assert not adopted_dir.exists(), (
            "a refused run (missing meeting edition) left a shipped-looking "
            "release directory behind")


def test_identity_gate_failure_leaves_no_release_dir():
    """A refused run must not leave a complete, shipped-looking
    releases/<version>-adopted/ directory behind (Task 8 review, Important 2)
    — checked here for a LATE failure, after the (real, rendered) adopted
    build has already run, to prove the scratch-then-place ordering actually
    holds and this isn't only true for the early/cheap refusal paths."""
    version = "v917.0"
    with _temp_tag(version) as (meeting_dir, adopted_dir):
        env = {**os.environ, "ADOPTION_MODE": "meeting", "ADOPTION_EVENT_DATE": "March 1, 2099"}
        r = subprocess.run(["bash", "build/build-full-czc.sh", version, "March 1, 2099"],
                           cwd=REPO, env=env, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr

        assert (meeting_dir / f"{meeting_name(version)}.md").exists(), r.stdout
        write_provenance(meeting_dir, version)
        meeting_md = meeting_dir / "markdown" / f"{meeting_name(version)}.md"
        # Simulate the tagged source having diverged from the meeting edition on
        # disk -- exactly the case the identity gate exists to catch.
        with meeting_md.open("a", encoding="utf-8") as f:
            f.write("\nTAMPERED — this line was never voted on.\n")

        r2 = subprocess.run(["bash", "build/build-adopted.sh", version, "March 1, 2099"],
                            cwd=REPO, capture_output=True, text=True)
        assert r2.returncode != 0
        assert "differs" in (r2.stdout + r2.stderr).lower()
        assert not adopted_dir.exists(), (
            "a refused run (identity-gate failure, post-render) left a "
            "shipped-looking release directory behind")


def test_adopted_artifact_filenames_carry_no_draft_chrome():
    """The real regression for Important 1: build the adopted edition
    end-to-end and check the actual filenames it writes to disk, not just the
    gate's internal logic."""
    version = "v919.0"
    with _temp_tag(version) as (meeting_dir, adopted_dir):
        env = {**os.environ, "ADOPTION_MODE": "meeting", "ADOPTION_EVENT_DATE": "March 1, 2099"}
        r = subprocess.run(["bash", "build/build-full-czc.sh", version, "March 1, 2099"],
                           cwd=REPO, env=env, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        assert (meeting_dir / f"{meeting_name(version)}.md").exists()
        write_provenance(meeting_dir, version)

        r2 = subprocess.run(["bash", "build/build-adopted.sh", version, "March 1, 2099"],
                            cwd=REPO, capture_output=True, text=True)
        assert r2.returncode == 0, r2.stderr
        assert adopted_dir.exists()
        assert sorted(p.name for p in adopted_dir.iterdir()) == ["markdown", "pdf"]
        assert [p.suffix for p in (adopted_dir / "markdown").iterdir()] == [".md"]
        assert [p.suffix for p in (adopted_dir / "pdf").iterdir()] == [".pdf"]
        names = [p.name for p in adopted_dir.rglob("*") if p.is_file()]
        assert names, "the adopted build produced no files"
        for n in names:
            assert "draft" not in n.lower(), f"draft chrome survived in filename: {n!r}"


# --- The freeze and the adoption must be tied to the SAME content ------------
# build-adoption.sh renders the meeting edition from the WORKING TREE;
# build-adopted.sh renders the adopted edition from the TAG. Nothing used to
# assert those are the same content — and this repo's documented release habit
# is to move tags forward on a re-cut, which would have made the content-
# identity gate compare two equally-new artifacts and pass vacuously. The whole
# "cannot contain anything the voters did not see" property rested on an
# assumption nobody checked.

def test_refuses_without_a_freeze_record():
    version = "v916.0"
    with _temp_tag(version) as (meeting_dir, adopted_dir):
        (meeting_dir / "markdown").mkdir(parents=True, exist_ok=True)
        (meeting_dir / "markdown" / f"{meeting_name(version)}.md").write_text("# placeholder\n")
        r = subprocess.run(["bash", "build/build-adopted.sh", version, "March 1, 2099"],
                           cwd=REPO, capture_output=True, text=True)
        assert r.returncode != 0
        assert "freeze record" in (r.stdout + r.stderr).lower()
        assert not adopted_dir.exists()


def test_refuses_when_the_tag_was_moved_after_the_freeze():
    """The re-cut case, which is the realistic one: a tag moved forward onto
    newer source. The tree recorded at freeze no longer matches the tag's."""
    version = "v915.0"
    with _temp_tag(version) as (meeting_dir, adopted_dir):
        meeting_dir.mkdir(parents=True, exist_ok=True)
        (meeting_dir / f"{meeting_name(version)}.md").write_text("# placeholder\n")
        write_provenance(meeting_dir, version, tree="d" * 40)
        r = subprocess.run(["bash", "build/build-adopted.sh", version, "March 1, 2099"],
                           cwd=REPO, capture_output=True, text=True)
        assert r.returncode != 0
        out = (r.stdout + r.stderr).lower()
        assert "no longer points at the frozen source" in out
        assert not adopted_dir.exists()


def test_accepts_a_freeze_record_that_matches_the_tag():
    """The positive control: the gate must not be refusing everything."""
    version = "v914.0"
    with _temp_tag(version) as (meeting_dir, adopted_dir):
        meeting_dir.mkdir(parents=True, exist_ok=True)
        (meeting_dir / f"{meeting_name(version)}.md").write_text("# placeholder\n")
        write_provenance(meeting_dir, version)
        r = subprocess.run(["bash", "build/build-adopted.sh", version, "March 1, 2099"],
                           cwd=REPO, capture_output=True, text=True)
        # It still fails later (the placeholder body will not match the render),
        # but it must get PAST the provenance gate.
        assert "Freeze provenance verified" in r.stdout, (r.stdout, r.stderr)
        assert not adopted_dir.exists()


def _residue_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("residue", REPO / "build" / "adopted_residue.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_residue_only_mode_ignores_the_damage_check():
    """A markdown file for the adopted edition is checked for chrome; the Code's
    own 'drafts the official map' check stays on the PDF text."""
    r = subprocess.run([sys.executable, str(REPO / "build" / "adopted_residue.py"), "--residue-only"],
                       input="# Article 7\nText.\n", capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    r = subprocess.run([sys.executable, str(REPO / "build" / "adopted_residue.py"), "--residue-only"],
                       input="See the Integrated Draft PDF.\n", capture_output=True, text=True)
    assert r.returncode == 1


def test_the_shipped_adopted_md_would_fail_and_a_new_build_does_not(tmp_path):
    """The positive control: the v1.0 adopted markdown carries 'Integrated Draft'
    pointers and Article 3's old footer, so the md scan would have caught it.
    A fresh integrated draft markdown from today's build carries neither."""
    mod = _residue_mod()
    shipped = (REPO / "releases" / "v1.0-adopted" / "Newcastle CZC (Adopted v1.0).md").read_text()
    assert mod.find_residue(shipped) != []
    out = tmp_path / "out"
    r = subprocess.run(["bash", "build/build-full-czc.sh", "v0.98-draft", "January 1, 2027"],
                       cwd=REPO, env=dict(os.environ, OUT_DIR=str(out)), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    md = next(out.glob("*.md")).read_text()
    assert "integrated draft pdf" not in md.lower()
    assert [c for c in mod.find_residue(md) if c != "INTEGRATED DRAFT"] == []


def _probe_commit_with_article3_footer(tmp_path, footer):
    """A commit whose tree is HEAD's except Article 3's footer-date line.
    Built with a throwaway index, so HEAD, the real index and the working
    tree are never touched."""
    rel = "source/article-03-streets-roads-driveways.md"
    text = (REPO / rel).read_text()
    import re
    edited, n = re.subn(r'(?m)^footer-date:.*$', f'footer-date: "{footer}"', text, count=1)
    assert n == 1
    env = dict(os.environ, GIT_INDEX_FILE=str(tmp_path / "probe-index"))
    def git(*args, **kw):
        return subprocess.run(["git", *args], cwd=REPO, env=env, capture_output=True,
                              text=True, check=True, **kw).stdout.strip()
    git("read-tree", "HEAD")
    blob = subprocess.run(["git", "hash-object", "-w", "--stdin"], cwd=REPO, input=edited,
                          capture_output=True, text=True, check=True).stdout.strip()
    git("update-index", "--cacheinfo", f"100644,{blob},{rel}")
    tree = git("write-tree")
    return git("commit-tree", tree, "-p", "HEAD", "-m", "probe")


def test_the_adopted_markdown_scan_refuses_draft_chrome_the_other_gates_cannot_see(tmp_path):
    """Negative control for build-adopted.sh step 4b. The tagged source differs
    from the frozen meeting edition only in Article 3's footer-date, which the
    identity gate strips (frontmatter is chrome); the PDF does not print that
    footer text as 'Draft v...'. Only the markdown scan can refuse."""
    version = "v918.0"
    commit = _probe_commit_with_article3_footer(tmp_path, "Draft v9")
    with _temp_tag(version) as (meeting_dir, adopted_dir):
        subprocess.run(["git", "tag", "-f", version, commit], cwd=REPO, check=True,
                       capture_output=True)
        env = {**os.environ, "ADOPTION_MODE": "meeting", "ADOPTION_EVENT_DATE": "March 1, 2099"}
        r = subprocess.run(["bash", "build/build-full-czc.sh", version, "March 1, 2099"],
                           cwd=REPO, env=env, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        write_provenance(meeting_dir, version)
        r2 = subprocess.run(["bash", "build/build-adopted.sh", version, "March 1, 2099"],
                            cwd=REPO, capture_output=True, text=True)
        assert r2.returncode != 0, (r2.stdout, r2.stderr)
        assert "Draft v" in r2.stderr, r2.stderr
        assert "MARKDOWN" in r2.stderr, r2.stderr
        assert not adopted_dir.exists()


def test_a_flat_packet_is_refused_by_name():
    """Ben, 2026-12-10: a packet built before the folder layout (meeting edition at
    the top) is refused before any build, naming the path that was looked for."""
    version = "v919.0"
    with _temp_tag(version) as (meeting_dir, adopted_dir):
        meeting_dir.mkdir(parents=True, exist_ok=True)
        (meeting_dir / f"{meeting_name(version)}.md").write_text("# placeholder\n")
        r = subprocess.run(["bash", "build/build-adopted.sh", version, "March 1, 2099"],
                           cwd=REPO, capture_output=True, text=True)
        assert r.returncode != 0
        assert f"releases/{version}/markdown/{meeting_name(version)}.md" in r.stderr
        assert not adopted_dir.exists()
