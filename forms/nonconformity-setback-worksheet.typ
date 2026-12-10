// Nonconformity Setback Worksheet — a Town form, NOT part of the Core Zoning
// Code. Article 8 Section 25.h.3–4 governs; this records the calculation.
// Built by build/build-form.sh in two copies: blank, and with
// `--input example=true` the D2 garage example (Ben, 2026-12-10).
// Spec: specs/2026-12-10-nonconformity-setback-worksheet-design.md
// Keep its rules in the text's words: build/tests/test_setback_worksheet.py
// checks the floors, the cap-over-floor order and the limit of three.

#let ex = sys.inputs.at("example", default: "false") == "true"

#let blue = rgb("#367AAC")
#let dark = rgb("#231F20")
#let gray = rgb("#7C766F")
#let ink  = rgb("#1E5D8C")   // the filled-in example values
#let tint = rgb("#EEF4F9")
#let hair = 0.3pt + rgb("#BDB8B1")

#set page(
  paper: "us-letter",
  margin: (x: 54pt, top: 46pt, bottom: 44pt),
  footer: {
    set text(size: 7.5pt, fill: gray)
    grid(columns: (1fr, auto),
      [Town of Newcastle · Nonconformity Setback Worksheet],
      [Core Zoning Code, Article 8 Section 25.h.3–4])
  },
)
#set text(font: "Barlow", stretch: 75%, weight: "light", size: 9pt, fill: dark, lang: "en")
#set par(leading: 0.5em, justify: false)

// ---- pieces ----------------------------------------------------------------
#let ital(c) = box(skew(ax: -11deg, reflow: false, c))
#let val(v) = if ex and v != none { ital(text(fill: ink, weight: "medium", size: 10pt, v)) }

// A blank to write on; `ans` marks an answer (tinted, heavier rule).
#let blank(v: none, ans: false, w: 100%) = box(
  width: w, height: 14pt, inset: (bottom: 2.5pt),
  fill: if ans { tint } else { none },
  stroke: (bottom: if ans { 1.3pt + blue } else { 0.6pt + dark }),
  align(center + bottom, val(v)))

#let ck(on) = box(width: 8.5pt, height: 8.5pt, stroke: 0.7pt + dark, baseline: 1pt,
  if ex and on { place(curve(stroke: 1.3pt + ink,
    curve.move((1.5pt, 4.5pt)), curve.line((3.6pt, 7pt)), curve.line((8pt, 0.5pt)))) })

#let colhead(t) = text(size: 7.5pt, weight: "medium", fill: gray, tracking: 0.3pt, upper(t))
#let ref(t) = text(size: 7.5pt, weight: "regular", fill: gray, t)

#let step(n, t, q) = block(above: 10pt, below: 4pt, width: 100%,
  stroke: (top: 0.75pt + blue), inset: (top: 5pt))[
  #text(fill: blue, weight: "bold", size: 8pt, tracking: 0.6pt)[STEP #n]
  #h(6pt) #text(weight: "bold", size: 10pt, tracking: 0.3pt, upper(t))
  #h(6pt) #text(fill: gray, size: 8.5pt, q)
]

#let field(label, v, w) = box(width: w)[
  #grid(columns: (auto, 1fr), column-gutter: 4pt, align: bottom,
    text(size: 8.5pt, label), blank(v: v))]

// ---- the form ----------------------------------------------------------------
#if ex {
  block(width: 100%, fill: rgb("#F6E9E9"), inset: (x: 8pt, y: 5pt), below: 8pt,
    text(fill: rgb("#A33C3C"), weight: "bold", size: 9.5pt, tracking: 0.8pt)[EXAMPLE — not for filing]
    + h(1fr) + text(fill: rgb("#A33C3C"), size: 8.5pt)[A completed worksheet, for reference.])
}

#text(fill: gray, weight: "bold", size: 8.5pt, tracking: 0.6pt)[TOWN OF NEWCASTLE]
#v(-4pt)
#text(weight: "bold", size: 17pt, tracking: 0.3pt)[Nonconformity Setback Worksheet]
#v(-3pt)
#text(size: 9pt)[Reduced minimum setbacks on a lot made nonconforming by the Core Zoning Code. Article 8 Section 25.h.3–4 of the Core Zoning Code governs; this worksheet records the calculation. The Code Enforcement Officer files it with the Zoning Permit.]

#v(4pt)
#field([Zoning Permit], [2027-014], 30%) #h(1fr)
#field([District], [D2 Neighborhood Residential], 40%) #h(1fr)
#field([Map / Lot], [R4 / 17], 24%)
#v(3pt)
#field([Structure and side being permitted], [Detached garage, east side], 100%)

// ---- STEP 1 ----
#step(1, [Is the lot eligible?], [Only a lot made nonconforming by this Code or an amendment])
#pad(left: 0pt, grid(columns: (1fr, auto, auto), column-gutter: 14pt, align: horizon,
  [Was the lot made nonconforming by this Code or an amendment to it? #ref[h.3]],
  [#ck(true) *Yes* · go on],
  [#ck(false) *No* · stop: the district's setbacks apply in full]))

// ---- STEP 2 ----
#step(2, [How short is the lot?], [Required figures from the district page])
#table(
  columns: (1.25fr, 1fr, 1fr, 1.5fr), column-gutter: 8pt,
  stroke: (x, y) => (bottom: if y == 0 { 0.5pt + dark } else { hair }),
  inset: (x: 2pt, y: 3pt), align: (left + bottom, center + bottom, center + bottom, center + bottom),
  [], colhead[Required], colhead[Actual], [#colhead[Short by] \ #text(size: 7.5pt, fill: gray)[1 − actual ÷ required]],
  text(weight: "medium")[Lot width], blank(v: [80 ft]), blank(v: [60 ft]), blank(v: [25%]),
  text(weight: "medium")[Lot frontage], blank(), blank(), blank(),
)
#v(3pt)
#grid(columns: (1fr, 1fr), column-gutter: 22pt,
  grid(columns: (auto, 1fr), column-gutter: 6pt, align: bottom,
    [*Shortfall* = the larger], blank(v: [25%], ans: true)),
  grid(columns: (auto, 1fr), column-gutter: 6pt, align: bottom,
    [*Remaining* = 100% − shortfall], blank(v: [75%], ans: true)))
#v(2pt)
#text(size: 8pt, fill: gray)[Leave a row blank if the lot meets that standard or the district sets none. If neither row is short, setbacks are not reduced.]

// ---- STEP 3 ----
#step(3, [Each minimum setback], [From the Primary and Accessory Building Placement tables])
#let row(side, p, a) = (
  text(weight: "medium", side),
  blank(v: p.at(0)), blank(v: p.at(1)), blank(v: p.at(1), ans: true), [],
  blank(v: a.at(0)), blank(v: a.at(1)), blank(v: a.at(2), ans: true),
)
#let sub = (colhead[Required], [#colhead[× remaining,] \ #colhead[round up ½ ft]], text(size: 7.5pt, weight: "bold", tracking: 0.3pt)[SETBACK])
#table(
  columns: (64pt, 1fr, 1.2fr, 1fr, 8pt, 1fr, 1.2fr, 1fr), column-gutter: 5pt,
  stroke: (x, y) => if y >= 2 { (bottom: hair) },
  inset: (x: 2pt, y: 3pt), align: (x, y) => if x == 0 { left + bottom } else { center + bottom },
  [], table.cell(colspan: 3, align: left, stroke: (bottom: 0.5pt + dark))[*Primary building* · 5 ft floor],
  [], table.cell(colspan: 3, align: left, stroke: (bottom: 0.5pt + dark))[*Accessory building or Additional Structure* · 4 ft floor],
  [], ..sub, [], ..sub,
  ..row([Front], ([20 ft], [15 ft]), ([20 ft], [15 ft], [15 ft])),
  ..row([Secondary front], ([20 ft], [15 ft]), ([20 ft], [15 ft], [15 ft])),
  ..row([Side], ([12 ft], [9 ft]), ([5 ft], [4 ft], [4 ft])),
  ..row([Rear], ([10 ft], [7.5 ft]), ([5 ft], [4 ft], [4 ft])),
  text(weight: "medium")[Frontage Zone], blank(), blank(), blank(ans: true), [],
  table.cell(colspan: 3, align: left + bottom, text(size: 8pt, fill: gray)[Primary building only]),
)
#v(3pt)
*Setback* = the larger of the rounded figure and the floor, but never more than the required setback. Leave a row blank if the district sets none. Maximum setbacks are not reduced.
#v(2pt)
#grid(columns: (auto, 44pt, auto), column-gutter: 6pt, align: bottom,
  [Additional Structures standing within the unreduced setback, counting this one],
  blank(v: [0], ans: true),
  text(size: 8pt, fill: gray)[no more than 3 #ref[h.4.b]])

// ---- where the setbacks apply ----
#block(above: 10pt, below: 4pt, width: 100%, stroke: (top: 0.75pt + blue), inset: (top: 5pt))[
  #text(weight: "bold", size: 10pt, tracking: 0.3pt)[WHERE THE SETBACKS APPLY] #h(6pt) #ref[h.4]]
#grid(columns: (178pt, 1fr), column-gutter: 8pt, row-gutter: 4pt,
  text(weight: "medium")[Primary building], [Uses the Primary Building Placement setbacks, with a 5 ft floor.],
  text(weight: "medium")[Accessory building or Additional Structure], [Uses the Accessory Building Placement setbacks, with a 4 ft floor. No more than three Additional Structures on a lot may stand within the unreduced setback.],
  text(weight: "medium")[Porch, deck, or other attached component], [Takes its building's reduced setback. D6 encroachments under Article 6 are unchanged.],
  text(weight: "medium")[Seasonal farm structures, Small Stock housing, hives], [Structures under Article 7 Section 3.g.5 and 3.g.6 are neither reduced nor counted toward the three.],
  text(weight: "medium")[Maximum setbacks], [Are not reduced.],
)

#if ex {
  block(above: 12pt, stroke: (left: 2pt + gray), inset: (left: 8pt, y: 3pt))[
    #text(fill: gray, weight: "bold", size: 8pt, tracking: 0.6pt)[EXAMPLE] #h(4pt)
    In D2 Neighborhood Residential the required lot width is 80 ft. A lot 60 ft wide is 25% short, so 75% remains. A new garage's side setback: 5 ft × 75% = 3.75 ft, rounded up to 4 ft, which is the 4 ft floor, so *4 ft*. The house's side setback: 12 ft × 75% = *9 ft*.]
}

// ---- record ----
#v(1fr, weak: true)
#v(14pt)
#grid(columns: (2fr, 1fr), column-gutter: 24pt,
  field([Recorded by, Code Enforcement Officer], none, 100%),
  field([Date], none, 100%))
