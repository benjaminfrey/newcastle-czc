# Nonconformity Setback Worksheet — design

Date: 2026-12-10 · Branch: `nonconformity-revisions` (v1.4-draft work) · Approved by Ben, 2026-12-10.

## Intent

Table 8.3 (reduced setbacks on a nonconforming lot, Article 8 §25.h.3) has been a seven-step
table in the Code. Ben chose the worksheet design (version 11 of the Table 8.3 iteration tool,
`.superpowers/sdd/2026-12-09-nonconformity/mockups/t83-tool.src.html`) and decided it is **a tool
for applying the rule, not part of the Code**. So the rule moves into h.3's own words, and the
worksheet becomes a separate Town form the Code Enforcement Officer (CEO) uses and files with the
Zoning Permit.

## Goals

1. **The Code states the rule in plain language, with no example.** Table 8.3 is removed from
   Article 8; h.3 states the calculation in lettered sub-items; h.3's SD-Rural Highway example
   sentence is removed.
2. **A worksheet outside the Code, named the "Nonconformity Setback Worksheet"**, built from the
   v11 design, in two copies: a **blank** one, and an **example** one filled in with the D2 garage
   scenario and marked EXAMPLE. The CEO gets both.
3. **The two cannot drift apart unnoticed**: a test ties the worksheet's floors, cap order and
   limit of three to h.3–h.4.

## Non-goals and anti-goals

- No Appendix and no Exhibit 1 in the Code (Ben: "if it's not part of the Code, we can just refer
  to it as the Nonconformity Setback Worksheet").
- The worksheet does not govern, and nothing in the Code says it does. It is never shipped inside
  a release directory (the release gate refuses unplanned files, and it is not a Code
  deliverable).
- Not a fillable-PDF form (Typst cannot make form fields); it is a printable worksheet.
- No change to the open legal questions (OPEN_ITEMS.md, Table 8.3 entry): the draft keeps
  "rounded up to the next half foot" until counsel answers.

## Approaches

- **A. Typst source in `forms/`, one file, an `example` flag, built by one script** — *chosen.*
  Same fonts, colours and typesetting engine as the Code; testable; one source for both copies.
- B. Print the HTML tool's v11 to PDF from Chrome — dropped: drifts from the Code's typesetting
  and nothing ties it to the text.
- C. Ship the worksheet inside each release — dropped: not a Code deliverable; the release plan
  and gate would need a new non-Code category.

## The Code change (Article 8 §25.h)

h.3 becomes (Ben approved this draft 2026-12-10):

> 3. On a lot made nonconforming by this Code or an amendment to it, the minimum front, secondary
>    front, side, and rear setbacks are reduced by right in proportion to how far the lot falls
>    short:
>    a. The shortfall is how far the lot falls short of the required lot width, frontage, or
>       area, as a share of the requirement; if more than one falls short, the largest is used.
>    b. Each required minimum setback is multiplied by 100% minus the shortfall and rounded up to
>       the next half foot.
>    c. The reduced setback is the larger of that figure and the floor in item 4.a, but never
>       more than the required setback.
>    d. Maximum setbacks are not reduced.
>    e. The Code Enforcement Officer records the calculation on the Nonconformity Setback
>       Worksheet and files it with the Zoning Permit.

- The `TABLE 8.3 REDUCED SETBACKS ON A NONCONFORMING LOT` caption and pipe table are deleted.
- Table 8.2's improve note: "On a lot this Code made too small, setbacks shrink by Table 8.3
  (h.3)." becomes "On a lot this Code made too small, setbacks shrink by h.3."
- h.4 is unchanged.

## The worksheet

- Source `forms/nonconformity-setback-worksheet.typ`; one Letter page; the Code's fonts
  (`style/fonts`, Barlow at 75% stretch) and colours; no Code chrome (no running head, Article tab
  or Code page number).
- Heading: "Town of Newcastle · Nonconformity Setback Worksheet", with "Article 8 Section
  25.h.3–4 of the Core Zoning Code governs; this worksheet records the calculation."
- Content as v11: record line (Zoning Permit, district, map/lot; structure and side being
  permitted); STEP 1 eligibility (Yes · go on / No · stop: the district's setbacks apply in full);
  STEP 2 shortfall (width, frontage, area: required, actual, short by; Shortfall = the largest;
  Remaining = 100% − shortfall; the blank-row note); STEP 3 the four-side matrix, primary (5 ft
  floor) and accessory or Additional Structure (4 ft floor), with the cap-over-floor sentence; the
  count of Additional Structures within the unreduced setback (no more than 3, h.4.b); the h.4
  key; a signature/date line for the CEO (Builder's call: a filed record needs one).
- `--input example=true` fills the D2 garage scenario (80 ft required, 60 ft actual, 25%, 75%;
  results as v11) and prints "EXAMPLE — not for filing" across the top and the worked-example
  sentence at the foot. The blank copy prints no example values.
- Built by `build/build-form.sh` → `forms/Nonconformity Setback Worksheet.pdf` and
  `forms/Nonconformity Setback Worksheet (Example).pdf`; `forms/*.pdf` is gitignored (built on
  demand, like release PDFs).

## Tests

- h.3 states the rule (shortfall, largest, 100% minus, half foot, floor, cap, maximums, the
  worksheet by name); no "TABLE 8.3"; no example in h.
- The worksheet source carries the same floors, the cap-over-floor sentence, and "no more than 3".
- Both copies compile; the blank one's text has no example values; the example one says EXAMPLE.
- Existing tests that read Table 8.3 are rewritten to read h.3.

## Left to the builder

Exact layout on the Letter page; the CEO signature line's form; the build script's shape, within
the conventions of `build/build-memo.sh`.
