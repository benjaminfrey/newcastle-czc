# Nonconformity — design specification

**Town of Newcastle, Maine · Core Zoning Code · branch `nonconformity`**
Written 2026-12-08 from a design conversation with Ben Frey (Planning Board chair) the same day.
Starting point: the review memo on this branch, `memos/Nonconformity — Review of the Code, the Law,
and Proposed Language.md` (September 17, 2026; cited below as "the memo", with its finding numbers
F1–F15). Against the Code as it stands on `main` after v1.2-draft (Right to Farm).

> **Citations.** The memo's research ran every statute and case to a primary source but also found
> non-existent cases circulating in secondary sources. Every citation here is provisional until
> Town counsel cite-checks it (memo §10). Rule 6 of `CLAUDE.md` applies: no legal value is guessed;
> the values below were set by Ben in conversation, and anything still open is listed in §9.

---

## 1. Why

Nonconformity is the hardest part of a zoning code to understand, and in Newcastle it is the part
most owners meet: the 2020 form-based Code made a large share of the town's older buildings and lots
nonconforming overnight. Today the rules are scattered across eight of the nine Articles, repeat
each other almost word for word, contradict each other on the most common event (a building lost to
fire gets four different answers — memo F1), and rest on two defective definitions (F3, F4).

Ben's aims, in his words where possible:

- **One repository.** Every nonconformity rule outside the shoreland zone in one section of
  Article 8, Administration.
- **Concise and simple.** "Not lengthy or verbose." The arrangement itself should do the explaining:
  a chart of the types, then each type, then how they relate, support or supersede each other.
- **Fix the substance,** not only the arrangement.
- **Flexibility with objectivity.** A strictly objective code with no flexibility is untenable, but
  Maine Planning Boards — volunteers, friends and neighbours — grant whatever they are allowed to
  grant, so "if the Board may waive it, it will, every time." Flexibility must therefore come from
  objective rules the Code Enforcement Officer applies, and any Board discretion that remains may
  only move a project **toward** conformity, never away from it.

## 2. Goals, non-goals, anti-goals

**Goals**
1. A single Article 8 §25 NONCONFORMITY that holds every non-shoreland nonconformity rule.
2. An opening that a resident can read in a minute: a nesting picture and one matrix table.
3. One answer for each situation (repair, change, expand, involuntary loss, voluntary demolition,
   stops), with the contradictions F1, F2, F8 removed.
4. Definitions that cover pre-zoning nonconformities and every future amendment (F3, F4).
5. Objective relief for lots and buildings the Code made nonconforming, with the calculation on the
   page.

**Non-goals**
- Shoreland nonconformity (the Shoreland Zoning Ordinance governs it, by its own terms).
- Changing the Board of Appeals variance (Art 8 §19), except that the new section is the relief
  route where §19.d.4.f bars a Practical Difficulty variance (lots partly in shoreland) — see §6.
- Amortization of nonconforming uses (memo §10: no Maine decision; first impression).
- Sign standards (the Code has none; see §7.3).
- Seasonal farm-worker housing, the permit-review app, and other open items in `OPEN_ITEMS.md`.

**Anti-goals** (would make this a failure even if it technically works)
- A waiver the Board can grant at will, or any Board power that loosens a standard.
- A section longer than the provisions it replaces, or one a resident cannot follow.
- Silent loss of an owner's rights through renumbering, a broken cross-reference, or a rule that
  reads one way in the chart and another in the text.

## 3. Constraints

- **Article 8 §25** keeps its number and title, NONCONFORMITY, and is rewritten in place.
- **Match the CZC's form** (`CLAUDE.md` rule 4; `style/style-analysis.md`): `## N.` sections,
  `### a.` subsections, numbered items, captioned tables. Concise.
- **Nothing in `source/` may trip the residue gate** (`CLAUDE.md` gotcha): no "draft", "not adopted".
- **Shoreland zoning and Article 8 §22 (Demolition of Historic Assets) come first.** The section must
  say it does not override them.
- **Right to Farm interfaces** (v1.2-draft): Article 7 §3.i (savings clause for existing agriculture)
  and §3.e.8 (a later dwelling does not make animal housing nonconforming) stay in Article 7 §3 as
  agriculture-specific rules; §25 points to them.
- **State law fixed regardless of our choices:** 30-A M.R.S. §4364-B (an ADU must be allowed on a
  nonconforming lot if it does not further increase the nonconformity); 12 M.R.S. §§4807-A–D (State
  Minimum Lot Size Law, possible merger for subsurface wastewater — counsel).
- Every ordinance change goes to the Planning Board and a Town Meeting vote; the release follows
  the `czc-release` skill.

## 4. Approaches considered for putting it into the Code

| | Approach | Trade-off |
|---|---|---|
| a | Rewrite §25 in place; leave a one-line pointer at each old location | No renumbering anywhere; subject-readers find the pointer; but rules are referenced from many places |
| **b** | **Rewrite §25 in place; delete the old locations outright and renumber** | **Cleanest Code; most work: renumbering and a cross-reference sweep (§8)** |
| c | New section at the end of Article 8; delete §25 | No advantage; renumbers Article 8 |

**Ben chose (b)** — "more work but the cleanest option for the Code."

## 5. Decisions (Ben, 2026-12-08)

| # | Decision |
|---|---|
| N1 | Consolidate **and** fix the substance. |
| N2 | **Two kinds of loss.** *Involuntary loss* — any loss the owner did not choose (act of God, accident, fire, vandalism, collapse). *Voluntary demolition* — removal the owner chose. Separate rules. |
| N3 | **Involuntary loss:** the building, use or feature may be **restored as it was** — same location, footprint, height and form, never more nonconforming — on a **Zoning Permit from the CEO obtained within 12 months** of the loss. |
| N4 | **One extension** of the N3 period, up to **12 months**, by the CEO for **good cause** (N6), requested in writing before the period expires. The deadline is for obtaining the permit, not completing work. |
| N5 | **Voluntary demolition:** a replacement may **keep the existing nonconforming placement and dimensions, never exceeding them**, only with **Planning Board approval obtained before demolition**; otherwise the replacement meets this Code. The right belongs to the **nonconforming condition, not the building**: a different, smaller building may keep the existing placement. A replacement building is new and meets the **form** standards. |
| N6 | **Good cause** — "a delay that is beyond the owner's reasonable control and that the owner is actively working to resolve, such as an unsettled insurance claim, pending litigation, a permit or approval pending from another agency, the unavailability of contractors or materials, weather, or the serious illness or death of the owner or a member of the owner's household." Requested in writing before the period expires. **Financial difficulty alone is not good cause.** One definition for every extension in the section. |
| N7 | **Ceiling:** no permit, approval or rule in the section may make anything **more nonconforming than it lawfully was**. |
| N8 | **"More nonconforming" uses the linear-extent rule** (DEP Ch. 1000 §17, memo §7.3): a change that comes no closer to the standard's line than the closest part of the existing nonconforming structure does not increase the nonconformity; lateral extension along the existing line and in-fill of irregular footprints are included. |
| N9 | **Buildings made nonconforming by this Code are deemed conforming as to form** — building type, massing, components, roof, windows and doors, shopfronts — if lawfully existing on the date they became nonconforming. Their **dimensional** nonconformities (setbacks, height, lot coverage) remain nonconforming. Expansion is measured against the assigned building type (N17). |
| N10 | **Lots: no merger.** Each lawful lot of record stays a separate, buildable lot. Land may be added and lot lines adjusted if no lot becomes more nonconforming. The ADU sentence of 30-A §4364-B is quoted. |
| N11 | **Uses:** "discontinued" replaces "abandonment" (no intent element). A use discontinued **12 consecutive months** may not resume. The **Planning Board** may extend up to **one year** for good cause (N6). A **residential carve-out** protects resumption of a residential use of a residential structure (terms in §9). |
| N12 | **One loss, one answer:** after an involuntary loss, the use and site features come back with the building, on the building's N3 clock; the discontinuance clock (N11) does not run while the restoration right is live, and restarts **when the restored building can be occupied**. |
| N13 | **No discretionary waivers.** Flexibility is by objective rule; the Board's only discretion (N5) moves toward conformity. |
| N14 | **Reduced setbacks on a lot made nonconforming by this Code — by right, CEO.** Minimum front, secondary-front, side and rear setbacks are reduced **in proportion to the lot's shortfall** in width, frontage or area (the **largest** shortfall if more than one), never below a **floor of 5 ft for a primary building and 4 ft for an accessory building**. **Maximum** setbacks do not change. The calculation is on the page as a worksheet (§7.4). |
| N15 | **The objective feasibility ratchet (voluntary demolition).** With N5 approval the owner is entitled to the existing placement. The Board **must** require a placement closer to conformity where one exists that does not disturb a **protected feature**; where none exists, the existing placement stands. Protected features: the Critical Root Zone of a **Significant Tree** (N16); slopes of **20% or more**; wetlands; shoreland and Resource Protection areas; a structure protected under Article 8 §22. |
| N16 | **One Significant Tree definition for the whole Code**, generalised from Article 3's Significant Street Tree: at least **6 inches in caliper**, healthy and full canopy, no damage undermining long-term vitality; its Critical Root Zone is protected; work within it is reviewed by a Certified Arborist. The Significant Street Tree becomes the Significant Tree in a Street right-of-way. **Caliper** is extended: trees over 12 inches are measured **4½ feet above the ground**. |
| N17 | **Assigned building type determinations:** written, by stated criteria (existing massing, height, frontage placement, roof form, street relationship), **delivered to the owner**, recorded in the register (N18). The 30-day appeal period (Art 8 §23) runs from **delivery**. |
| N18 | **A public register** of every determination, approval and extension under the section, with an **annual summary** to the Planning Board and Select Board. |
| N19 | **Proof:** the owner bears the burden of showing a nonconformity is lawful; once shown, the Town bears the burden of proving a later unlawful expansion or alteration (*Mason v. Crooker-Mulligan*). Acceptable evidence is listed (assessor records, aerial photography, tax or utility records, dated photographs, recorded instruments, prior permits, sworn statements). |
| N20 | **"Abandoned" becomes "Vacant building"** for the D5, D6 and special-district rules that require lighting and shopfront/entrance standards to be met before new permits (now Art 4 §12.e.5, Art 5 §15.c.12). |
| N21 | **Element-specific rules** (roofs, windows and doors, components, shopfronts, parking, fences and walls, lighting) become rows or short items in §25, not subsections of their own. |
| N22 | **Article 3 §14 Nonconforming Thoroughfares moves into §25** — a single repository matters more than keeping settled text in place. |
| N23 | **Relationships**, stated once at the head of §25: (1) **outer before inner** — a building's rights never exceed its lot's; a use's never exceed its building's; (2) **one loss, one answer** (N12); (3) **never more nonconforming** (N7). |
| N24 | **Scope statement:** §25 does not override shoreland zoning or Article 8 §22; Article 7 §3.i and §3.e.8 govern agriculture as they say. |

**Decisions after the builder check (Ben, 2026-12-09):**

| # | Decision |
|---|---|
| N25 | **Where voluntary demolition begins:** removal or replacement of **more than half the building's exterior walls, measured by length**. At or below that line (exactly half included) the work is repair or alteration (N7, N8 apply); above it, N5 applies and approval must come **before** work starts. |
| N26 | **The two loss rules apply uniformly** to every element — buildings, uses, site features and Thoroughfares — with **one exception: a replaced lighting fixture must meet this Code**, whatever the cause of the loss. Today's element-specific rules (a fence rebuilt "for any reason" by right; destroyed fixtures and components to Code; a substantially reconstructed Thoroughfare to its Type) are replaced by the two rules: an involuntary loss is restored as it was (N3); a voluntary rebuild keeps its nonconformity only with Board approval first (N5). |
| N27 | **Ratchet reach (N15):** the Board must require the **most conforming placement** that disturbs no protected feature; the ratchet governs **placement only** (height and coverage are already capped by N7). **Serviceability is a protected feature**, measured: the location of an existing or required subsurface wastewater disposal system; a well and its state-required separation distances; and a driveway or entrance meeting Article 3. |
| N28 | **The N5 approval is a Special Permit under Article 8 §18** — its notice, hearing, conditions and validity period apply. Where Article 8 §22 applies, the §22 review is completed first. |
| N29 | **Releases separately from Right to Farm.** Nonconformity is its own draft and its own Town Meeting article. The plan keeps it separable: it is built on `main` as it stands after v1.2-draft, it updates Right to Farm's citations as ordinary cross-reference changes, and it does not change the redline or release tools in a way that would alter a frozen Right to Farm edition. |
| N30 | **Residential carve-out (N11):** the 12-month discontinuance rule does not bar resuming a nonconforming residential use of a building designed for residential use, at no more than its lawful number of dwelling units, if the building was **lived in or maintained** at some time in the **preceding three years**. **Maintained** means all three held throughout the vacancy: (1) **weathertight** — roof, exterior walls, windows and doors intact and closed to the weather; (2) **not condemned** — no unsafe-building or uninhabitable order in effect; (3) **systems kept or winterized** — heating, plumbing and electrical kept in service or professionally winterized, returnable to service without replacement. Proved by the N19 evidence; decided by the CEO; recorded in the register (N18). (Ben's test case: a D4 three-unit house empty three years during an estate, heat on and roof sound, returns as three units.) |
| N31 | **What the N14 reduction covers** — it follows the Code's existing links: **Additional Structures** (sheds, gazebos and the like — Art 5 §9.e already gives them accessory building setbacks) take the reduced **accessory** setback, floor 4 ft; **attached decks and porches** (Article 6 components) take the reduced setback of the building they attach to, floor 5 ft for a primary building, and gain nothing beyond it; D6's component encroachment (Art 6 §1.e) is unchanged. **No more than three Additional Structures** on a lot may stand within the unreduced setback. Small stock housing and hives (Art 7 §3.g.6) and seasonal or unenclosed agricultural structures (Art 7 §3.g.5) are governed by Article 7 as Right to Farm left them: §25 neither reduces their setbacks nor counts them toward the three (N24). |

**Decisions after the whole-branch review (Ben, 2026-12-09):**

| # | Decision |
|---|---|
| N32 | The SD-Highway Commercial and SD-Fabrication rules for pre-existing Single Unit Residential buildings stay on the district pages; §25.b.1 names them as the exception. |
| N33 | Voluntary demolition of a structure other than a building, a component of a building, or a site feature is **more than half** of it — by length for a fence or wall, otherwise by surface area (replacing "in its entirety"). |
| N34 | Removal and replacement count together over any **20-year** period (no demolition in slices). |
| N35 | A use's 12-month discontinuance clock does not run while a voluntary-demolition Special Permit (N5/N28) remains valid; it restarts when the replacement can be occupied — as after an involuntary loss (N12). |
| N36 | A §25 application the CEO forwards to the Planning Board (Art 8 §10.c.3, §11.c.3) gets the same objective rules: the Board must approve what §25 allows, conditions only toward conformity. |
| N37 | Substantial reconstruction in a too-narrow right-of-way: the Permitting Authority **must** approve the most conforming design that fits; changes only toward the Type. |
| N38 | Moving a nonconforming building "in whole or in part" (the old wording restored). |
| N39 | Table 8.2 and the example column of Table 8.3 are illustrations (Art 1 §2.c.1), notwithstanding §2.c.2; Table 8.3's steps govern. |
| N40 | Exactly half is alteration (N25 corrected); the Article 7 "Atricle 4 Section 17" typo is fixed here as Article 5 Section 17. |

## 6. Scenarios that shaped it (for the Board and for testing)

1. **Garage on a narrow D4 lot** (40 ft against a 50 ft minimum; house conforms; rear yard unusable).
   Shortfall 20% → accessory side setback 8 ft × 80% = 6.4 → **6.5 ft** (N14). A 12 ft garage beside
   the house still does not fit; behind the house it needs no relief. Anything tighter goes to the
   Board of Appeals variance.
2. **Store with an apartment, D4, burns.** Use and building return together (N12); the 6 ft front
   encroachment is restored as it was (N3); a CEO extension for an unsettled claim (N6); a new porch
   past the existing front line is refused (N7); at month 24 with only a funding gap, the right ends.
3. **SD-Historic, voluntary demolition of an oversized house set 50 ft back (max 35).** §22 review
   first (90 days; no demolition if National Register eligible). With N5 approval a smaller new
   house may keep 50 ft; four mature oaks occupy the 14–35 ft zone, so no closer placement avoids a
   protected feature and 50 ft stands (N15). The new house meets the form standards.
4. **SD-Rural Highway lot, partly in shoreland and Resource Protection; no conforming envelope.** The
   Board of Appeals cannot grant a Practical Difficulty variance (Art 8 §19.d.4.f). The old garage's
   spot is the only buildable ground: with N5 approval before demolition a new garage keeps it; a
   greenhouse behind it, no closer to the road, does not increase the nonconformity (N8), subject to
   the Shoreland Zoning Ordinance. N14 also shortens the 200 ft front setback in proportion
   (a 300 ft lot, 70% short of 1,000 ft, gets **60 ft**).

These four become worked examples or tests (§10).

## 7. The section, by part

Order and lettering are the builder's, within this shape. Each part is short.

### 7.1 Head of the section
- Purpose (one or two items) and applicability (everything outside shoreland; N24).
- **The nesting picture:** Lot ⊃ Building ⊃ { Use, Site features }, one line each (mockup:
  `.superpowers/brainstorm/31274-1796762430/content/chart-combined.html`).
- **The three relationship rules** (N23).
- **Table 8.x Nonconformity at a Glance:** rows Lot · Building (dimensions) · Building (form) ·
  Use · Site features · Thoroughfares; columns Repair & maintain · Change toward conformity ·
  Expand · Involuntary loss · Voluntary demolition · Stops/unused. Cells are short, coloured or
  marked by who decides (by right · Planning Board · must meet Code), and each points to the
  governing item below. The chart restates the text; where they could differ, the **text governs**
  (Art 1 §2.c.1 already says text beats graphics).

### 7.2 One subsection per type, in the picture's order
- **Lots** — N10, N14 (worksheet), ADU sentence, §4807 note.
- **Buildings** — N9, N3–N5, N8, N15, N17, N20; element rows for components, roofs, windows and
  doors, shopfronts (N21) carrying today's element-specific allowances that survive (e.g. a roof,
  window or door added to a nonconforming building may take the form of the existing building).
- **Uses** — N11, N12; a nonconforming use may expand within a permitted building; a part changed to
  a conforming use may not change back.
- **Site features** — parking, fences and walls, lighting (N21), under the two loss rules (N26);
  a replaced lighting fixture always meets this Code.
- **Thoroughfares** — Article 3 §14 moved in (N22), tightened to the section's vocabulary. Its
  substance changes only where N26 requires: a washed-out or damaged Thoroughfare is restored as it
  was; a voluntary substantial reconstruction meets its Type unless the Board approves keeping the
  existing condition first (N5, N28). Reclassification (§14.e) and acceptance as a Town way (§14.f)
  carry over.
- **Proof, determinations and the register** — N17–N19.
- **Definitions used only here** stay in Article 9 (§7.3).

### 7.3 Article 9 — definitions
Replace "Nonconformity" and "Nonconforming Conditions" with: **Nonconforming lot / structure / use /
condition**, **Date it became nonconforming** ("the effective date of this Code, or of the amendment
to this Code, that first caused the lot, structure, use or condition not to conform"), **Increase in
nonconformity** (N8), **Involuntary loss**, **Voluntary demolition**, **Good cause** (N6),
**Vacant building** (N20, replacing "Abandoned"), **Significant Tree** and amended **Caliper** (N16).
Drafting starting points: memo §7.2–7.3 (DEP-borrowed text). Strike signs and "site
characteristics" from nonconformity definitions (memo F10). Use "building" and "structure"
consistently with their Article 9 definitions (F11).

### 7.4 Worksheet 8.x Reduced Setbacks on a Nonconforming Lot
Seven steps (mockup: `.superpowers/brainstorm/31274-1796762430/content/setback-worksheet.html`):
(1) required width/frontage/area; (2) actual; (3) shortfall = (1−2)÷1, largest if several;
(4) required minimum setback for that building and side; (5) reduced = (4) × (100% − 3), **rounded
up to the next half foot**; (6) floor 5 ft primary / 4 ft accessory; (7) setback that applies = the
larger of (5) and (6), **but never more than (4)** — the worksheet can only reduce a setback, so a
district's 0 ft side setback stays 0 ft *(my call after the builder check; correction-level)*. The CEO files the completed worksheet with the permit. Worked examples:
the D4 garage (6.5 ft) and the SD-Rural Highway front setback (60 ft).

## 8. What moves, and what renumbers (approach b)

**Deleted from their current homes and rewritten into §25:** Art 1 §1.b.5 (rewritten to defer to
§25 — memo F13) · Art 3 §1.b.5 (rewritten to defer to §25 — *my call after the builder check*) ·
Art 2 §2.d Nonconforming Lots · Art 3 §14 Nonconforming Thoroughfares · Art 4
§3.j, §8.e, §12.e · Art 5 §12.d, §15 · Art 6 §1.b.2–3 (the design-standard exemption), §2.f, §5.d,
§6.d · Art 7 §1.f · Art 8 §25 (replaced) · the Art 8 §10–11 project-plan triggers stay but point to
§25.

**Renumbering this causes** (measured 2026-12-08):
- Art 7 §1.g Change of Use → §1.f; **§1.h Nuisance Standards → §1.g** — every citation of the
  Nuisance Standards changes (15 use sections, Right to Farm §3).
- Art 4 §12.f–i → §12.e–h — Right to Farm cites §12.g (shielding) and §12.h (prohibited lighting).
- Art 5 §§16–18 → §§15–17 — **Building Groups §18 → §17**; Right to Farm and Article 2 cite it.
- Art 2 §2.e–f → §2.d–e · Art 6 §2.g → §2.f · Art 3: none (§14 is last).
- Stale references to fix in the same change (memo F14): Art 8 §25.e.1's "Article 8.A.6"; the
  district pages' "Article 5 Section 3 Nonconforming Buildings" (Article 2 data).

A full cross-reference sweep with a test is required (as for Right to Farm's Article 7 renumber).
Subsection-letter shifts may not be covered by the redline's section-renumbering suppression; the
plan must check and either extend it or explain the marks in the Summary of Changes.

## 9. Still open

**For Ben (values):**
- None. Every value question is settled (N1–N31).

**For counsel:** cite-check everything (memo §10); confirm that N14's by-right reduced setbacks rest
on 30-A §4353(4-C) ("reduced setbacks for lots or buildings made nonconforming by municipal zoning…
not considered the granting of a variance") without the reviewing authority's case-by-case approval;
the interaction with 12 M.R.S. §§4807-A–D (N10); the current text of §4364-B (ADU); whether
"involuntary loss" needs a definition of the owner's own negligence (treated as involuntary here);
and the Article 8 §19.d.4.f shoreland bar's effect on relief.

## 10. Left to the builder

Exact wording within the decisions; lettering inside §25; how the nesting picture is rendered
(markdown, a small native Typst unit, or an image — a new `.typ` unit is a layout unit and needs a
written call at release); the colour or symbol scheme for who decides; the exact element rows; the
test design. Tests should pin at least: the four §6 scenarios' outcomes as worked examples; that no
Article other than 8 contains nonconformity rules outside shoreland and the Article 7 §3 farm
rules; the worksheet arithmetic, rounding and cap (step 7 never exceeds step 4); the residential carve-out
worked example (N30); and the cross-reference sweep.
