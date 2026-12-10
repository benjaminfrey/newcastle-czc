"""The Nonconformity Setback Worksheet (forms/), a Town form outside the Code.

Ben, 2026-12-10: Table 8.3 left the Code; h.3 states the rule and the CEO
records it on this worksheet, in a blank copy and a filled-in example copy.
These tests tie the form to h.3-h.4 so the two cannot drift apart unnoticed.
Spec: specs/2026-12-10-nonconformity-setback-worksheet-design.md
"""
import re
import subprocess
from pathlib import Path

import pymupdf
import pytest

REPO = Path(__file__).resolve().parents[2]
FORM = REPO / "forms" / "nonconformity-setback-worksheet.typ"
BLANK = "Nonconformity Setback Worksheet.pdf"
EXAMPLE = "Nonconformity Setback Worksheet (Example).pdf"


def _flat(s: str) -> str:
    return re.sub(r"\s+", " ", s)


def _h() -> str:
    a8 = (REPO / "source" / "article-08-administration.md").read_text(encoding="utf-8")
    return _flat(a8.split("### h. LOTS", 1)[1].split("### i. ", 1)[0])


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    out = tmp_path_factory.mktemp("forms")
    r = subprocess.run(["bash", "build/build-form.sh", str(out)], cwd=REPO,
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    return out


def _text(pdf: Path) -> str:
    with pymupdf.open(pdf) as d:
        return _flat(" ".join(p.get_text() for p in d))


def test_the_worksheet_carries_the_texts_rules():
    f = _flat(FORM.read_text(encoding="utf-8"))
    for s in ("5 ft floor", "4 ft floor", "no more than 3",
              "the larger of the rounded figure and the floor, but never more than the required setback",
              "made nonconforming by this Code or an amendment to it",
              "Article 8 Section 25.h.3–4 of the Core Zoning Code governs; this worksheet records the calculation"):
        assert s in f, s
    h = _h()
    for s in ("with a 5 ft floor", "with a 4 ft floor", "No more than three Additional Structures",
              "the larger of that figure and the floor in item 4.a, but never more than the required setback",
              "Nonconformity Setback Worksheet"):
        assert s in h, s


def test_the_worksheet_follows_the_boards_answers():
    """Ben, 2026-12-10: shortfall by width and frontage only; the Frontage
    Zone Setback is reduced (primary building only: the accessory tables set
    none)."""
    f = _flat(FORM.read_text(encoding="utf-8"))
    assert "Lot area" not in f
    assert "Frontage Zone" in f


def test_both_copies_build(built):
    for name in (BLANK, EXAMPLE):
        pdf = built / name
        assert pdf.exists(), name
        with pymupdf.open(pdf) as d:
            assert d.page_count == 1, name
            fonts = {f[3] for f in d[0].get_fonts()}
        assert any("Barlow" in f for f in fonts), fonts


def test_the_blank_copy_has_no_example_values(built):
    t = _text(built / BLANK)
    assert "Nonconformity Setback Worksheet" in t
    for s in ("D2", "60 ft", "EXAMPLE", "2027-014", "garage"):
        assert s not in t, s


def test_the_example_copy_is_marked_and_worked(built):
    t = _text(built / EXAMPLE)
    for s in ("EXAMPLE — not for filing", "D2 Neighborhood Residential", "25%", "75%", "9 ft", "4 ft"):
        assert s in t, s
