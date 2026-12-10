# Release Folder Layout Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Every release folder puts its Markdown in `markdown/`, its PDFs in `pdf/` and its machine records in `records/`, with the Summary and the Use Table Changes memo at the top.

**Architecture:** One rule (`build/release_layout.py`) maps each planned file to its folder from its plan `kind` and extension. Leaf builders still write flat into staging; the driver arranges staging by the rule, the gate checks the arranged tree, and placement moves it into place. The adoption scripts read and write by the same rule.

**Tech Stack:** bash, Python 3.14, PyMuPDF, pytest.

**Spec:** `specs/2026-12-10-release-folder-layout-design.md`

## Global Constraints

- Folders: `markdown/`, `pdf/`, `records/`. At the top: `Summary of Changes <version>.md/.pdf` and `Use Table Changes <version>.md/.pdf`.
- Kinds: `summary` and `use-table-changes` → top; `record` → `records/`; every other kind → by extension (`.md` → `markdown/`, `.pdf` → `pdf/`).
- No change to leaf builders, file names, `release_plan.py`, `ships.json`, or the residue and identity gates.
- Do not edit `build/permit-review/`, `docs/*.pdf`, or `style/`.
- Stage files by name; commit trailer `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- `releases/v1.0*` and every release before v1.3.1-draft stay as tagged.

## Review Focus

1. A Summary-only release folder that already exists: the build adds the folders beside the hand-written Summary and never rewrites it. Test in Task 3.
2. A stray file inside `pdf/` or `markdown/` (a `.DS_Store`, a leftover from a re-run): the gate refuses it as it does at the top. Test in Task 2.
3. A planned file found in the wrong folder (a `.md` in `pdf/`): the gate reports it missing from its own folder and unplanned where it sits. Test in Task 2.
4. File permissions inside the folders: every file is 644 and every folder 755 after placement, as at the top now. Test in Task 3.
5. An adoption packet built before this change (flat, like v1.0): `build-adopted.sh` refuses clearly, naming the path it looked for, rather than failing deep in a render. Test in Task 4.

---

### Task 1: The layout rule

**Files:**
- Create: `build/release_layout.py`
- Test: `build/tests/test_release_layout.py`

**Interfaces:**
- Produces: `SUBDIRS = ("markdown", "pdf", "records")`; `subdir(name: str, kind: str) -> str` (returns `""` for the top); `relpath(name: str, kind: str) -> str` (`"pdf/X.pdf"` or `"X.md"`); `arrange(plan: dict, dir: Path) -> None` moves each planned file present flat in `dir` into its folder, creating folders as needed, and leaves anything unplanned where it is (the gate judges it). CLI: `python3 build/release_layout.py arrange PLAN.json DIR` (exit 0 silently; exit 1 with `release_layout: ` lines on a malformed plan).

- [ ] **Step 1: Write the failing tests**

```python
def test_memos_stay_at_the_top():
    assert subdir("Summary of Changes v9.9-draft.md", "summary") == ""
    assert subdir("Use Table Changes v9.9-draft.pdf", "use-table-changes") == ""

def test_records_go_to_records():
    assert subdir("release-plan.json", "record") == "records"
    assert subdir("frozen-from.json", "record") == "records"

def test_code_files_go_by_extension():
    for kind in ("integrated", "integrated-redline", "standalone", "standalone-redline"):
        assert subdir("X.md", kind) == "markdown" and subdir("X.pdf", kind) == "pdf"

def test_arrange_moves_planned_files_and_leaves_others(tmp_path):
    # plan with integrated (pdf+md), summary (md), record (json); plus a stray file
    # after arrange: pdf/…pdf, markdown/…md, records/release-plan.json, Summary at top, stray at top
```

- [ ] **Step 2:** `python3 -m pytest build/tests/test_release_layout.py -q` — Expected: FAIL (module missing).
- [ ] **Step 3:** Implement `build/release_layout.py` per the Interfaces block.
- [ ] **Step 4:** Same command — Expected: all pass.
- [ ] **Step 5: Commit** `git add build/release_layout.py build/tests/test_release_layout.py` — "release layout: one rule for markdown/, pdf/ and records/".

### Task 2: The gate checks the arranged tree

**Files:**
- Modify: `build/release_gate.py` (`_name_problem`, `check`, docstring)
- Test: `build/tests/test_release_gate.py` (fixtures write files at `release_layout.relpath`)

**Interfaces:**
- Consumes: `release_layout.subdir`, `release_layout.SUBDIRS`.
- Produces: `check(plan, dir) -> list[str]` unchanged in signature; problems name the relative path (`pdf/X.pdf: planned file is missing`).

- [ ] **Step 1: Write the failing tests** (and move existing fixtures to the layout)

```python
def test_planned_files_are_checked_in_their_folders(...):    # a layout-correct release passes
def test_a_file_in_the_wrong_folder_is_refused(...):          # .md in pdf/ → "markdown/X.md: planned file is missing" and "pdf/X.md: file is not in the release plan"
def test_a_stray_file_in_a_folder_is_refused(...):            # pdf/.DS_Store → "pdf/.DS_Store: file is not in the release plan"
def test_an_unknown_folder_or_deeper_nesting_is_refused(...): # extras/ → "extras: folder is not in the release layout"; pdf/sub/ → refused
def test_the_hand_written_summary_pdf_is_allowed_at_the_top(...)
```

- [ ] **Step 2:** `python3 -m pytest build/tests/test_release_gate.py -q` — Expected: the new tests FAIL.
- [ ] **Step 3:** Planned names stay bare (the existing bare-name rule holds); each resolves to `dir/subdir/name` and must be a direct child of that folder. The unplanned scan walks the top and each of `SUBDIRS`; any other folder, or a folder inside a layout folder, is a problem.
- [ ] **Step 4:** Same command — Expected: all pass.
- [ ] **Step 5: Commit** `git add build/release_gate.py build/tests/test_release_gate.py` — "release gate: check each file in its folder; refuse strays anywhere".

### Task 3: The driver arranges, gates and places the tree

**Files:**
- Modify: `build/build-release.sh` (header sequence comment; after step 6 call `release_layout.py arrange "$PLAN" "$STAGING"`; step 8 permissions, placement, count, recap)
- Test: `build/tests/test_build_release.py` (`_names` and path reads follow the layout)

**Interfaces:**
- Consumes: the `release_layout.py arrange` CLI from Task 1; the gate from Task 2.

- [ ] **Step 1: Write the failing tests**

```python
def test_a_release_is_laid_out_in_folders(...):
    # top == {Summary .md, markdown, pdf, records}; markdown/ holds only .md, pdf/ only .pdf;
    # records/ == {"release-plan.json", "ships.json"}
def test_a_kept_summary_sits_beside_the_folders(...):   # existing Summary-only dir; Summary bytes unchanged
def test_permissions_inside_the_folders(...):           # every file 0o644, every folder 0o755
def test_the_final_line_counts_every_file(...):         # "Release <v>: N file(s)" counts files in folders, not folders
```

- [ ] **Step 2:** `python3 -m pytest build/tests/test_build_release.py -q` — Expected: the new tests FAIL.
- [ ] **Step 3:** In step 8: `find "$STAGING" -mindepth 1 -type d -exec chmod 755` and `-type f -exec chmod 644`; placement into an existing Summary-only dir moves the top-level entries (folders included) except the kept Summary files; `COUNT` counts files at any depth, excluding hidden; the PDF recap finds PDFs at any depth.
- [ ] **Step 4:** Same command — Expected: all pass.
- [ ] **Step 5: Commit** `git add build/build-release.sh build/tests/test_build_release.py` — "release driver: lay a release out in markdown/, pdf/ and records/".

### Task 4: Adoption reads and writes the layout

**Files:**
- Modify: `build/build-adoption.sh` (`PROVENANCE="$OUT/records/frozen-from.json"`; the closing instructions name the folders); `build/build-adopted.sh` (`MEETING_MD` from `releases/$VERSION/markdown/`, `PROVENANCE` from `releases/$VERSION/records/`; copy the adopted `.md` into `$FINAL_OUTDIR/markdown/` and `.pdf` into `$FINAL_OUTDIR/pdf/`; `FINAL_PDF` follows)
- Test: `build/tests/test_build_adoption.py`, `build/tests/test_build_adopted.py` (fixture packets use the layout)

- [ ] **Step 1: Write the failing tests**

```python
def test_the_freeze_writes_provenance_into_records(...):   # releases/v9.0/records/frozen-from.json exists; none at the top
def test_the_adopted_edition_is_laid_out_in_folders(...):  # <v>-adopted/markdown/*.md and pdf/*.pdf
def test_a_flat_packet_is_refused_by_name(...):            # meeting .md only at the top → exit 1, stderr names markdown/<name>.md
```

- [ ] **Step 2:** `python3 -m pytest build/tests/test_build_adoption.py build/tests/test_build_adopted.py -q` — Expected: the new tests FAIL.
- [ ] **Step 3:** Make the edits above; `build-adopted.sh` checks `MEETING_MD` and `PROVENANCE` exist before any gate and refuses with the path it looked for.
- [ ] **Step 4:** Same command — Expected: all pass. (`test_build_adopted`'s read of the shipped flat `releases/v1.0-adopted/` is unchanged.)
- [ ] **Step 5: Commit** `git add build/build-adoption.sh build/build-adopted.sh build/tests/test_build_adoption.py build/tests/test_build_adopted.py` — "adoption: frozen-from.json in records/; the adopted edition in markdown/ and pdf/".

### Task 5: v1.3.1-draft, the docs, the records

**Files:**
- Move: `releases/v1.3.1-draft/` (`git mv` the `.md` and `.json` files by the rule; move its gitignored PDFs in this worktree and in the main checkout once merged)
- Modify: `.claude/skills/czc-release/SKILL.md`, `build/ADOPTION-SPEC.md` (where it lists packet contents), `CLAUDE.md` (the `releases/` repo-map line), `OPEN_ITEMS.md`

- [ ] **Step 1:** Arrange v1.3.1-draft with `python3 build/release_layout.py arrange "releases/v1.3.1-draft/release-plan.json" releases/v1.3.1-draft` run on a scratch copy first, then reproduce with `git mv` per file. Verify: `python3 build/release_gate.py "releases/v1.3.1-draft/records/release-plan.json" releases/v1.3.1-draft` → `release_gate: N file(s) checked` (the PDFs are present in this worktree).
- [ ] **Step 2:** Docs. Skill: the layout, and the gotcha "release PDFs are gitignored and do not travel through a merge: build in the main checkout, or copy `pdf/` across after merging". ADOPTION-SPEC: packet contents by folder. CLAUDE.md: `releases/<version>/` line names the folders. OPEN_ITEMS: the permit app's `build_edition.py` must read `records/frozen-from.json` before the next adoption.
- [ ] **Step 3:** Full suite in the background: `python3 -m pytest build/tests -q` — Expected: all pass (849 + the new tests).
- [ ] **Step 4: Commit** each file by name — "releases: v1.3.1-draft in the new layout; docs and records".
