# Open items

What is open right now: amendments in progress, questions for counsel and the Planning Board,
and paused work. Moved out of CLAUDE.md on 2026-10-15 so it can change without touching the
instructions. Update it when an item opens or closes; move closed items to `HISTORY.md`.

- **Right to Farm amendment** (Articles 1, 2, 4, 5, 7, 9) — merged (PR #11, `e709b1d`) and cut as
  **v1.2-draft** on 2026-10-14 (`b4fb778`); the Comprehensive Plan consistency memo for the
  Planning Board followed (`250e5e4`). Spec `specs/2026-10-07-right-to-farm-design.md`; decisions
  R1–R35 in `plans/2026-10-14-right-to-farm-decisions.md`. Still open as of the v1.2-draft cut:
  counsel's questions in spec §7; the DACF notice (7 M.R.S. §155 — 90 days before the meeting or
  hearing that considers adoption); the permit app refuses `br` cells and 69 uses (D-0035).
- **Next major amendments, in this order** (Ben, 2026-10-26; order swapped 2026-12-09):
  **Nonconformity** — cut as **v1.3-draft** and merged on 2026-12-09 (PR #30, merge `a185911`;
  tag `v1.3-draft` on `c74fc69`; spec `specs/2026-12-08-nonconformity-design.md`, N1–N40;
  whole-branch review done and its fixes in); revised as **v1.3.1-draft**, compared against
  v1.2-draft, and merged on 2026-12-10 (PR #31, merge `bbbe9e9`; tag `v1.3.1-draft` on `e25d0be`).
  The Board has not yet reviewed either draft. Still open: counsel's questions (spec §9: cite-check, 30-A
  §4353(4-C) for by-right reduced setbacks, 12 M.R.S. §§4807-A–D, the current §4364-B, owner
  negligence as involuntary loss, the Art 8 §19.d.4.f shoreland bar); and **Town Meeting
  separability** — v1.3-draft renumbers sections Right to Farm cites (Nuisance §1.h→1.g, lighting
  §12.h→12.g, Building Groups §18→17), so the wording and voting order of the two warrant
  articles must be settled with counsel before either is frozen. It goes to Town Meeting
  separately from Right to Farm. Then **Civic Buildings, Civic Spaces and Civic Amenities** on
  branch `civic-buildings-and-spaces` (created 2026-10-06 from `main`; no commits yet). Keep both
  branches.
- **Nonconformity v1.3.1 — reduced setbacks (§25.h.3–4).** Table 8.3 left the Code (Ben,
  2026-12-10): h.3 states the rule, and the CEO records it on the Nonconformity Setback Worksheet,
  a Town form outside the Code (`forms/`, `build/build-form.sh`; blank and example copies). For
  counsel: does "rounded up to the next half foot" move a figure already on a half foot
  (15.0 → 15.5)? The worksheet example assumes it does not. Answered by Ben, 2026-12-10: no
  district sets a lot depth or lot area, so h.2 drops depth and h.3 measures the shortfall by width
  or frontage only; the Frontage Zone Setback is reduced like the other minimums. A future
  amendment that adds a lot-depth or lot-area minimum must decide how it reduces setbacks.
- **Permit-review app and the release layout** (2026-12-10): Town Meeting packets now keep
  `frozen-from.json` in `records/`, and the adopted edition's `.md` is in `markdown/`.
  `build/permit-review/ruleset_build/build_edition.py` reads both at the top of the folder
  (`releases/<tag>/frozen-from.json`, `releases/<tag>-adopted/Newcastle CZC (Adopted <tag>).md`).
  Before the next adoption it must read `records/frozen-from.json` and
  `markdown/Newcastle CZC (Adopted <tag>).md`, keeping the flat paths as a fallback for v1.0.
  Until then it refuses (fails closed) with a message that points at the wrong fix.
- **Article 3 formatting cleanup** (Ben, 2026-12-09): Article 3 opens 38 standards with a bold
  run-in label ("**Sidewalk.** A sidewalk shall…"), which the 2020 Code never does. Fix it to the
  Code's pattern (plain numbered standards; a lettered subsection only where there is more than
  one standard, apart from PURPOSE, INTENT and APPLICABILITY) in a later amendment. §25 was fixed
  in v1.3-draft.
- **For counsel:** Article 9's Variance definition cites the Massachusetts Zoning Act (Maine's is
  30-A M.R.S. §4353); typos "Atricle" (Article 7), "extentions", "designnee" — fixing "designnee"
  also means updating the residue gate's expected sentence in the same commit.
- **Planning Board:** R2 vs R3 scope (memo in `memos/`, recommends a 600 ft test on private
  dead-end ways; Eden Lane vs Camp Rd inconsistency).
- **Ben to confirm:** Ownership Categories for `kavanagh-road-1` and `woods-island-road-1`
  (marker entries in `build/street-types/overrides.json`).
- **The contractor's district shapefile** — drop it in, re-run the pipeline from the join stage,
  re-promote `inventory.json`, rebuild; any change goes to the Board and Town Meeting.
- **Another planner's Fall-2026 redline** (`docs/CZC Redline 2026.06.docx`, untracked) — four
  analysis memos in `memos/`; open: merging their Article X into our Article 3, their "reviewing
  authority" rename vs our "Permitting Authority", the stale "Road" definition.
- **Permit-review app** (`build/permit-review/`) — paused; W5 blocked on decision D-0025 (may
  application content go to a third-party API?). Read `build/permit-review/BUILD-STATE.md` first.
  Nonconformity (v1.3-draft, branch `nonconformity`) moves two rules the app cites by number:
  `ruleset_build/build_clocks.py` cites Article 3 `§14` / `§14.d.1` (now Article 8 §25.l.3), and
  `ruleset_build/verify_citations.py` cites `Article 2, Section 2.D` (now Article 8 §25.h). Both
  break when a ruleset is built from v1.3-draft or later; left for the app's own session.
- **Applicant Portal** (`portal/`; roadmap `plans/2026-10-14-applicant-portal-roadmap.md`) — M1–M3
  merged; the chair ruled on the screener's nine questions on 2026-10-18 and approved every screener
  entry on 2026-10-20 (`memos/2026-10-15-screener-rules-for-approval.md`). Milestone 4 (the three
  application wizards) merged (PR #19); the chair answered the forms sheet's six questions on
  2026-10-23 and **approved every form entry on 2026-10-28** (161 entries, through eleven decisions
  recorded in `memos/2026-10-21-application-forms-for-approval.md`: the five redesign proposals, a
  building's name optional, homes asked of every building, stories capped at 4, "story" / "Fiber-cement"
  / "sq ft", four help-wording fixes, the finish list, the parts, the project questions, the clock
  sentences, and the rest as written). The redesign (`specs/2026-10-23-applicant-portal-redesign.md`)
  and projects (`specs/2026-10-25-applicant-portal-task-list.md`,
  `specs/2026-10-25-applicant-portal-projects.md`) merged as PRs #20 and #21 on 2026-10-29.
  - **New direction, the guided builder** (`specs/2026-10-30-applicant-portal-guided-builder.md`,
    approved 2026-10-30): a conversation that helps residents shape a permittable project, an
    approved explanation library, Material UI, one public launch at full scope. Five designs in
    order (§11). Plan 1 of 6 (`plans/2026-10-30-applicant-portal-guided-builder-1-foundations.md`) merged
    as PR #22 on 2026-11-01; plan 2, the conversation engine
    (`plans/2026-11-01-applicant-portal-guided-builder-2-engine.md`), merged as PR #23 on 2026-11-02,
    and the chair's coverage answers as PR #24 the same day. Plans 3–6 merged on 2026-11-07: the
    conversation screens (`plans/2026-11-02-applicant-portal-guided-builder-3-screens.md`) as PR #25,
    the lot drawing (`plans/2026-11-03-applicant-portal-guided-builder-4-drawing.md`) as PR #26, and
    the pictures and the packet (below) as PRs #27 and #28. That finishes design 1, the experience.
    Next: design 2, the explanation library. Open decisions are the spec's §12.
  - **Design 2, the explanation library** (`specs/2026-11-08-applicant-portal-guided-builder-library.md`,
    approved by the chair 2026-11-08 from his interview). Library plan 1
    (`plans/2026-11-08-applicant-portal-guided-builder-library-1-format.md`) merged as PR #29 on
    2026-11-10 (the 11 deferred minor review findings are listed in the PR's description):
    - the entry format and its checks;
    - the live rule (ratified, or approved before 2026-11-08), which the public site can't bypass;
    - the staff review page at `/library`;
    - the record (`decisions` → `apply` → `unpack.py` → commit → `mark-exported`);
    - the pull, the amendment check, and the Board memo.

    **Article 2's batch is ready for the chair** on the LAN copy's review page: 18 draft entries,
    with 5 open questions (`memos/2026-11-08-library-article-02-for-review.md`). Before he can use
    the page, the `staff` role must be granted to his and the CEO's sign-in addresses with
    `python -m portal_api.library role <email> staff` in the api container (spec §13 item 2). The
    review page's words and the interpretation mark are drafts. Next library plans:
    - fold in the existing words and the "So you mean…" templates;
    - one batch per Article 3–9;
    - the interpretations, once the chair and the CEO list the rulings already made.
  - **Answered by the chair 2026-11-05 (interview); built on `portal-guided-4-drawing`** (b7c6e32,
    in PR #26; the screen items below as well):
    - *Corner lots:* the guide suggests the front from the road Type (Article 2: Streets before
      Roads, then the lower code), the rule written for newly created lots, which the chair applies
      to existing lots too. The other road gets the district's Secondary Front Setback. The applicant
      can't pick another road; choosing one sends the lot to the Town. Two roads of the same Type, a
      through lot (roads on opposite sides; Article 9 defines a secondary frontage only on corner
      lots), and a lot touching no road all go to the Town. *For the next amendment:* say what applies
      along a through lot's second road, and whether §2's rule for new lots covers existing ones.
    - *Alleys:* a line along an S5 Alley is never a front and adds no frontage. It may be the rear
      (Article 2: "except an alley") or a side.
    - *The front question's help* names all five fronts: a road, water, an easement, a right of way or
      a civic space. A line not along a road still goes to the Town.
    - *Change of use:* not asked the front (no setbacks are checked).
    - *Nearest side:* drawn on the left as seen from the road; "Swap sides" stays.
    - *The drawing's words are approved*, with the new lines: the corner-lot help ("Your lot is on
      more than one road. The Code makes the front the line along the busier road, by its Type."),
      the answer "The line along {street} (the Code's front)", the row "Along {street}: the
      secondary front setback, at least {n} ft", and the five-fronts help.
    - *"This needs the Town's judgment"* saves the project and sends nothing until the staff handoff
      exists.
    - *A Change* lists the later questions it reopened.
    - *The Town Office:* no phone, hours or address on the screens. Show "Contact the Town Office"
      linking to the Citizens Request Center (https://www.newcastlemaine.us/citizens_request_center/index.php,
      checked 2026-11-05; it lists Code Enforcement).
    - *Words never used on applicant screens:* approved as proposed (approved, denied, granted,
      rejected, permit issued, compliant, violates), enforced by a test.
    - *A new house* is checked against the Residential column and Primary Building Placement.
    - *Outside AI (decision 14):* no, not at launch. Revisit after launch.
    - *Shoreland:* a separate ordinance and map outside the CZC. The chair will send them; until then
      shoreland lots go to the Town. *Permits on record:* none known by lot; parked.
    - *Notes:* one optional "Anything the Town should know?" box on Check and send, read by staff
      only (the guide never reads it). The "too long" message points there.
    - *The old cards' looks findings* (task list twice, 44 vs 36 px fields, property card spacing,
      "No password" twice) are closed as superseded; recheck the same four on the new screens in
      plan 6.
  - **Plan 6, the applicant's packet**, merged as PR #28 on 2026-11-07:
    - design: `specs/2026-11-06-applicant-portal-guided-builder-packet.md`, approved 2026-11-06;
    - plan: `plans/2026-11-06-applicant-portal-guided-builder-6-packet.md`.

    The packet shows the Town's reading to the resident, before and as sent, and prints. The chair
    approved its words and answered the memo's four questions on 2026-11-07
    (`memos/2026-11-06-guided-builder-packet-for-approval.md`): the staff sentence waits for staff
    notes, and a packet sent and then changed is marked "Changed since you sent it". The old cards' four looks findings
    were rechecked on the new screens as journey checks and pass: one project panel, fields one
    height, even lot-card rows, "No password" once.
  - **Plan 5, the pictures**, merged as PR #27 on 2026-11-07:
    - design: `specs/2026-11-06-applicant-portal-guided-builder-pictures.md`;
    - plan: `plans/2026-11-06-applicant-portal-guided-builder-5-pictures.md`.

    What's built:
    - the opening scene, with ten places to tap (two guided, eight "coming soon");
    - the "add to this project?" question;
    - the stories and setbacks pictures.

    The chair approved the sample sheet on 2026-11-06
    (`memos/2026-11-06-guided-builder-pictures-sample-sheet.md`), and the scene's and the setbacks
    picture's descriptions the same day. Every word plan 5 shows is approved.
  - **The guided builder's wording, answered by the chair 2026-11-06 and built** on
    `portal-guided-4-drawing` (`memos/2026-11-06-guided-builder-wording-for-approval.md`). All of it
    is approved except two drafts that aren't shown to the public:
    - "You're already covered" (`covered`), which stays a draft until permits are on record by lot.
    - The LAN copy's "Try the guided version (preview)" link (`TRY_GUIDE` in
      `app/Dashboard.tsx`), which is removed before launch.

    The Small Project Plan form has a new "Secondary front setback" field, asked when the
    tax-map outline shows a corner lot. The "Draft wording" chip now shows only while something on
    the screen is a draft. *When the staff handoff is built:* restore the `town_judgment` sentence
    that sends the questions to the Code Enforcement Officer.
  - **Rules coverage, answered by the chair 2026-11-02** (`memos/2026-10-30-guided-builder-rules-coverage.md`,
    regenerated; answers in `portal/api/portal_api/standards_overrides.json`, each with its basis):
    the Permitted Buildings numbers are maximums, floor heights included. D2–D6 already say so on
    their pages (BUILDINGS STANDARDS note 1: "Unless otherwise noted, all measurements represent the
    maximum permitted values"), and the chair reads the same rule into D1 and the SD districts. The
    seven unitless floor areas are square feet. D6's side setback: 0–5 ft fits, and up to 15 ft is
    the Board's call (notes 4 and 5, DECISIONS-NEEDED D-0004). Checkable standards: 111 → 315.
  - **For the Board (rules coverage):** whether SD-Rural Highway's 1,000 ft minimum lot width applies
    to every lot or only to lots on Route 1 (its note 1; D-0003); and what building standards, if any,
    apply in SD-Conservation, SD-Campus and SD-Marine, which have no Permitted Buildings table.
  - **For the next Code amendment (from the coverage answers):** put "max." on the bare Permitted
    Buildings numbers, or the "maximum" note on D1's and the SD districts' pages; add "sf" to the
    seven floor areas (D5 Mixed-Use; SD-Highway Commercial; SD-Fabrication); and reconcile §5.14.c.1.a
    (a public mezzanine needs an 18 ft story) with first-floor maximums of 10–16 ft, which allow
    one only in SD-Fabrication.

  For M4 and the redesign:
  - **Projects follow-ups:** the parcel card has no lot drawing (the snapshot drops the parcel's
    outline); the staff lock is a test seam until Milestone 6; the printouts (View) wait for
    Milestone 5.
  - **To check on an iPhone:** with the keyboard up on a long card (materials, walls), the card's
    footer may sit behind the keyboard until it is dismissed.
  - **For the chair (wording):** the work option "A change to a lot, use or building that doesn't fit
    today's Code" (approved as written; applicants no longer pick it, since "Type of project" prints
    from the parts).
  - **Planning Board (next amendment):** Article 5 §1.c lists "Special Use Building", but Article 9
    does not define it; the forms keep it (chair's ruling, 2026-10-23).
  - **O5 (CEO and Planning Board):** plain-language sign-off on the question wording — still open; M7.
  Raised by the screener rulings:
  - **Planning Board (next amendment):** Article 8 §11.b lists no line for additions; the chair ruled
    additions over 10,000 sf are a Large Project Plan — add it to §11.b so the Code says so.
  - **Planning Board / counsel:** Article 3 §8.c.1 says "State Highway (R4 or R5)" while §12.d.1 says
    "State Highway"; the inventory has 14 State-owned S1 segments (Main Street, River Road). The
    portal applies MaineDOT to any State-owned road (chair's ruling).
  - **For counsel:** confirm 30-A M.R.S. §4401(4) applies the 5-year window to dwelling units, which
    the chair's ruling on Article 8 §12.b.3 assumes.
  - **For counsel / typo list:** Article 2 §5.b.1 says "Zoning Map"; the rest of the Code says
    "District Map".
  - **Permit-review app:** its `clocks.json` omits the Residential Companion permit from the §15.d.1
    30-day clock, though §17.c.1 sends that procedure to §15.D (chair's ruling).
- **The adopted v1.0 edition** lacks chrome on physical page 12 and has the old margins; it cannot
  be re-rendered and the next amendment supersedes it.
