"""segment_distance is memoised without changing any value or option behaviour.

The literals were computed by the unmemoised code. Literals compare with a 1e-12 tolerance:
language-level sums run over sets, so their last bit depends on the hash seed,
and the last digit of a segment value depends on the platform. The cached call is
also compared exactly with the uncached `__wrapped__` call of the same process.
The ancestry term of `full_distance` belongs to linguatag, so the test takes it from there.
"""
import linguatag
import pytest

import orthography2ipa
from orthography2ipa.distance import (
    full_distance,
    inventory_distance,
    phonological_distance,
    segment_distance,
)

PAIRS = {
    ("pt-PT", "es-ES"): (0.21661900286704905, 0.05333936375277406),
    ("en-US", "ru"): (0.3667524291514025, 0.07926751659913871),
}


@pytest.mark.parametrize("pair,expected", PAIRS.items())
def test_language_distances_keep_their_values(pair, expected):
    a, b = (orthography2ipa.get(c) for c in pair)
    combined, feature_mean = expected
    pd = phonological_distance(a, b)
    assert pd.combined == pytest.approx(combined, rel=1e-12)
    assert pd.inventory.feature_mean == pytest.approx(feature_mean, rel=1e-12)
    assert inventory_distance(a, b).feature_mean == pytest.approx(feature_mean, rel=1e-12)
    ancestry = 1.0 - linguatag.ancestry_similarity(a.code, b.code)
    assert full_distance(a, b) == pytest.approx(0.6 * combined + 0.4 * ancestry, rel=1e-12)


@pytest.mark.parametrize("pair,value", [
    (("p", "b"), 0.042553191489361715),
    (("p", "a"), 1.0),
    (("a", "a"), 0.0),
    (("p", "∅"), 1.0),
])
def test_segment_distance_keeps_its_values(pair, value):
    assert segment_distance(*pair) == pytest.approx(value, rel=1e-12)
    assert segment_distance(*pair) == segment_distance.__wrapped__(*pair)
    assert segment_distance(*pair) == segment_distance.__wrapped__(*pair)


def test_strict_is_not_served_from_the_lenient_entry():
    assert segment_distance("p", "Q") == 1.0
    with pytest.raises(ValueError):
        segment_distance("p", "Q", strict=True)
    assert segment_distance("p", "Q") == 1.0
    assert segment_distance("p", "Q", False) == 1.0
    assert segment_distance("p", "b", strict=True) == segment_distance("p", "b")


def test_repeated_pair_is_a_cache_hit():
    segment_distance("t", "k")
    hits = segment_distance.cache_info().hits
    assert segment_distance("t", "k") == segment_distance("t", "k")
    assert segment_distance.cache_info().hits == hits + 2


# Values of phonetic_distance before the per-phone memo (commit 3fb102f04).
@pytest.mark.parametrize("a, b, want", [
    ("a", "e", 0.11428571428571427),
    ("p", "b", 0.042553191489361715),
    ("ã", "a", 0.028571428571428577),
    ("r̩", "r", 0.10730804810360778),    # a syllabic consonant against its base
    ("n̩ː", "n", 0.10730804810360778),
    ("á", "a", 0.0),                      # a tone mark is free
    ("a", "p", 1.0),                      # vowel against consonant
    ("x͡", "a", 1.0),                     # the class decides before the vector
    ("x͡", "p", 3.0),                     # a phone the table cannot resolve
    ("tʃ", "t͡ʃ", 3.0),
    (" ", "a", 1.0), (" ", " ", 0.0),
])
def test_phonetic_distance_keeps_its_values(a, b, want):
    from orthography2ipa.feats import phonetic_distance
    assert phonetic_distance(a, b) == pytest.approx(want, abs=1e-12)
    assert phonetic_distance(b, a) == pytest.approx(want, abs=1e-12)


@pytest.mark.parametrize("pair", [("pt-PT", "es-ES"), ("en-US", "ru"), ("ar", "ja"), ("sw", "hi")])
def test_inventory_distance_is_the_all_pairs_minimum(pair):
    """The class shortcut of inventory_distance skips only pairs that are 1.0."""
    from orthography2ipa.distance import _extract_phonemes
    a, b = (_extract_phonemes(orthography2ipa.get(c)) for c in pair)

    def mean_min(src, tgt):
        return sum(min(segment_distance(s, t) for t in tgt) for s in src) / len(src)

    want = (mean_min(a, b) + mean_min(b, a)) / 2
    got = inventory_distance(*(orthography2ipa.get(c) for c in pair)).feature_mean
    assert got == pytest.approx(want, abs=1e-12)
    assert 0.0 < got < 1.0
