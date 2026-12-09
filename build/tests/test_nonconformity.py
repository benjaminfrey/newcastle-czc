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

S25_HEADINGS = ["### a. PURPOSE", "### b. APPLICABILITY", "### c. HOW THE TYPES RELATE",
                "### d. GENERAL RULES", "### e. PROOF, DETERMINATIONS AND THE REGISTER"]


def _s25() -> str:
    return _section(8, 25)


def _sub(letter: str) -> str:
    """Article 8 Section 25.<letter>, whitespace-collapsed."""
    m = re.search(rf"^### {letter}\. .*?(?=^### [a-z]\. |\Z)", _s25(), flags=re.M | re.S)
    assert m, f"Section 25 has no subsection {letter}"
    return _flat(m.group(0))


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
    b = _sub("b")
    for s in ("Shoreland Zoning Ordinance", "Article 8 Section 22", "Article 7 Section 3.e.8",
              "Article 7 Section 3.i", "Article 1 Section 2.c.1"):
        assert s in b, s


def test_the_three_relationship_rules_are_stated():                           # N23, N7
    c = _sub("c").lower()
    for s in ("never exceed", "one loss", "more nonconforming than it lawfully was"):
        assert s in c, s
    assert "TABLE 8.2 NONCONFORMITY AT A GLANCE" in _s25()


def test_loss_periods_and_extension():                                        # N3, N4
    d = _sub("d")
    assert "Zoning Permit" in d and "within 12 months" in d
    assert "one extension of up to 12 months" in d
    assert "in writing before" in d
    assert "obtaining the permit, not to completing the work" in d


def test_voluntary_demolition_is_a_special_permit_before_demolition():        # N5, N28
    d = _sub("d")
    assert "Special Permit under Article 8 Section 18" in d
    assert "before demolition" in d
    assert "Article 8 Section 22" in d and "completed first" in d


def test_the_ratchet_names_every_protected_feature():                         # N15, N27
    d = _sub("d")
    for s in ("Critical Root Zone", "Significant Tree", "20%", "wetland", "Resource Protection",
              "Article 8 Section 22", "subsurface wastewater", "well", "Article 3",
              "most conforming"):
        assert s in d, s


def test_lighting_exception_is_stated_once_in_the_general_rules():           # N26
    d = _sub("d")
    assert "lighting fixture" in d and "must meet this Code" in d


def test_no_waiver_language_in_section_25():                                  # N13
    assert not re.search(r"\bwaive", _s25(), flags=re.I)


def test_proof_burden_flips():                                                # N19
    e = _sub("e")
    assert "burden" in e and "owner" in e and "Town" in e
    for s in ("assessor", "aerial", "photograph", "sworn"):
        assert s in e, s


def test_determinations_are_delivered_and_registered():                       # N17, N18
    e = _sub("e")
    for s in ("in writing", "delivered", "Article 8 Section 23", "register", "annual",
              "Planning Board", "Board of Selectmen"):
        assert s in e, s
    assert "Article 8.A.6" not in _s25()
