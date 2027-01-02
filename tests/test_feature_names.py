"""The public names of the feature vector, in vector order."""
import re
from pathlib import Path

from orthography2ipa.feats import (FEATURE_NAMES, NUM_FEATURES, consonant_features,
                                   vectorize_phones, vowel_features)

EXPECTED = (
    "syllabic", "sonorant", "consonantal", "continuant", "delayed_release", "lateral",
    "nasal", "strident", "voice", "spread_glottis", "constricted_glottis", "anterior",
    "coronal", "distributed", "labial", "high", "low", "back", "round", "tense", "long",
    "click", "nasal_vowel",
)


def test_names_and_order():
    assert FEATURE_NAMES == EXPECTED
    assert NUM_FEATURES == 23


def test_names_index_the_vector():
    value = dict(zip(FEATURE_NAMES, vectorize_phones("m")))
    assert (value["nasal"], value["labial"], value["voice"], value["syllabic"]) == (True, True, True, False)
    assert dict(zip(FEATURE_NAMES, vectorize_phones("ǀ")))["click"] is True
    assert dict(zip(FEATURE_NAMES, vectorize_phones("ã")))["nasal_vowel"] is True
    assert dict(zip(FEATURE_NAMES, vectorize_phones("a")))["nasal_vowel"] is False


def test_index_sets_stay_in_range():
    assert vowel_features | consonant_features <= set(range(len(FEATURE_NAMES)))


def test_the_guide_lists_the_same_names():
    page = (Path(__file__).parent.parent / "docs" / "guide" / "distance.md").read_text(encoding="utf-8")
    block = re.search(r"```text\n(syllabic.*?)```", page, re.S).group(1)
    assert tuple(n.strip() for n in block.replace("\n", " ").split(",")) == EXPECTED
