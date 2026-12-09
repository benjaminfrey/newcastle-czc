# Nonconformity — one section in Article 8 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Every nonconformity rule outside the shoreland zone lives in a rewritten Article 8 §25
NONCONFORMITY. It opens with a nesting picture, three relationship rules and a one-table summary,
then gives one subsection per type. The old homes in Articles 1–7 are deleted and their sections
renumbered. The result is proofed as **v1.3-draft** for the Planning Board.

**Architecture:** The work is drafting, not code. Each drafting task changes one part of the Code
and ends with a standalone proof for Ben. A new consistency test, `build/tests/test_nonconformity.py`,
grows task by task and pins what must agree:
- the single-definition rule;
- the worksheet arithmetic against the district tables;
- the worked examples;
- that no nonconformity rule survives outside §25;
- that every reference into a renumbered section resolves.

The prose is drafted during execution against the requirement checklists below. The checklists
point at the spec's decisions (N1–N31); the spec is the specification, and the drafting is the work
Ben reviews.

**Tech Stack:** Markdown sources compiled by pandoc → Typst; Python 3.14 + pytest 9.0.3 + PyMuPDF
1.27.2.2; the release driver `build/build-release.sh` (czc-release skill).

**Spec:** `specs/2026-12-08-nonconformity-design.md` (approved 2026-12-09, commit `2f55389`) · the
review memo `memos/Nonconformity — Review of the Code, the Law, and Proposed Language.md` (drafting
starting points, findings F1–F15).

## Global Constraints

- **Never guess a legal value** (CLAUDE.md rule 6). Every number, period and threshold comes from N1–N31 or from `source/article-02-data.json`. If drafting needs a value neither gives, stop and ask Ben. Never leave a placeholder in `source/`.
- **Match the CZC's form** (rule 4):
  - `## N. TITLE` and `### a. TITLE`; numbered items `1.`, with sub-items `a.` and `i.` at 4-space indents.
  - Tables are captioned on their own line in caps (`TABLE 8.2 NONCONFORMITY AT A GLANCE`), followed by a pipe table.
  - Article 9 terms are `**Term:**` on one line, with the definition on the next, alphabetical.
  - Voice is plain and mandatory ("must", "may"), as in Articles 4–8.
- **Concise** (spec anti-goal). New §25 plus the Article 9 changes must be **shorter, in words, than the provisions they replace**. Pinned by `test_section_25_is_shorter_than_what_it_replaces` (Task 4).
- **Residue gate** (CLAUDE.md gotcha): no "draft", "draft vote" or "not adopted" in `source/`, including HTML comments.
- **Code references** follow the Article's own style: `Article 8 Section 25.d.2`. Letters are lower-case in Articles 4–9 and upper-case in Article 3's internal references (`Section 5.E`). Statutes are written `30-A M.R.S. §4353(4-C)`. Cite no statute the spec does not already cite; every citation is on counsel's cite-check list (spec §9).
- **Tables:** Article 8 has only `TABLE 8.1`. The new ones are **TABLE 8.2 NONCONFORMITY AT A GLANCE** and **TABLE 8.3 REDUCED SETBACKS ON A NONCONFORMING LOT** (the worksheet, spec §7.4).
- **The nesting picture is drawn in markdown**, not as a new native Typst unit. A new `.typ` unit is a layout unit that needs a written call at release and a manifest entry. If Ben wants the drawn version from the mockup, that is a follow-on task. *(My call; spec §10 leaves the rendering to the builder.)*
- **Separable from Right to Farm (N29).** Build on `main` as it stands after v1.2-draft (already merged into this branch). Do not change `build/normalize_for_diff.py`, `build/section_map.py`, `build/czc_diff.py` or any generator. The redline's subsection-letter shifts are explained in the Summary of Changes instead of normalised away *(my call, from N29)*.
- **Do not edit `build/permit-review/`** (spec non-goal; another session owns it). Breaks found there are recorded in `OPEN_ITEMS.md` for that session (Task 4).
- Do not edit `docs/*.pdf`. Stage files by name; never `git add -A` or `git add .`. Commit messages end `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, using the model that actually wrote the change. Commit on `nonconformity`. **No push, PR, tag or release into `releases/` without Ben's explicit go.**
- **Ben reviews each drafting task before the next starts.** Tasks 1–4 each end with a STOP.

## Review Focus

1. **Arithmetic disagreement.** The worksheet's worked example disagrees with the district table it
   cites. Either a district changes, or the example was computed by hand. A reader checking the D4
   example against D4's page must get 6.5 ft. Pinned by `test_worked_examples_match_the_district_tables`
   (Task 3), which reads `article-02-data.json` and computes the result.
2. **The worksheet raises a setback, or rounds the wrong way.** D6's 0 ft side setback must stay 0 ft.
   6.4 ft must round up to 6.5 ft, not down to 6.0 ft. Pinned by
   `test_reduced_setback_never_exceeds_the_requirement` and `test_rounding_is_up_to_the_half_foot`
   (Task 3).
3. **Silent loss of an owner's right through a broken reference.** A sentence still sends a reader to
   Article 5 Section 15 (now Large Scale Buildings) meaning Nonconforming Buildings, or to
   "Article 7 Section 1.h" after Nuisance moved to 1.g. Pinned by `test_references_into_moved_sections_resolve`
   (Task 4), which checks every Article-and-Section reference into a touched Article against the
   headings that exist.
4. **The chart and the text disagree.** TABLE 8.2 says "by right" where the text requires the Board.
   Pinned by `test_every_glance_cell_points_to_an_item_that_exists` (Task 3), and by a manual
   cell-by-cell trace recorded in the task report. The text governs (Art 1 §2.c.1), and §25 says so.
5. **A rule left behind.** A "Nonconforming …" subsection survives in Articles 1–7, or a new one
   creeps in. Pinned by `test_no_nonconformity_rules_outside_section_25` (Task 4). Its allowlist is
   exactly: Article 9, Article 8 §25, Article 8 §§10–11 triggers, Article 7 §3.e.8 and §3.i, the
   Article 3 inventory notes and rubric, and the shoreland references.

---

### Task 1: Article 9 definitions and the one Significant Tree

**Files:**
- Modify: `source/article-09-definitions.md`
- Modify: `source/article-03-streets-roads-driveways.md` (Section 3.G only: the "Significant Street Tree" wording)
- Create: `build/tests/test_nonconformity.py`

**Interfaces:**
- Produces the defined terms the later tasks use, spelled exactly:
  - **Nonconforming Lot**, **Nonconforming Structure**, **Nonconforming Use**, **Nonconforming Condition**;
  - **Date of Nonconformity**;
  - **Increase in Nonconformity**;
  - **Involuntary Loss**, **Voluntary Demolition**;
  - **Good Cause**;
  - **Vacant Building**;
  - **Significant Tree**.

  Tasks 2–4 use these spellings verbatim. **Caliper** is amended, not added.
- Retires: **Nonconformity**, **Nonconforming Conditions**, **Abandoned**, **Significant Street Tree**.
- Produces in the test module: `SRC`, `_terms() -> list[str]`, `_def(term) -> str` (the definition text), `_article(n: int) -> str`, `_section(n_article: int, n_section: int) -> str` (the text from `## N.` up to the next `## `).

- [ ] **Step 1: Write the failing tests** in `build/tests/test_nonconformity.py`.

  Use the module docstring pattern of `build/tests/test_right_to_farm.py`, citing the spec. The tests:
  - `test_each_new_term_is_defined_exactly_once`: each of the 11 new terms appears once in `_terms()`.
  - `test_retired_terms_are_gone`: none of the four retired terms appears in `_terms()`. Their *use* in the text is pinned in Task 4.
  - `test_new_terms_sit_alphabetically_between_their_neighbours`: the same check as the Right to Farm test, for the new terms only. The adopted Article 9 has out-of-order pairs this amendment doesn't reorder.
  - `test_good_cause_is_verbatim`: `_def("Good Cause")`, whitespace-collapsed, contains the N6 sentence from "a delay that is beyond" through "household". It also contains `Financial difficulty alone is not good cause`.
  - `test_date_of_nonconformity_covers_every_amendment`: contains `the effective date of this Code, or of the amendment to this Code, that first caused` (spec §7.3).
  - `test_definitions_drop_signs_and_site_characteristics`: no definition of a new Nonconforming… term contains `sign` (as a word) or `site characteristics` (memo F10).
  - `test_significant_tree`: `_def("Significant Tree")` contains `6 inches`, `Critical Root Zone` and `Certified Arborist`. Article 3 no longer contains `Significant Street Tree`, and contains `Significant Tree` at least 4 times.
  - `test_caliper_over_12_inches`: `_def("Caliper")` contains `4½ feet` (or `4.5 feet`) and `more than 12 inches`. The two existing sentences (under 4 in. at 6 in.; 4–12 in. at 12 in.) are unchanged.

- [ ] **Step 2: Run them to verify they fail.**
  Run: `python3 -m pytest build/tests/test_nonconformity.py -q`
  Expected: FAIL. The new terms are missing, and the retired terms are present.

- [ ] **Step 3: Draft the definitions.** Requirements:
  - Each new term comes from spec §7.3, plus the N-row it names:
    - **Increase in Nonconformity** is the linear-extent rule (N8);
    - **Involuntary Loss** and **Voluntary Demolition** come from N2. Voluntary Demolition includes the N25 threshold: "more than half the building's exterior walls, measured by length";
    - **Good Cause** is N6 verbatim;
    - **Vacant Building** keeps the Abandoned definition's substance (vacant and unoccupied one year or more; N20);
    - **Significant Tree** is N16.
  - Start from memo §7.2–7.3 (the DEP-borrowed text). Use "building" and "structure" as Article 9 defines them (memo F11).
  - The Certified Arborist and Critical Root Zone definitions' "Used in …" notes add `Article 8 Section 25`.
  - In Article 3 §3.G, "Significant Street Tree" becomes "Significant Tree". Change nothing else in Article 3 in this task.

- [ ] **Step 4: Run the tests to verify they pass.**
  Run: `python3 -m pytest build/tests/test_nonconformity.py build/tests/test_right_to_farm.py -q`
  Expected: all pass. Right to Farm's single-definition tests must still hold.

- [ ] **Step 5: Proof and commit.**
  Run: `bash build/build-standalone.sh 9 v1.3-draft`. Expected: it exits 0, and the PDF shows the new terms in place.
  ```bash
  git add source/article-09-definitions.md source/article-03-streets-roads-driveways.md build/tests/test_nonconformity.py
  git commit -m "nonconformity: Article 9 definitions and one Significant Tree (N2, N6, N8, N16, N20, N25)"
  ```

- [ ] **Step 6: STOP for Ben's review of the definitions.**

---

### Task 2: Article 8 §25, part 1 — the head and the general rules

**Files:**
- Modify: `source/article-08-administration.md` (§25 only: lines 894–924 today, replaced)
- Modify: `build/tests/test_nonconformity.py`

**Interfaces:**
- Consumes: the Task 1 terms.
- Produces the §25 subsections in this order. Later tasks and the chart point to these letters, and Task 3 appends after the last one:
  - `### a. PURPOSE`
  - `### b. APPLICABILITY`
  - `### c. HOW THE TYPES RELATE`: the nesting picture and the three rules
  - `### d. GENERAL RULES`: continuation, repair, toward conformity, never more nonconforming, the two kinds of loss, good cause
  - `### e. PROOF, DETERMINATIONS AND THE REGISTER`

  TABLE 8.2 goes at the end of §25.c; Task 3 fills it in. Item numbers inside the subsections are the drafter's, but Task 3 cites them by letter and number, so record them in the task report.

- [ ] **Step 1: Write the failing tests:**
  - `test_section_25_keeps_its_number_and_title`: `^## 25\. NONCONFORMITY$` exists, and Article 8's sections are still consecutive, 1–29.
  - `test_section_25_subsections_in_order`: the five headings above appear in order.
  - `test_scope_defers_to_shoreland_section_22_and_right_to_farm`: §25.b names the Shoreland Zoning Ordinance, `Article 8 Section 22`, `Article 7 Section 3.e.8` and `Article 7 Section 3.i` (N24).
  - `test_the_three_relationship_rules_are_stated`: §25.c contains the phrases `never exceed` (outer before inner), `one loss` and `more nonconforming than it lawfully was` (N23, N7).
  - `test_loss_periods_and_extension`: the general rules contain:
    - `12 months` for the Zoning Permit after an involuntary loss (N3);
    - one extension of up to `12 months` by the CEO, `in writing before` expiry (N4);
    - that the deadline is for obtaining the permit (N4).
  - `test_voluntary_demolition_is_a_special_permit_before_demolition`: the rule cites `Special Permit under Article 8 Section 18`. It says the approval is obtained before demolition, and that any Article 8 Section 22 review is completed first (N5, N28).
  - `test_the_ratchet_names_every_protected_feature`: the N15/N27 text names all of:
    - `Critical Root Zone` and `Significant Tree`;
    - `20%`;
    - `wetland`;
    - `Resource Protection`;
    - `Article 8 Section 22`;
    - `subsurface wastewater`, `well` and `Article 3`, as serviceability features;
    - `most conforming`.
  - `test_no_waiver_language_in_section_25`: §25 contains no `waive` or `waiver` (N13).
  - `test_proof_burden_flips`: §25.e says the owner bears the burden of showing lawful status, and the Town bears it for a later unlawful expansion. The evidence list names at least `assessor`, `aerial`, `photograph` and `sworn` (N19).
  - `test_determinations_are_delivered_and_registered`: §25.e says assigned-building-type determinations are written, state their criteria, and are `delivered` to the owner. The appeal period under `Article 8 Section 23` runs from delivery (N17). It also provides a public register with an `annual` summary to the Planning Board and Select Board (N18).

- [ ] **Step 2: Run them to verify they fail.**
  Run: `python3 -m pytest build/tests/test_nonconformity.py -q`
  Expected: the new tests FAIL; the Task 1 tests pass.

- [ ] **Step 3: Draft §25.a–e.** Requirements:
  - **Purpose:** one or two items (spec §7.1).
  - **Applicability:** everything outside shoreland, with N24's deference. The chart restates the text, and the text governs, citing `Article 1 Section 2.c.1`.
  - **§25.c:**
    - the nesting picture as a short markdown block: Lot ⊃ Building ⊃ { Use, Site features }, plus Thoroughfares beside the Lot, one line each (mockup `chart-combined.html`);
    - the three rules (N23);
    - the TABLE 8.2 caption with an empty pipe table. Task 3 fills it.
  - **§25.d** covers N2–N8, N12, N13, N15, N25, N26 (the uniform rule and the lighting exception, stated once here), N27 and N28.
    - The Special Permit's standard is written so the Board's only discretion moves toward conformity (N13). The owner is entitled to keep the existing placement unless a more conforming placement exists that disturbs no protected feature.
    - Article 8 §18.f conditions may only require that.
  - **§25.e:** N17–N19. Fix the stale `Article 8.A.6` reference (memo F14) in the text it replaces.
  - Start from memo §7.4 and §7.6. Keep it short; the length test in Task 4 applies.

- [ ] **Step 4: Run the tests to verify they pass.**
  Run: `python3 -m pytest build/tests/test_nonconformity.py -q`. Expected: all pass.

- [ ] **Step 5: Proof and commit.**
  Run: `bash build/build-standalone.sh 8 v1.3-draft`. Expected: it exits 0.
  ```bash
  git add source/article-08-administration.md build/tests/test_nonconformity.py
  git commit -m "nonconformity: Article 8 §25 head and general rules (N2–N8, N12–N13, N15, N17–N19, N23–N28)"
  ```

- [ ] **Step 6: STOP for Ben's review.**

---

### Task 3: Article 8 §25, part 2 — one subsection per type, the worksheet and the chart

**Files:**
- Modify: `source/article-08-administration.md` (§25 only)
- Modify: `build/tests/test_nonconformity.py`

**Interfaces:**
- Consumes: Task 2's §25.a–e and its item numbers.
- Produces these subsections, appended after §25.e in the picture's order:
  - `### f. LOTS`
  - `### g. BUILDINGS`
  - `### h. USES`
  - `### i. SITE FEATURES`
  - `### j. THOROUGHFARES`

  It also produces TABLE 8.3 inside §25.f and the filled TABLE 8.2. Task 4 points every old location at these letters.
- Produces in the test module: `reduced_setback(required_dim: float, actual_dim: float, required_setback: float, floor: float) -> float`.
  - It returns `min(required_setback, max(floor, ceil_half(required_setback * (1 - shortfall))))`, where `shortfall = (required_dim - actual_dim) / required_dim`.
  - `ceil_half` rounds up to the next 0.5 ft.
  - It is the test's independent statement of spec §7.4. The Code's table must agree with it.

- [ ] **Step 1: Write the failing tests:**
  - `test_reduced_setback_never_exceeds_the_requirement`: `reduced_setback(50, 40, 0, 5) == 0`, because D6's 0 ft stays 0 ft.
  - `test_rounding_is_up_to_the_half_foot`: `reduced_setback(50, 40, 8, 4) == 6.5`.
  - `test_floor_applies`: `reduced_setback(100, 20, 10, 5) == 5`, and `reduced_setback(100, 20, 10, 4) == 4`.
  - `test_worked_examples_match_the_district_tables`:
    - Read D4 from `source/article-02-data.json`: Width `50 ft min`, and Accessory Side Setback `8 ft min`. A 40 ft lot gives `6.5`.
    - Read SD Rural Highway: Width `1000 ft min`, and Primary Front Setback `200 ft min`. A 300 ft lot gives `60`.
    - Assert that both numbers, with `ft`, appear in §25.f's worked examples.
    - Parse the data values with a regex. Don't hard-code them, so that a district change fails here first.
  - `test_worksheet_has_seven_steps_and_the_cap`: TABLE 8.3's caption exists, and it has 7 numbered rows. Its text contains `5 ft`, `4 ft`, `next half foot` and a cap phrase, `never more than`.
  - `test_reduction_covers_additional_structures_and_attached_components`: §25.f names Additional Structures, taking the accessory row and the 4 ft floor, and attached components, taking the building's setback. It has the limit of `three Additional Structures` within the unreduced setback. It excludes `Article 7 Section 3.g.5` and `3.g.6` structures (N31).
  - `test_maximum_setbacks_do_not_change`: §25.f says maximum setbacks are not reduced (N14).
  - `test_lots_no_merger_and_adu`: §25.f says lots do not merge (N10), and quotes the ADU rule with the citation `30-A M.R.S. §4364-B`. It mentions `12 M.R.S.` §§4807-A–D as a note.
  - `test_buildings_deemed_conforming_as_to_form`: §25.g says buildings made nonconforming by this Code are `deemed conforming as to form`, and that dimensional nonconformities remain (N9).
  - `test_vacant_building_rule`: §25.g or §25.i holds the N20 rule for D5, D6 and special districts. It uses `Vacant Building`, and no longer uses `abandoned`.
  - `test_uses_discontinuance_and_carve_out`: §25.h contains:
    - `discontinued`, `12 consecutive months` and a Planning Board extension of up to `one year` (N11);
    - `preceding three years`, with the three maintenance tests `weathertight`, `condemn` and `winteriz` (N30);
    - the N12 occupancy restart, `can be occupied`.
  - `test_lighting_fixture_always_meets_code`: §25.i says a replaced lighting fixture meets this Code, whatever the cause (N26).
  - `test_thoroughfares_carry_reclassification_and_acceptance`: §25.j cites `Article 3 Section 5.E` (reclassification). It carries the acceptance-as-a-Town-way rule and the three-or-four-unit access way rule from today's §14.c.3 (N22).
  - `test_every_glance_cell_points_to_an_item_that_exists`: every TABLE 8.2 cell's pointer (e.g. `25.f.3`) names a subsection letter and item number that exist in §25. The table has the six spec rows and the six spec columns, in spec §7.1's order.

- [ ] **Step 2: Run them to verify they fail.**
  Run: `python3 -m pytest build/tests/test_nonconformity.py -q`
  Expected: the new tests FAIL. The arithmetic tests (first three) also fail until `reduced_setback` is written in Step 3.

- [ ] **Step 3: Write `reduced_setback` in the test module, then draft §25.f–j and both tables.**
  - **Lots** (§25.f): N10 and N14; TABLE 8.3 (spec §7.4, including step 7's cap); the D4 and SD Rural Highway worked examples; N31.
  - **Buildings** (§25.g): N9, N20, and the element rows (N21). Today's surviving allowances carry over, condensed. Examples:
    - a roof, window or door added to a nonconforming building may take the existing building's form;
    - vertical expansion over an encroachment;
    - massing expansion within setbacks and the assigned type.
  - **Uses** (§25.h): N11, N12 and N30. A nonconforming use may expand within a permitted building. A part changed to a conforming use may not change back.
  - **Site features** (§25.i): parking, fences and walls, and lighting, under the two loss rules. The lighting exception gets a one-line pointer to §25.d.
  - **Thoroughfares** (§25.j): Article 3 §14 condensed into §25's vocabulary (N22). Its substance changes only where N26 requires: restored as it was after an involuntary loss; a voluntary substantial reconstruction meets its Type unless the Special Permit is obtained first. Reclassification and acceptance carry over.
  - **TABLE 8.2** (spec §7.1):
    - Each cell is a few words plus a pointer, marked by who decides: `CEO` (by right), `PB` (Planning Board) or `Code` (must meet the Code).
    - Add a one-line key under the caption.
    - Plain text marks only, no colour (the PDF is printed). *(My call, within spec §10.)*

- [ ] **Step 4: Run the tests to verify they pass.**
  Run: `python3 -m pytest build/tests/test_nonconformity.py -q`. Expected: all pass.

- [ ] **Step 5: Trace the chart against the text by hand.** For each of the 36 cells, record in the task report: the cell text, the item it points to, and "agrees" or the fix made.

- [ ] **Step 6: Proof and commit.**
  Run: `bash build/build-standalone.sh 8 v1.3-draft`. Expected: it exits 0. TABLE 8.2 fits the page width without overflowing; inspect the PDF page.
  ```bash
  git add source/article-08-administration.md build/tests/test_nonconformity.py
  git commit -m "nonconformity: §25 by type, Table 8.2 and the reduced-setback worksheet (N9–N12, N14, N20–N22, N26, N30, N31)"
  ```

- [ ] **Step 7: STOP for Ben's review.** Include the chart trace from Step 5.

---

### Task 4: Delete the old homes, renumber, and sweep every reference

**Files:**
- Modify:
  - `source/article-01-general.md` (§1.b.5)
  - `source/article-02-prefatory.md` (§2.d deleted; §2.e–f → §2.d–e)
  - `source/article-02-data.json` (two `Article 5 Section 3 Nonconforming Buildings` strings → `Article 8 Section 25`)
  - `source/article-03-streets-roads-driveways.md` (§1.b.5; §14 deleted; every internal `Section 14…` reference)
  - `source/article-04-site-standards.md` (§3.j, §8.e and §12.e deleted; §12.f–i → §12.e–h)
  - `source/article-05-building-standards.md` (§12.d deleted; §15 deleted; §§16–18 → §§15–17)
  - `source/article-06-design-standards.md` (§1.b.2–3, §2.f, §5.d and §6.d deleted; §2.g → §2.f)
  - `source/article-07-use-standards.md` (§1.f deleted; §1.g → §1.f; §1.h → §1.g; every citation)
  - `source/article-08-administration.md` (§§10.b.5 and 11.b.5 point to §25; any `Section 14` that means Article 3's)
  - `OPEN_ITEMS.md`
- Modify: `build/tests/test_nonconformity.py`, `build/tests/test_right_to_farm.py` (`test_nuisance_citations_point_at_1h` → `…_1g`, asserting `Article 7 Section 1.G`)

**Interfaces:**
- Consumes: Task 3's subsection letters f–j, for the pointers.
- Produces: the renumbering the release relies on:
  - Art 7 §1.g→1.f, §1.h→1.g
  - Art 4 §12.f–i→12.e–h
  - Art 5 §16→15, §17→16, §18 Building Groups→17
  - Art 2 §2.e–f→2.d–e
  - Art 6 §2.g→2.f

- [ ] **Step 1: Write the failing tests.**
  - `test_no_nonconformity_rules_outside_section_25`:
    - No `### x. NONCONFORMING…` or `## N. NONCONFORMING…` heading exists outside Article 8.
    - Every paragraph outside Article 8 §25 and Article 9 that contains `nonconform` (case-insensitive) is either a pointer containing `Article 8 Section 25`, or is in the allowlist (Review Focus 5): Art 7 §3.e.8 and §3.i; Art 3 §5.c.3.f and §5.d.1.c; Art 8 §§10.b.5 and 11.b.5; and any paragraph that names the Shoreland Zoning Ordinance or the shoreland zone.
  - `test_retired_terms_are_unused`: `Abandoned`/`abandoned building`, `Significant Street Tree` and `Nonconforming Conditions` appear in no `source/` file.
  - `test_sections_are_consecutive`:
    - Articles 2–8: `## N.` numbers are 1…k with no gap.
    - Inside each touched section, the `### x.` letters run a, b, c… with no gap: Art 2 §2, Art 4 §§3, 8, 12, Art 5 §12, Art 6 §§2, 5, 6, Art 7 §1.
    - Building Groups is `## 17.` in Article 5. Nuisance Standards is `### g.` in Article 7 §1.
  - `test_references_into_moved_sections_resolve`:
    - Find every `Article N(,)? Section S(.x(.n)*)?` in `source/*.md`, `source/*.typ` and `source/article-02-data.json`, where N is 2–8.
    - Also find Article 3's own bare `Section S.X` references inside Article 3.
    - Each must resolve: the section `## S.` exists in Article N; if a letter is given, `### x.` exists under it (case-insensitive); and if an item number is given, numbered item `n.` exists under that subsection.
    - Collect the failures and assert the list is empty, so one run lists them all.
    - If this finds references in untouched Articles that were already broken in v1.2-draft, put them in a `PRE_EXISTING` set with a comment naming each one. Don't fix them in this task; report them.
  - `test_section_25_is_shorter_than_what_it_replaces`:
    - Count the words of v1.2-draft's provisions listed in spec §8, using `git show v1.2-draft:source/...` and the same headings.
    - Count today's §25.
    - Assert today's count is less.
    - Article 9 is left out of both sides.

- [ ] **Step 2: Run them to verify they fail.**
  Run: `python3 -m pytest build/tests/test_nonconformity.py -q`. Expected: the new tests FAIL, listing the old homes and the broken references.

- [ ] **Step 3: Delete, rewrite and renumber.** Requirements:
  - Article 1 §1.b.5 and Article 3 §1.b.5 become one-sentence deferrals to `Article 8 Section 25`. Article 3's says only that existing Thoroughfares are governed by Article 8 Section 25.j (memo F13).
  - Article 6 §1.b.2–3: the design-standard exemption is now §25.g. Renumber §1.b's remaining items.
  - Article 3's inventory note (§5.c.3.f) and rubric (§5.d.1.c) now point to `Article 8 Section 25.j` instead of Section 14.
  - Every reference found by Step 1's sweep is rewritten to the new number. This includes Right to Farm's citations of `Article 7 Section 1.H` (15) and `1.h` (2), `1.g` (1), `Article 4 Section 12.h` and `Article 5 Section 18.b/.c`.
  - `test_right_to_farm.py`: rename the Nuisance test and point it at `1.G`. Re-run the whole Right to Farm module.
  - Record in `OPEN_ITEMS.md`, under the permit-review entries, the citations this move breaks in the app, for its own session:
    - `build/permit-review/ruleset_build/build_clocks.py` cites Article 3 `§14` / `§14.d.1`;
    - `ruleset_build/verify_citations.py` cites `Article 2, Section 2.D`.

    Both become Article 8 §25 when a ruleset is built from this version. Don't edit those files.

- [ ] **Step 4: Run the tests to verify they pass.**
  Run: `python3 -m pytest build/tests/test_nonconformity.py build/tests/test_right_to_farm.py -q`. Expected: all pass.

- [ ] **Step 5: Proof every touched Article, then commit.**
  Run: `for n in 1 2 3 4 5 6 7 8; do bash build/build-standalone.sh $n v1.3-draft || break; done`
  Expected: all exit 0. Article 2's district page count is unchanged, since only two data strings change.
  Stage each file listed above by name, then commit:
  `nonconformity: delete the old homes, renumber, and sweep references (approach b, spec §8)`.

- [ ] **Step 6: STOP for Ben's review.** Report:
  - the list of deletions;
  - the renumbering;
  - the reference count rewritten, by Article;
  - any `PRE_EXISTING` broken references;
  - the word counts from the length test.

---

### Task 5: The v1.3-draft proof release

Use the **czc-release skill**; it holds the procedure. This task records only what is specific to Nonconformity.

**Files:**
- Create: `releases/v1.3-draft/` (only on Ben's go)
- Modify: `HISTORY.md`, `OPEN_ITEMS.md` (only on Ben's go)

- [ ] **Step 1: Check the section map before the release.**
  Run: `python3 build/section_map.py derive v1.2-draft --new-dir source --out "$SCRATCH/section-map.json"` (`$SCRATCH` is the session scratchpad). Then read the JSON.
  Expected: Article 5 maps 16→15, 17→16, 18→17. No other Article has a section-level change.
  If derive refuses (exit 2), or the map differs, **STOP and report**. Don't change `section_map.py` (N29).

- [ ] **Step 2: Plan the release.**
  Run: `bash build/build-release.sh v1.3-draft "<date Ben gives>" --old-ver=v1.2-draft --plan-only`.
  Expected:
  - Articles 1–9 are substantive, except any the plan reports as reference-only. Those are named in the Summary of Changes.
  - Article 2's data change is reported json-keyed, as two `use_standards` strings.
  - No NEEDS-CALL, since no `.typ` unit changed. If one appears, record the call in the skill's format and report it to Ben.

- [ ] **Step 3: Write the Summary of Changes notes for the redline.** Explain, in one short list, the subsection-letter shifts the redline will show as changes:
  - Art 2 §2.e–f→d–e;
  - Art 4 §12.f–i→e–h;
  - Art 6 §2.g→f;
  - Art 7 §1.g–h→f–g.

  Each is a renumbering, not a change of substance (the N29 call).

- [ ] **Step 4: Run the full suite.**
  Run: `python3 -m pytest build/tests -q` (about 15–20 min; commit first, since `test_build_adopted` reads committed source).
  Expected: all pass. The count is about 770 plus this plan's tests.

- [ ] **Step 5: STOP. Ask Ben for the go to build the release into `releases/v1.3-draft/`.**
  On his go:
  - run the driver without `--plan-only`;
  - update `HISTORY.md` and `OPEN_ITEMS.md`;
  - commit by name.

  Tag and push only on his separate OK: the branch and the tag as separate pushes.

## After this plan

- **The whole-branch review** (global CLAUDE.md): one fresh-context review of `nonconformity` against the spec, before the PR.
- **Counsel's list** (spec §9) goes with the release to the Planning Board.
- **Town Meeting separability.** The two Town Meeting articles depend on each other:
  - v1.3-draft rewrites Right to Farm's citations (Nuisance §1.h→1.g, lighting §12.h→12.g, Building Groups §18→17);
  - if Right to Farm passes and Nonconformity fails, the citations stay at the v1.2-draft numbers, which are correct;
  - if Nonconformity passes and Right to Farm fails, v1.3-draft's renumbering still applies, but the Right to Farm text it updated never takes effect.

  How the two warrant articles are worded, and in which order they are voted, is a question for Ben and counsel before any freeze. Record it in `OPEN_ITEMS.md` at release.
- **A drawn nesting picture** (a native Typst unit, like the mockup) if Ben wants it after the proof.
