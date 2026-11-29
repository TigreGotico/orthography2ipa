"""The deprecated o2i script distance shims return the linguatag values."""
import itertools

import linguatag
import pytest

from orthography2ipa.script_distance import (
    SCRIPT_REGISTRY,
    script_distance,
    script_distance_by_name,
)

PAIRS = list(itertools.product(sorted(SCRIPT_REGISTRY), repeat=2))


def test_pair_count():
    assert len(SCRIPT_REGISTRY) == 21
    assert len(PAIRS) == 441


@pytest.mark.parametrize("a,b", PAIRS)
def test_by_name_matches_linguatag_and_warns(a, b):
    with pytest.warns(DeprecationWarning, match="linguatag.script_distance_by_name"):
        d = script_distance_by_name(a, b)
    assert d == linguatag.script_distance_by_name(a, b)


@pytest.mark.parametrize("a,b", PAIRS)
def test_features_match_linguatag_and_warn(a, b):
    with pytest.warns(DeprecationWarning, match="linguatag.script_distance"):
        d = script_distance(SCRIPT_REGISTRY[a], SCRIPT_REGISTRY[b])
    assert d == linguatag.script_distance(
        linguatag.script_features(a), linguatag.script_features(b))
