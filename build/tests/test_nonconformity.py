"""Nonconformity (specs/2026-12-08-nonconformity-design.md; decisions N1-N31;
plan plans/2026-12-09-nonconformity.md). Facts that must agree across
Articles once every non-shoreland nonconformity rule lives in Article 8
Section 25: the single-definition rule, the reduced-setback arithmetic against
the district tables, the worked examples, and that every reference into a
renumbered section resolves.
"""

from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SRC = REPO / "source"

NEW_TERMS = [
    "Nonconforming Lot", "Nonconforming Structure", "Nonconforming Use",
    "Nonconforming Condition", "Date of Nonconformity", "Increase in Nonconformity",
    "Involuntary Loss", "Voluntary Demolition", "Good Cause", "Vacant Building",
    "Significant Tree",
]
RETIRED_TERMS = ["Nonconformity", "Nonconforming Conditions", "Abandoned",
                 "Significant Street Tree"]

GOOD_CAUSE = ("a delay that is beyond the owner's reasonable control and that the owner is "
              "actively working to resolve, such as an unsettled insurance claim, pending "
              "litigation, a permit or approval pending from another agency, the unavailability "
              "of contractors or materials, weather, or the serious illness or death of the owner "
              "or a member of the owner's household")


def _flat(s: str) -> str:
    return " ".join(s.split())


def _article(n: int) -> str:
    (path,) = SRC.glob(f"article-0{n}-*.md")
    return path.read_text(encoding="utf-8")


def _section(n_article: int, n_section: int) -> str:
    text = _article(n_article)
    m = re.search(rf"^## {n_section}\. .*?(?=^## \d+\. |\Z)", text, flags=re.M | re.S)
    assert m, f"Article {n_article} has no Section {n_section}"
    return m.group(0)


def _terms() -> list[str]:
    return re.findall(r"^\*\*(.+?):\*\*\s*$", _article(9), flags=re.M)


def _def(term: str) -> str:
    m = re.search(rf"^\*\*{re.escape(term)}:\*\*\s*\n(.*?)(?=^\*\*[^\n]+:\*\*\s*$|\Z)",
                  _article(9), flags=re.M | re.S)
    assert m, f"{term!r} is not defined"
    return _flat(m.group(1))


# --- Task 1: Article 9 ----------------------------------------------------------

def test_each_new_term_is_defined_exactly_once():
    terms = _terms()
    for t in NEW_TERMS:
        assert terms.count(t) == 1, f"{t!r} defined {terms.count(t)} times"


def test_retired_terms_are_gone():
    assert not set(RETIRED_TERMS) & set(_terms())


def test_new_terms_sit_alphabetically_between_their_neighbours():
    """Only the new terms: the adopted Article 9 has out-of-order pairs this
    amendment does not reorder."""
    terms = _terms()
    for t in NEW_TERMS:
        i = terms.index(t)
        before = terms[i - 1].lower() if i > 0 else ""
        after = terms[i + 1].lower() if i + 1 < len(terms) else "￿"
        assert before <= t.lower() <= after, f"{t!r} sits between {terms[i-1]!r} and {terms[i+1]!r}"


def test_good_cause_is_verbatim():                                             # N6
    d = _def("Good Cause")
    assert GOOD_CAUSE in d
    assert "Financial difficulty alone is not good cause" in d


def test_date_of_nonconformity_covers_every_amendment():                       # spec §7.3
    assert ("the effective date of this Code, or of the amendment to this Code, that first caused"
            in _def("Date of Nonconformity").lower().replace("code", "Code"))


def test_definitions_drop_signs_and_site_characteristics():                    # memo F10
    for t in ("Nonconforming Lot", "Nonconforming Structure", "Nonconforming Use",
              "Nonconforming Condition"):
        d = _def(t).lower()
        assert not re.search(r"\bsigns?\b", d), t
        assert "site characteristics" not in d, t


def test_voluntary_demolition_threshold():                                     # N25
    assert "more than half of the building's exterior walls, measured by length" in _def(
        "Voluntary Demolition")


def test_significant_tree():                                                   # N16
    d = _def("Significant Tree")
    for s in ("6 inches", "Critical Root Zone", "Certified Arborist"):
        assert s in d, s
    art3 = _article(3)
    assert "Significant Street Tree" not in art3
    assert art3.count("Significant Tree") >= 4


def test_caliper_over_12_inches():                                             # N16
    d = _def("Caliper")
    assert "For trees less than 4 inches in diameter, caliper is measured 6 inches from the ground." in d
    assert ("For trees between 4 inches and 12 inches in diameter, caliper is measured 12 inches "
            "from the ground.") in d
    assert "more than 12 inches" in d
    assert "4.5 feet" in d


# --- Task 2: Article 8 Section 25, head and general rules ----------------------

S25_HEADINGS = ["### a. PURPOSE", "### b. APPLICABILITY", "### c. HIERARCHY OF NONCONFORMITIES",
                "### d. GENERAL", "### e. INVOLUNTARY LOSS", "### f. VOLUNTARY DEMOLITION",
                "### g. ADMINISTRATION"]


def _s25() -> str:
    return _section(8, 25)


def _sub(letter: str) -> str:
    """Article 8 Section 25.<letter>, whitespace-collapsed."""
    m = re.search(rf"^### {letter}\. .*?(?=^### [a-z]\. |\Z)", _s25(), flags=re.M | re.S)
    assert m, f"Section 25 has no subsection {letter}"
    return _flat(m.group(0))


def _rules() -> str:
    """The general rules: Subsections d (general), e (involuntary loss) and
    f (voluntary demolition), which were one subsection before 2026-12-09."""
    return " ".join(_sub(x) for x in "def")


def test_section_25_keeps_its_number_and_title():
    art8 = _article(8)
    assert re.search(r"^## 25\. NONCONFORMITY$", art8, flags=re.M)
    nums = [int(n) for n in re.findall(r"^## (\d+)\. ", art8, flags=re.M)]
    assert nums == list(range(1, 30))


def test_section_25_subsections_in_order():
    s = _s25()
    pos = [s.find(h + "\n") for h in S25_HEADINGS]
    assert -1 not in pos, dict(zip(S25_HEADINGS, pos))
    assert pos == sorted(pos)


def test_scope_defers_to_shoreland_section_22_and_right_to_farm():            # N24
    b = _flat(_sub("b"))
    for s in ("Shoreland Zoning Ordinance", "Article 8 Section 22", "Article 7 Section 3.e.8",
              "Article 7 Section 3.i"):
        assert s in b, s
    # Ben, 2026-12-09 (round 2): say what the agriculture rules do, not only where they are.
    assert "is not a nonconforming use, and may continue at its existing scale and location" in b
    assert "does not become nonconforming when a dwelling is later built near it" in b

def test_the_three_relationship_rules_are_stated():                           # N23, N7
    c = _sub("c").lower()
    for s in ("never exceed", "after an involuntary loss of a building, its use and site features return with it"):
        assert s in c, s
    assert "TABLE 8.2 NONCONFORMITY AT A GLANCE" in _s25()


def test_loss_periods_and_extension():                                        # N3, N4
    d = _rules()
    assert "Zoning Permit" in d and "within 12 months" in d
    assert "one extension of up to 12 months" in d
    assert "in writing before" in d
    assert "obtaining the permit, not to completing the work" in d


def test_voluntary_demolition_is_a_special_permit_before_demolition():        # N5, N28
    d = _rules()
    assert "Special Permit under Article 8 Section 18" in d
    assert "before demolition" in d
    assert "Article 8 Section 22" in d and "completed first" in d


def test_the_ratchet_names_every_protected_feature():                         # N15, N27
    d = _rules()
    for s in ("Critical Root Zone", "Significant Tree", "20%", "wetland", "Resource Protection",
              "Article 8 Section 22", "subsurface wastewater", "well", "Article 3",
              "most conforming"):
        assert s in d, s


def test_lighting_exception_is_stated_once_in_the_general_rules():           # N26
    """Ben, 2026-12-09 (round 2): the fixture rule was in d.5 and k.3; it lives
    once, in k.3, and still applies after an Involuntary Loss."""
    assert "lighting fixture" not in _rules()
    assert "a replaced lighting fixture, must meet this Code, even after an Involuntary Loss" in _sub("k")

def test_no_waiver_language_in_section_25():                                  # N13
    assert not re.search(r"\bwaive", _s25(), flags=re.I)


def test_proof_burden_flips():                                                # N19
    e = _sub("g")
    assert "burden" in e and "owner" in e and "Town" in e
    for s in ("assessor", "aerial", "photograph", "sworn"):
        assert s in e, s


def test_determinations_are_delivered_and_registered():                       # N17, N18
    e = _sub("g")
    for s in ("in writing", "delivered", "Article 8 Section 23", "register", "annual",
              "Planning Board", "Board of Selectmen"):
        assert s in e, s
    assert "Article 8.A.6" not in _s25()


# --- Task 3: Section 25 by type, the worksheet and the chart -------------------

import json
import math
import sys

sys.path.insert(0, str(REPO / "build"))
import typst_tables  # noqa: E402



def reduced_setback(required_dim: float, actual_dim: float, required_setback: float,
                    floor: float) -> float:
    """Spec §7.4, stated independently of the Code's own table: the shortfall,
    the proportional reduction rounded UP to the next half foot, the floor,
    and the cap (step 7 never exceeds step 4)."""
    shortfall = (required_dim - actual_dim) / required_dim
    reduced = math.ceil(round(required_setback * (1 - shortfall) * 2, 9)) / 2
    return min(required_setback, max(floor, reduced))


def _district(name_prefix: str) -> dict:
    data = json.loads((SRC / "article-02-data.json").read_text(encoding="utf-8"))
    (d,) = [x for x in data if f"{x['code']} {x['name']}".startswith(name_prefix)]
    return d


def _lv(district: dict, block_title: str, label: str) -> float:
    (blk,) = [b for b in district["left"] if b["title"] == block_title]
    (val,) = [v for k, v in blk["body"] if k == label]
    return float(re.match(r"([\d,]+) ft min", val).group(1).replace(",", ""))


def test_reduced_setback_never_exceeds_the_requirement():
    assert reduced_setback(50, 40, 0, 5) == 0


def test_rounding_is_up_to_the_half_foot():
    assert reduced_setback(50, 40, 8, 4) == 6.5


def test_floor_applies():
    assert reduced_setback(100, 20, 10, 5) == 5
    assert reduced_setback(100, 20, 10, 4) == 4


def test_worked_examples_match_the_district_tables():
    rh = _district("SD RURAL HIGHWAY")
    rh_front = reduced_setback(_lv(rh, "LOT DIMENSIONS", "Width"), 300,
                               _lv(rh, "PRIMARY BUILDING PLACEMENT", "Primary Front Setback"), 5)
    assert rh_front == 60
    # Ben, 2026-12-09 (round 2): Table 8.3 carries no example data.
    assert "D4 garage" not in _sub("h") and "6.5 ft" not in _sub("h")

def test_h3_states_the_reduction_in_its_own_words():
    """Ben, 2026-12-10: the worksheet leaves the Code, so h.3 states the rule
    itself -- shortfall, rounding, floor, cap -- and names the worksheet."""
    h = _flat(_sub("h"))
    for s in ("reduced by right in proportion to how far the lot falls short",
              "as a share of the requirement; if both fall short, the larger is used",
              "multiplied by 100% minus the shortfall and rounded up to the next half foot",
              "The reduced setback is the larger of that figure and the floor in item 4.a, but never more than the required setback",
              "Maximum setbacks are not reduced",
              "records the calculation on the Nonconformity Setback Worksheet and files it with the Zoning Permit"):
        assert s in h, s


def test_table_8_3_is_gone_and_h_has_no_example():
    """Ben, 2026-12-10: no Table 8.3, and no example in the Code."""
    a8 = _article(8)
    assert "TABLE 8.3" not in a8 and "Table 8.3" not in a8
    h = _flat(_sub("h"))
    assert "For example" not in h and "× 30%" not in h and "SD-Rural Highway" not in h

def test_reduction_covers_additional_structures_and_attached_components():     # N31
    f = _sub("h")
    for s in ("Additional Structure", "4 ft", "attached", "three Additional Structures",
              "Article 7 Section 3.g.5", "3.g.6"):
        assert s in f, s


def test_maximum_setbacks_do_not_change():                                    # N14
    assert "d. Maximum setbacks are not reduced." in _flat(_sub("h"))

def test_lots_no_merger_and_adu():                                             # N10
    """Ben, 2026-12-09 (round 2): h.1 drops the merger sentence; the ADU rule
    is general, so it moves to d."""
    f = _flat(_sub("h"))
    assert "does not merge" not in f
    assert "A Nonconforming Lot may be built on as this Code allows, but may not be further divided." in f
    assert "12 M.R.S. §§4807-A" in f
    d = _flat(_sub("d"))
    assert ("An accessory dwelling unit must be allowed on a lot that does not conform to the "
            "municipal zoning ordinance if the accessory dwelling unit does not further increase "
            "the nonconformity") in d and "30-A M.R.S. §4364-B" in d
    assert "4364-B" not in f

def test_buildings_deemed_conforming_as_to_form():                            # N9
    g = _sub("i")
    assert "deemed conforming as to form" in g
    assert "dimensional nonconformities" in g and "remain nonconforming" in g


def test_vacant_building_rule():                                              # N20
    g = _sub("i")
    assert "Vacant Building" in g and "D5, D6" in g
    assert "abandon" not in _s25().lower()


def test_uses_discontinuance_and_carve_out():                                 # N11, N12, N30
    h = _sub("j")
    for s in ("discontinued", "12 consecutive months", "one year", "Good Cause",
              "preceding three years", "weathertight", "condemn", "winteriz", "can be occupied"):
        assert s in h, s


def test_lighting_fixture_always_meets_code():                                # N26
    i = _sub("k")
    assert "lighting fixture" in i and "must meet this Code" in i


def test_thoroughfares_carry_reclassification_and_acceptance():               # N22
    j = _sub("l")
    for s in ("Article 3 Section 5.E", "Town Way", "Annual Town Meeting",
              "three or four dwelling units", "Special Permit"):
        assert s in j, s


def _glance_block() -> str:
    m = re.search(r"```\{=typst\}\n(?:(?!```).)*?TABLE 8\.2 NONCONFORMITY AT A GLANCE.*?\n```",
                  _s25(), flags=re.S)
    assert m, "TABLE 8.2 is not a raw-Typst block"
    return m.group(0)


def test_the_glance_table_is_a_full_page_float():
    block = _glance_block()
    assert 'scope: "parent"' in block and "float: true" in block
    out = typst_tables.md_outline(block)                    # the .md edition gets the chart's text
    assert out is not None and out.startswith("**TABLE 8.2 NONCONFORMITY AT A GLANCE**")


def _chart_outcomes() -> list[tuple[str, str]]:
    """(answer, reference) for every outcome the chart draws: o(kind, [answer], "ref")."""
    return re.findall(r'\bo\("\w+", \[([^\]]*)\], "([^"]*)"', _glance_block())


def _chart_refs() -> list[str]:
    """Every reference the chart prints: outcomes, and each question's qref / ref."""
    b = _glance_block()
    refs = [r for _, r in _chart_outcomes()]
    refs += re.findall(r'\b(?:qref|ref): "([^"]*)"', b)
    return refs


def test_the_md_outline_says_everything_the_chart_draws():
    """Drift guard: the .md edition is written by hand beside the chart, so every
    outcome the chart draws, and its reference, must appear in the outline."""
    out = typst_tables.md_outline(_glance_block())
    assert len(_chart_outcomes()) == 12     # 2 under the top questions, 10 in the grid
    for answer, ref in _chart_outcomes():
        plain = answer.replace("*", "")
        assert plain in out.replace("*", ""), plain
        assert ref in out, (plain, ref)


def _item_exists(letter: str, item: str, sub: str | None) -> bool:
    m = re.search(rf"^### {letter}\. .*?(?=^### [a-z]\. |\Z)", _s25(), flags=re.M | re.S)
    if not m:
        return False
    it = re.search(rf"^{item}\. .*?(?=^\d+\. |\Z)", m.group(0), flags=re.M | re.S)
    if not it:
        return False
    return sub is None or re.search(rf"^    {sub}\. ", it.group(0), flags=re.M) is not None


def test_every_chart_reference_points_to_an_item_that_exists():
    refs = _chart_refs()
    assert refs
    for ref in refs:
        ptrs = re.findall(r"\b([a-l])\.(\d+)(?:\.([a-f]))?\b", ref)
        assert ptrs, f"no pointer in {ref!r}"
        for letter, item, sub in ptrs:
            assert _item_exists(letter, item, sub or None), f"{ref}: {letter}.{item}"


# --- Task 4: the old homes are gone, numbering is consecutive, references resolve

import subprocess

ARTICLE_FILES = {n: next(SRC.glob(f"article-0{n}-*.md")).name for n in range(1, 10)}


def _paragraphs(text: str) -> list[str]:
    return [p for p in re.split(r"\n\s*\n", text) if p.strip()]


def _allowed_mention(n: int, para: str) -> bool:
    flat = _flat(para)
    if "Article 8 Section 25" in flat or "Shoreland" in flat or "shoreland" in flat:
        return True
    if n == 7 and ("A dwelling built after animal housing" in flat
                   or "without becoming a nonconforming use" in flat):
        return True                                   # Article 7 §3.e.8 and §3.i (N24)
    if n == 8 and "Changes to a nonconforming lot, use, structure, site improvement" in flat:
        return True                                   # Article 8 §§10.b.5, 11.b.5 triggers
    return False


def test_no_nonconformity_rules_outside_section_25():
    bad = []
    for n in range(1, 9):
        text = _article(n)
        if n == 8:
            text = text.replace(_s25(), "")
        for h in re.findall(r"^#{2,3} .*NONCONFORM.*$", text, flags=re.M | re.I):
            bad.append(f"Article {n}: heading {h!r}")
        for para in _paragraphs(text):
            if re.search(r"nonconform", para, flags=re.I) and not _allowed_mention(n, para):
                bad.append(f"Article {n}: {_flat(para)[:90]!r}")
    assert not bad, "\n".join(bad)


def test_retired_terms_are_unused():
    for f in SRC.glob("article-0*.md"):
        body = f.read_text(encoding="utf-8")
        for t in ("Abandoned", "abandoned building", "Significant Street Tree",
                  "Nonconforming Conditions"):
            assert t not in body, f"{f.name} still uses {t!r}"


TOUCHED = {2: [2], 4: [3, 8, 12], 5: [12], 6: [1, 2, 5, 6], 7: [1]}


def test_sections_are_consecutive():
    for n in range(2, 9):
        nums = [int(x) for x in re.findall(r"^## (\d+)\. ", _article(n), flags=re.M)]
        assert nums == list(range(1, len(nums) + 1)), f"Article {n}: {nums}"
    for n, secs in TOUCHED.items():
        for s in secs:
            letters = re.findall(r"^### ([a-z])\. ", _section(n, s), flags=re.M)
            assert letters == [chr(97 + i) for i in range(len(letters))], (n, s, letters)
    assert re.search(r"^## 17\. BUILDING GROUPS$", _article(5), flags=re.M)
    assert re.search(r"^### g\. NUISANCE STANDARDS$", _section(7, 1), flags=re.M)


REF = re.compile(r"Article (\d),? Section (\d+)(?:\.([A-Za-z]))?(?:\.(\d+))?(?:\.([a-z]))?\b")
ART3_INTERNAL = re.compile(r"(?<!Article 3 )(?<!Article \d, )\bSection (\d+)(?:\.([A-Za-z]))?(?:\.(\d+))?\b")
CHAIN = re.compile(r"Article (\d),? Section [0-9.A-Za-z]+((?:,? (?:and |or )?Sections? [0-9.A-Za-z]+)+)")
PRE_EXISTING: set[str] = set()   # broken in v1.2-draft already; reported, not fixed here


def _resolves(n: int, sec: str, letter: str | None, item: str | None) -> bool:
    text = _article(n)
    m = re.search(rf"^## {sec}\. .*?(?=^## \d+\. |\Z)", text, flags=re.M | re.S)
    if not m:
        return False
    if not letter:
        return True
    sub = re.search(rf"^### {letter.lower()}\. .*?(?=^### [a-z]\. |^## |\Z)", m.group(0),
                    flags=re.M | re.S)
    if not sub:
        return False
    return item is None or re.search(rf"^{item}\. ", sub.group(0), flags=re.M) is not None


def _reference_failures() -> list[str]:
    fails = []
    sources = [*(SRC / ARTICLE_FILES[n] for n in range(1, 10)), SRC / "article-02-data.json",
               *SRC.glob("*.typ")]
    for f in sources:
        body = f.read_text(encoding="utf-8")
        for m in REF.finditer(body):
            n, sec, letter, item = int(m.group(1)), m.group(2), m.group(3), m.group(4)
            if not 2 <= n <= 8:
                continue
            if not _resolves(n, sec, letter, item) and m.group(0) not in PRE_EXISTING:
                fails.append(f"{f.name}: {m.group(0)}")
        for m in CHAIN.finditer(body):        # "Article 5 Section 17.c and Section 17.d"
            n = int(m.group(1))
            if not 2 <= n <= 8:
                continue
            for c in re.finditer(r"Sections? (\d+)(?:\.([A-Za-z]))?(?:\.(\d+))?", m.group(2)):
                ref = f"Article {n} {c.group(0)}"
                if not _resolves(n, c.group(1), c.group(2), c.group(3)) and ref not in PRE_EXISTING:
                    fails.append(f"{f.name}: {ref} (continuing {m.group(0)[:30]!r})")
    art3 = _article(3)
    for m in ART3_INTERNAL.finditer(art3):
        before = art3[max(0, m.start() - 12):m.start()]
        if "Article" in before:
            continue
        ref = f"Article 3 {m.group(0)}"
        if not _resolves(3, m.group(1), m.group(2), m.group(3)) and ref not in PRE_EXISTING:
            fails.append(f"article-03 (internal): {m.group(0)}")
    return fails


def test_references_into_moved_sections_resolve():
    fails = _reference_failures()
    assert not fails, "\n".join(fails)


REPLACED_V12 = {   # spec §8: the provisions §25 replaces, as headings in v1.2-draft
    "article-01-general.md": [r"^5\. This Code must apply to each new use[^\n]*$"],
    "article-02-prefatory.md": [r"^### d\. NONCONFORMING LOTS\n.*?(?=^### )"],
    "article-03-streets-roads-driveways.md": [r"^## 14\. NONCONFORMING THOROUGHFARES\n.*?(?=^## |\Z)",
                                              r"^5\. The adoption of this Article does not require[^\n]*$"],
    "article-04-site-standards.md": [r"^### j\. NONCONFORMING VEHICULAR PARKING\n.*?(?=^### |^## )",
                                     r"^### e\. NONCONFORMING FENCES & WALLS\n.*?(?=^### |^## )",
                                     r"^### e\. NONCONFORMING LIGHTING\n.*?(?=^### |^## )"],
    "article-05-building-standards.md": [r"^### d\. NONCONFORMING SHOPFRONTS\n.*?(?=^### |^## )",
                                         r"^## 15\. NONCONFORMING BUILDINGS\n.*?(?=^## )"],
    "article-06-design-standards.md": [r"^2\. Renovations or reconstruction, including general maintenance[^\n]*$",
                                       r"^3\. Non-conforming structures or components shall be grandfathered[^\n]*$",
                                       r"^### f\. NONCONFORMING COMPONENTS\n.*?(?=^### |^## )",
                                       r"^### d\. NONCONFORMING ROOFS\n.*?(?=^### |^## )",
                                       r"^### d\. NONCONFORMING WINDOWS & DOORS\n.*?(?=^### |^## )"],
    "article-07-use-standards.md": [r"^### f\. NONCONFORMING USES\n.*?(?=^### )"],
    "article-08-administration.md": [r"^## 25\. NONCONFORMITY\n.*?(?=^## 26\. )"],
}


def _printed_words(text: str) -> int:
    """Words a reader sees: a raw-Typst table counts as its .md table (its cell
    text), not as Typst source and comments."""
    def table(m):
        return typst_tables.to_markdown(m.group(0)) or ""
    text = re.sub(r"```\{=typst\}.*?```", table, text, flags=re.S)
    return len(re.findall(r"[A-Za-z0-9%§][^\s|*]*", text))


def test_section_25_is_shorter_than_what_it_replaces():
    """Spec anti-goal: no section longer than the provisions it replaces.
    Article 9 is left out of both sides, and so is TABLE 8.2, which only
    restates the text (Ben, 2026-12-09)."""
    old_words = 0
    for name, pats in REPLACED_V12.items():
        text = subprocess.run(["git", "-C", str(REPO), "show", f"v1.2-draft:source/{name}"],
                              capture_output=True, text=True, check=True).stdout
        for p in pats:
            m = re.search(p, text, flags=re.M | re.S)
            assert m, f"{name}: {p}"
            old_words += _printed_words(m.group(0))
    new_words = _printed_words(re.sub(r"```\{=typst\}.*?```", "", _s25(), flags=re.S))
    assert new_words < old_words, (new_words, old_words)


# --- Final whole-branch review fixes (2026-12-09) ---------------------------

def test_a_thoroughfare_lost_involuntarily_is_restored_not_reconstructed():
    """Review finding 1: j.3 made every sub-base replacement Voluntary
    Demolition, so a washed-out road could not be restored as the chart and
    spec §7.2 / N26 say."""
    j = _flat(_sub("l"))
    assert re.search(r"Restoring a Thoroughfare after an Involuntary Loss under Subsection e\.1 is not substantial reconstruction", j)


def test_improving_a_road_is_charted_as_replacing_it():
    """Design critique (2026-12-09): improving a road toward its Type is
    substantial reconstruction (l.3), so the chart sends it through the Special
    Permit question, not to "Go ahead"."""
    b = _glance_block()
    # improving a road is substantial reconstruction (l.3): the Replace row, not Go ahead
    assert "*rebuild* or *improve* a road" in b
    assert re.search(r'improve\* a road\],\s*q: \[[^\]]*Special Permit[^\]]*\], qref: "f\.1, l\.3"', b)
    assert "Substantial reconstruction is Voluntary Demolition of a Thoroughfare, including improvement toward conformity" in _flat(_sub("l"))


def test_the_chart_says_obtained_within_12_months():
    """Design critique (2026-12-09): the chart said "applied for"; e.1 says the
    permit must be obtained, and e.2 allows one CEO extension."""
    # The chart's loss question uses the text's word: the permit is obtained, not
    # applied for, within 12 months (e.1); the CEO's one extension is shown (e.2).
    b = _glance_block()
    assert "Zoning Permit obtained *within 12 months*?" in b and "applied for" not in b
    assert "under a Zoning Permit obtained within 12 months of the loss" in _flat(_sub("e"))
    assert "The CEO may extend it once" in b


def test_the_special_permit_standard_overrides_section_18_discretion():
    """Review finding 5: 'must grant' needs to say it prevails over §18's
    discretion and harmony considerations."""
    d7 = re.search(r"Notwithstanding Article 8 Section 18.*?protected features are", _sub("f")).group(0)
    assert "Notwithstanding Article 8 Section 18.b.3 and Section 18.e" in d7


def test_the_arborist_rule_in_significant_tree_is_scoped_to_article_3():
    """Review finding 7: a bare sentence in the definition read as a Code-wide
    arborist requirement for any work near a 6-inch tree."""
    d = _def("Significant Tree")
    assert "Work within the Critical Root Zone of a Significant Tree is reviewed" not in d
    assert "Where Article 3 Section 3.G applies, work within its Critical Root Zone is reviewed by a Certified Arborist." in d


def test_applicability_makes_no_exclusivity_claim():
    """Ben, 2026-12-09 (round 2): b.1 no longer claims to be the only place
    nonconformity is regulated, so it need not list the district-page
    exception; the SD-Highway Commercial and SD-Fabrication rules stay put."""
    b = _flat(_sub("b"))
    assert "No other Section of this Code" not in b and "SD-Highway Commercial" not in b
    data = Path(REPO, "source/article-02-data.json").read_text(encoding="utf-8")
    assert data.count("allowed to continue until they are granted a change of use") == 2

def test_voluntary_demolition_of_a_site_feature_is_more_than_half():
    """Ben, 2026-12-09 (review finding 6): site features and structures other
    than buildings follow the buildings' more-than-half line, not 'in its
    entirety' (which let 95% of a parking lot be rebuilt by right)."""
    d = _def("Voluntary Demolition")
    assert "in its entirety" not in d
    assert "more than half of its length for a fence or wall" in d
    assert "more than half of its surface area" in d


def test_article_3_scope_note_allows_the_special_permit_route():
    """Review minor (Ben, fix): Art 3 §1.b.5 said conformity is required on
    substantial reconstruction with no word of §25.j.3's Special Permit."""
    a3 = _article(3)
    item = re.search(r"^5\. The adoption of this Article does not require[^\n]*", a3, flags=re.M).group(0)
    assert "unless a Special Permit is obtained first under Article 8 Section 25.l.3" in item


def test_the_ceo_extension_is_only_for_the_restoration_period():
    """Review minor (Ben, fix): d.5 spoke of 'the periods in this Section',
    which could be read to give the CEO the h.2 use extension."""
    d5 = _sub("e")
    assert "periods in this Section" not in d5
    assert "the period in item 1" in d5


# --- Ben's interview on the deferred review items (2026-12-09) --------------

def test_a_permitted_rebuild_pauses_the_use_clock():
    """Q1: a use's 12-month clock does not run while a d.6 Special Permit is
    valid, as after a fire, and the chart says so."""
    h4 = re.search(r"The period in item 2 does not run.*", _sub("j")).group(0)
    assert "while a Special Permit under Subsection f.1 remains valid" in h4


def test_voluntary_demolition_counts_over_twenty_years():
    """Q2: removal adds up across projects over any 20-year period."""
    assert "counted together over any 20-year period" in _def("Voluntary Demolition")


def test_a_component_is_measured_like_a_site_feature():
    """Q3: more than half of a porch, deck or other component is Voluntary
    Demolition of it; its replacement meets the form standards."""
    assert "a component of a building" in _def("Voluntary Demolition")
    assert "A replacement building or component must meet the form standards" in _flat(_rules())


def test_a_forwarded_application_gets_no_added_discretion():
    """Q4: §10.c.3 / §11.c.3 forwarding keeps the hearing, not discretion."""
    e = _flat(_sub("g"))
    assert re.search(r"Where the Code Enforcement Officer forwards an application under this Section .*Article 8 Section 10\.c\.3 or Section 11\.c\.3", e)
    assert "must approve what this Section allows" in e
    a8 = _article(8)
    assert a8.count("forward the application to the Planning Board for review and approval at a public hearing, subject to Article 8 Section 25.g.4") == 2


def test_the_right_of_way_exception_is_a_required_ratchet():
    """Q5: the narrow right-of-way rule is 'must approve the most conforming
    design', not 'may modify'."""
    j = _flat(_sub("l"))
    assert "may modify that standard" not in j
    assert "must approve the most conforming design that fits within the existing right-of-way" in j


def test_spec_n25_matches_more_than_half():
    """Q6: exactly half is alteration; the spec's 'at or above it' is corrected."""
    spec = Path(REPO, "specs/2026-12-08-nonconformity-design.md").read_text(encoding="utf-8")
    n25 = re.search(r"^\| N25 \|.*$", spec, flags=re.M).group(0)
    assert "at or above it" not in n25


def test_moving_covers_part_of_a_building():
    """Q7: 'in whole or in part' is restored."""
    assert "may be moved, in whole or in part, only to a location where it conforms" in _flat(_sub("i"))


def test_which_parts_of_the_tables_govern():
    """Ben, 2026-12-10 (final review): the notwithstanding clause is back.
    Article 1 Section 2.c.2 makes metrics in tables govern, and Table 8.2
    prints "12 months" and "3 years"; without the clause, a chart that drifted
    from the text would govern over it."""
    b = _flat(_sub("b"))
    assert ("5. Table 8.2 and the figure in Subsection c summarize this Section. They are "
            "illustrations under Article 1 Section 2.c.1, notwithstanding Article 1 Section 2.c.2; "
            "where they differ from its text, the text governs.") in b

def test_article_7_building_groups_typo_is_fixed():
    """Q9: 'Atricle 4 Section 17' becomes Article 5 Section 17."""
    a7 = _article(7)
    assert "Atricle" not in a7
    assert "Building Groups are defined in Article 5 Section 17 Building Groups." in a7


# --- Formatting to the 2020 Code's pattern (Ben, 2026-12-09) ----------------

S25_SUBSECTIONS = ["a. PURPOSE", "b. APPLICABILITY", "c. HIERARCHY OF NONCONFORMITIES",
                   "d. GENERAL", "e. INVOLUNTARY LOSS", "f. VOLUNTARY DEMOLITION",
                   "g. ADMINISTRATION", "h. LOTS", "i. BUILDINGS", "j. USES",
                   "k. SITE FEATURES", "l. THOROUGHFARES"]


def test_section_25_has_no_run_in_bold_labels():
    """The 2020 Code never opens a standard with a bold label; §25 follows it."""
    assert not re.findall(r"^\s*(?:\d+|[a-z])\. \*\*", _s25(), flags=re.M)


def test_section_25_subsections_follow_the_code_pattern():
    assert re.findall(r"^### (.+)$", _s25(), flags=re.M) == S25_SUBSECTIONS


def test_references_into_section_25_use_the_new_letters():
    a3 = _article(3)
    assert "Article 8 Section 25.j" not in a3 and a3.count("Article 8 Section 25.l") >= 8
    data = Path(REPO, "source/article-02-data.json").read_text(encoding="utf-8")
    assert data.count("see Article 8 Section 25.i.") == 2
    assert _article(8).count("subject to Article 8 Section 25.g.4") == 2


def test_never_more_nonconforming_is_the_first_general_standard():
    """Ben, 2026-12-09: c. is about the hierarchy; the ceiling applies to
    everything, so it opens d. GENERAL."""
    assert "more nonconforming than it lawfully was" not in _sub("c")
    assert re.search(r"### d\. GENERAL 1\. No permit, approval, or rule in this Section may make anything more nonconforming than it lawfully was", _sub("d"))


def test_round_two_clarity():
    """Ben, 2026-12-09 (round 2): standards say what they are about."""
    a = _flat(_sub("a")); g = _flat(_sub("g")); h = _flat(_sub("h")); i = _flat(_sub("i")); k = _flat(_sub("k"))
    assert "say in one place" not in a
    assert re.search(r"lawful; the Town then bears .* a\. The owner may rely on any credible evidence", g)
    assert "The 30-day appeal period under Article 8 Section 23 runs from the date of that delivery." in g
    assert "Land may be added to a Nonconforming Lot, or a lot line between it and an abutting lot adjusted, if neither lot becomes more nonconforming in width, frontage, or area" in h
    assert "Setbacks reduced under item 3 apply to the buildings and structures on the lot as follows:" in h
    assert "lot coverage" not in i and "building width and depth, floor area, number of stories, and floor heights" in i
    assert "The expansion of a nonconforming building is measured against the building type assigned to it under Subsection g.2" in i
    assert "follow Subsections d through f" not in k
    assert "lot coverage" not in Path(REPO, "source/article-09-definitions.md").read_text(encoding="utf-8").split("**Nonconforming Structure")[1][:400]


def test_the_chart_states_its_exceptions_in_the_texts_words():
    """Design critique (2026-12-09): each note on the chart matches the rule it
    summarizes -- maintained as j.3 defines it, the Board's one extension (j.2),
    reduced setbacks only on a lot this Code made too small (h.3), and a Special
    Permit the Board must grant, on placement only (f.2)."""
    b = _glance_block()
    assert "Except a home lived in or maintained (j.3) in the last 3 years. The Board may extend once (j.2)." in b
    assert "On a lot this Code made too small, setbacks shrink by h.3." in b
    assert "The Board must grant it, reviewing placement only." in b
    assert "Figure 8.3" not in b and "kept up" not in b
    assert "The Planning Board may extend the period once" in _flat(_sub("j"))
    assert "On a lot made nonconforming by this Code or an amendment to it" in _flat(_sub("h"))
    assert "the Planning Board must grant a Special Permit under item 1" in _flat(_sub("f"))
    assert "The review is of placement only" in _flat(_sub("f"))


def test_site_lighting_follows_item_3_even_after_a_loss():
    """Final review (2026-12-10), Ben: k.1's restore and Special Permit
    clauses yield to k.3, so a replaced fixture always meets this Code."""
    k = _flat(_sub("k"))
    assert "1. Except as item 3 provides, a nonconforming parking area, fence, wall, or lighting installation may continue" in k
    assert "a replaced lighting fixture, must meet this Code, even after an Involuntary Loss" in k


def test_the_chart_gives_both_halves_of_f2():
    """Final review (2026-12-10), Ben: the Board must require the most
    conforming placement; the old one stands only when there is none."""
    b = _glance_block()
    assert b.count("Keep the old placement, or the most conforming one the Board finds.") == 2  # chart + md outline
    assert "Keep the old placement." not in b


def test_board_answers_on_reduced_setbacks():
    """Ben, 2026-12-10, the three Board questions. No district sets a lot
    depth or a lot area: h.2 drops depth, and the shortfall is measured by
    width and frontage only. The Frontage Zone Setback is reduced like the
    other minimums."""
    h = _flat(_sub("h"))
    h2 = h.split(" 2. ", 1)[1].split(" 3. ", 1)[0]
    h3 = h.split(" 3. ", 1)[1].split(" 4. ", 1)[0]
    assert "depth" not in h2
    assert ("the minimum front, secondary front, side, and rear setbacks and the Frontage Zone "
            "Setback are reduced by right") in h3
    assert "The shortfall is how far the lot falls short of the required lot width or frontage" in h3
    assert "area" not in h3
