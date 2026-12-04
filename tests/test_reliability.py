"""The reliability score behind G2P.word_confidence.

The expected values are worked by hand from the counts of a small table:
prior = (60 + 5 × 0.5) / 105, a unit's rate = (right + 5 × prior) / (seen + 5),
and the score is the sum of the unit shifts in log-odds.
"""
import json
from importlib import resources

import pytest

from orthography2ipa import G2P, reliability
from orthography2ipa.g2p import CONFIDENCE_LEVELS, confidence_level
from orthography2ipa.phonetok import Candidate, SegmentSlot

#: MIN_SEEN of scripts/gen_confidence_tables.py.
MIN_SEEN = 5

TABLES = {
    "_pooled": {"source": "test", "words": [50, 100], "override": [9, 10]},
    "xx": {"source": "test", "words": [60, 100],
           "units": {"a→a": [9, 10], "^ a→a": [1, 10], "b→b": [10, 10]}},
}


@pytest.fixture
def tables(monkeypatch):
    monkeypatch.setattr(reliability, "_read", TABLES.get)
    reliability.table.cache_clear()
    reliability.pooled.cache_clear()
    yield
    reliability.table.cache_clear()
    reliability.pooled.cache_clear()


def slot(grapheme, ipa, position=0):
    return SegmentSlot(grapheme, (position, position + 1), (Candidate(ipa, 0.0),))


def test_units_are_mappings_and_adjacent_pairs():
    assert reliability.units([slot("c", "k"), slot("a", "a", 1)]) == [
        "^ c→k", "a→a", "a→a $", "c→k", "c→k a→a"]


def test_word_with_no_known_unit_gets_the_language_rate(tables):
    assert reliability.word_reliability("xx", [slot("z", "z")]) == pytest.approx(62.5 / 105)


def test_one_unit_gives_its_smoothed_rate(tables):
    # (9 + 5 × 0.595238) / 15; the word is not at the start, so "^ a→a" is absent.
    slots = [slot("z", "z"), slot("a", "a", 1)]
    assert reliability.word_reliability("xx", slots) == pytest.approx(0.7984127, abs=1e-6)


def test_two_units_add_their_shifts(tables):
    # a→a raises the score, "^ a→a" (1 right of 10) lowers it: 0.492752.
    assert reliability.word_reliability("xx", [slot("a", "a")]) == pytest.approx(0.4927523, abs=1e-6)


def test_a_rate_never_passes_the_ceiling(tables):
    # b→b is 10 of 10; its rate is (10 + 2.97619) / 15 = 0.865079, under 0.98.
    slots = [slot("z", "z"), slot("b", "b", 1), slot("z", "z", 2)]
    assert reliability.word_reliability("xx", slots) == pytest.approx(0.8650794, abs=1e-6)


def test_a_lect_reads_the_table_of_its_base_tag(tables):
    assert reliability.table("xx-YY-x-north") is TABLES["xx"]


def test_a_language_with_no_table_gets_the_pooled_rate(tables):
    assert reliability.word_reliability("qq", [slot("a", "a")]) == 0.5


def test_levels():
    assert confidence_level(0.0) == "low"
    assert confidence_level(CONFIDENCE_LEVELS["medium"]) == "medium"
    assert confidence_level(1.0) == "high"
    assert CONFIDENCE_LEVELS["low"] == 0.0 < CONFIDENCE_LEVELS["medium"] < CONFIDENCE_LEVELS["high"]


def test_breakdown_value_is_reliability_times_coverage():
    b = G2P("en-GB").confidence_breakdown("bar你")
    assert b.coverage == pytest.approx(0.75)
    assert b.value == pytest.approx(b.reliability * 0.75)
    assert b.level == confidence_level(b.value)


def test_shipped_table_separates_a_regular_word_from_an_irregular_one():
    # pt-PT table: casa uses c→k (211 of 613 words right) and a→ɐ (416 of 1307).
    # exame uses e→ɨ (126 of 757) and e→e (52 of 197), and its ⟨x⟩→z has no
    # entry: 0.0235 against 0.2886.
    g = G2P("pt-PT")
    assert g.word_confidence("casa") > g.word_confidence("exame")


def _shipped():
    root = resources.files("orthography2ipa") / "confidence"
    return {p.name[:-5]: json.loads(p.read_text(encoding="utf-8"))
            for p in root.iterdir() if p.name.endswith(".json")}


def test_every_shipped_table_is_valid():
    tables = _shipped()
    pooled_counts = tables.pop("_pooled")
    for key in ("words", "override"):
        right, seen = pooled_counts[key]
        assert 0 < right < seen, key
    assert tables
    for code, found in tables.items():
        assert set(found) == {"source", "words", "units"}, code
        right, seen = found["words"]
        assert 0 <= right <= seen and seen > 0, code
        for key, (right, seen) in found["units"].items():
            assert 0 <= right <= seen, (code, key)
            assert seen >= MIN_SEEN, (code, key)
