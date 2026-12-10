# Nonconformity Setback Worksheet Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Take Table 8.3 out of Article 8, state its rule in h.3's own words, and build the Nonconformity Setback Worksheet (blank and example copies) as a Town form outside the Code.

**Architecture:** Two independent parts. (1) A text edit to `source/article-08-administration.md` §25.h and Table 8.2's note, with the tests that read them. (2) A native Typst form in a new `forms/` folder, one source with an `example` input, built to two PDFs by `build/build-form.sh`, with tests that compile it and tie its rules to h.3–h.4.

**Tech Stack:** Markdown + pandoc → Typst 0.14.2; Python 3.14 + pytest + PyMuPDF for tests; bash.

**Spec:** `specs/2026-12-10-nonconformity-setback-worksheet-design.md`

## Global Constraints

- The h.3 text is the spec's approved draft, verbatim (items 3 and a–e).
- No example anywhere in §25.h (Ben: "no example in the code").
- No "Appendix" and no "Exhibit 1"; the form's name is exactly "Nonconformity Setback Worksheet".
- The worksheet never claims to govern: it says "Article 8 Section 25.h.3–4 of the Core Zoning Code governs; this worksheet records the calculation."
- Floors 5 ft (primary) and 4 ft (accessory building or Additional Structure); the cap wins over the floor: "the larger of the rounded figure and the floor, but never more than the required setback."
- No "draft" / "not adopted" wording in `source/` (residue gate). Don't change `style/` (shared files trigger NEEDS-CALL for every Article).
- `forms/*.pdf` gitignored. Stage files by name; commit only at the plan's commit steps, ending with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Review Focus

1. A required setback below the floor (D5 0 ft, D6 accessory side 0 ft, SD 3 ft): the text and worksheet must give the required setback, not the floor — Task 1's text test pins "but never more than the required setback"; Task 2 pins the same sentence in the form.
2. The blank copy leaking example values (a reader filing a sheet that already says "D2" or "60 ft") — Task 2's blank-copy test.
3. Text and form drifting (a later edit to h.3's floors or the limit of three) — Task 2's drift test reads both files.
4. Table 8.2's `// md:` outline or chart still naming Table 8.3 — Task 1's test checks the whole Article for "Table 8.3".
5. The form failing to compile on CI's Typst (fonts not found → fallback font) — Task 2 compiles with `--font-path style/fonts` and asserts the PDF's fonts are Barlow.

---

### Task 1: The rule in h.3's words; Table 8.3 removed

**Files:**
- Modify: `source/article-08-administration.md` (§25.h item 3, the Table 8.3 caption and pipe table after h.4, and the Table 8.2 chart note `setbacks shrink by Table 8.3 (h.3).`)
- Test: `build/tests/test_nonconformity.py`

**Interfaces:**
- Consumes: existing helpers `_sub(letter)`, `_flat(s)`, `_glance_block()`, `_article(n)`, `reduced_setback(...)` in the test file.
- Produces: nothing other tasks use, except the sentence strings Task 2's drift test reads from h (listed in Step 1).

- [ ] **Step 1: Write the failing tests** (replace `test_worksheet_has_seven_steps_and_the_cap` and `test_table_8_3_states_the_rules_the_helper_computes`; edit the others named)

```python
def test_h3_states_the_reduction_in_its_own_words():
    h = _flat(_sub("h"))
    for s in ("reduced by right in proportion to how far the lot falls short",
              "as a share of the requirement; if more than one falls short, the largest is used",
              "multiplied by 100% minus the shortfall and rounded up to the next half foot",
              "The reduced setback is the larger of that figure and the floor in item 4.a, but never more than the required setback",
              "Maximum setbacks are not reduced",
              "records the calculation on the Nonconformity Setback Worksheet and files it with the Zoning Permit"):
        assert s in h, s

def test_table_8_3_is_gone_and_h_has_no_example():
    a8 = _article(8)
    assert "TABLE 8.3" not in a8 and "Table 8.3" not in a8
    h = _flat(_sub("h"))
    assert "For example" not in h and "× 30%" not in h and "SD-Rural Highway" not in h
```

- `test_worked_examples_match_the_district_tables`: keep the `reduced_setback` arithmetic (`== 60`), drop the `"200 ft × 30% = 60 ft" in _sub("h")` assertion.
- `test_the_chart_states_its_exceptions_in_the_texts_words`: expect `"On a lot this Code made too small, setbacks shrink by h.3."`.
- `test_which_parts_of_the_tables_govern`: docstring only (no Table 8.3 any more); assertions unchanged.

- [ ] **Step 2: Run to verify they fail**

Run: `python3 -m pytest build/tests/test_nonconformity.py -q`
Expected: FAIL in the two new tests and the chart test (current text still has Table 8.3).

- [ ] **Step 3: Edit the source** — h.3 to the spec's text (lettered a–e, four-space indent as the file's other sub-items); delete the `TABLE 8.3 …` caption and its table; change the chart note in the raw block. Check the `// md:` outline lines for the same note.

- [ ] **Step 4: Run to verify they pass**

Run: `python3 -m pytest build/tests/test_nonconformity.py build/tests/test_typst_tables.py build/tests/test_czc_md.py -q`
Expected: all pass.

- [ ] **Step 5: Build the Article 8 standalone into the scratchpad and look at §25.h**

Run: `OUT_DIR=<scratchpad>/v9.9 bash build/build-standalone.sh 8 v9.9-draft` (if `OUT_DIR` is refused, build then move `releases/v9.9-draft` out; leave `releases/` clean).
Expected: builds; h.3 renders a–e indented; no Table 8.3; page count noted (was 17).

- [ ] **Step 6: Commit**

```bash
git add source/article-08-administration.md build/tests/test_nonconformity.py
git commit -m "nonconformity: h.3 states the setback reduction; Table 8.3 leaves the Code (Ben)"
```

### Task 2: The Nonconformity Setback Worksheet

**Files:**
- Create: `forms/nonconformity-setback-worksheet.typ`, `build/build-form.sh`, `build/tests/test_setback_worksheet.py`
- Modify: `.gitignore` (add `forms/*.pdf`)

**Interfaces:**
- Consumes: the h.3/h.4 sentences from Task 1 (read from `source/article-08-administration.md` in the drift test).
- Produces: `bash build/build-form.sh [OUT_DIR]` → `OUT_DIR/Nonconformity Setback Worksheet.pdf` and `OUT_DIR/Nonconformity Setback Worksheet (Example).pdf` (default `OUT_DIR` = `forms/`); the `.typ` reads `sys.inputs.at("example", default: "false")`.

- [ ] **Step 1: Write the failing tests** in `build/tests/test_setback_worksheet.py`

```python
FORM = REPO / "forms/nonconformity-setback-worksheet.typ"

def test_the_worksheet_carries_the_texts_rules():      # drift guard vs h.3-h.4
    f = FORM.read_text(encoding="utf-8"); h = <h subsection of Art 8, flattened>
    for s in ("5 ft floor", "4 ft floor", "no more than 3",
              "the larger of the rounded figure and the floor, but never more than the required setback",
              "made nonconforming by this Code or an amendment to it",
              "Article 8 Section 25.h.3–4 of the Core Zoning Code governs; this worksheet records the calculation"):
        assert s in f, s
    assert "with a 5 ft floor" in h and "with a 4 ft floor" in h and "No more than three Additional Structures" in h

def test_both_copies_build(tmp_path):                   # runs build/build-form.sh tmp_path
    -> returncode 0; both PDFs exist; each is 1 page; fonts include "Barlow"

def test_the_blank_copy_has_no_example_values(tmp_path):
    blank text: "Nonconformity Setback Worksheet" in it; none of "D2", "60 ft", "EXAMPLE", "2027-014", "garage"

def test_the_example_copy_is_marked_and_worked(tmp_path):
    example text contains "EXAMPLE — not for filing", "D2 Neighborhood Residential", "25%", "75%", "9 ft", "4 ft"
```

(Build once per module with a module-scoped fixture.)

- [ ] **Step 2: Run to verify they fail**

Run: `python3 -m pytest build/tests/test_setback_worksheet.py -q`
Expected: FAIL (form and script do not exist).

- [ ] **Step 3: Write the form** — port v11's `render()` (`.superpowers/sdd/2026-12-09-nonconformity/mockups/t83-tool.src.html`, `o11`) to Typst on one US Letter page: Barlow at `stretch: 75%`, weight light 8.5 pt body, colours `#367AAC` / `#231F20` / `#7C766F`, hairline tables (style-analysis §9). Heading and governs-line per the spec; record line; STEP 1–3; count-of-three box; h.4 key; CEO signature and date line. `example=true` fills v11's values (permit 2027-014, D2, map/lot R4 / 17, "Detached garage, east side", 80/60/25%/75%, the matrix results, count 0), prints "EXAMPLE — not for filing" at the top and v11's example sentence at the foot. Text that names a rule copies h.3/h.4's words.

- [ ] **Step 4: Write `build/build-form.sh`** — `set -euo pipefail`; `typst compile --font-path style/fonts [--input example=true] forms/nonconformity-setback-worksheet.typ "<out>"` twice; out dir argument, default `forms/`. Add `forms/*.pdf` to `.gitignore`.

- [ ] **Step 5: Run to verify they pass, and look at both pages**

Run: `python3 -m pytest build/tests/test_setback_worksheet.py -q` then `bash build/build-form.sh <scratchpad>` and render page 1 of each PDF to PNG to check by eye.
Expected: 4 passed; both pages fit one Letter page, nothing clipped.

- [ ] **Step 6: Commit**

```bash
git add forms/nonconformity-setback-worksheet.typ build/build-form.sh build/tests/test_setback_worksheet.py .gitignore
git commit -m "forms: the Nonconformity Setback Worksheet, blank and example (Ben)"
```

### Task 3: Records

**Files:**
- Modify: `OPEN_ITEMS.md` (the Table 8.3 entry: Table 8.3 is now h.3 plus the worksheet; drop the "Table, Figure or form" question; the counsel/Board questions stay), `CLAUDE.md` repo map (one line: `forms/` — Town forms outside the Code, built by `build/build-form.sh`; not released).

- [ ] **Step 1: Edit both files** as stated.
- [ ] **Step 2: Full suite in the background** — `python3 -m pytest build/tests -q -p no:cacheprovider > <scratchpad>/suite.log 2>&1`. Expected: all pass except the two `test_build_adopted` draft-chrome tests if `source/` is uncommitted at run time (it will be committed by then, so expect all pass).
- [ ] **Step 3: Commit**

```bash
git add OPEN_ITEMS.md CLAUDE.md
git commit -m "records: the Nonconformity Setback Worksheet"
```
