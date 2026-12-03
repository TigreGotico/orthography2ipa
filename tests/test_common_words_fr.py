"""French whole-word readings of common irregular words.

Expected IPA comes from the sources, never from the engine. Mapping to the spec
conventions: TLFi [g] is ɡ (U+0261), [ɑ̃] and [ə] are kept,
Martinon è and TLFi [pεi] are read as the [e] of an open syllable.
Sources: Martinon (1913) pp. 64 (femme), 148 (monsieur), 190 (pays); TLFi,
section Prononciation et orthographe of each entry.
"""
import pytest

import orthography2ipa as o2i


@pytest.mark.parametrize("text, expected", [
    ("femme", "fam"),
    ("monsieur", "məsjø"),
    ("second", "səɡɔ̃"),
    ("seconde", "səɡɔ̃d"),
    ("secondement", "səɡɔ̃dmɑ̃"),
    ("pays", "pei"),
    ("yeux", "jø"),
    ("oeil", "œj"),
    ("œil", "œj"),
    ("fils", "fis"),
    ("août", "u"),
    ("paon", "pɑ̃"),
    ("faon", "fɑ̃"),
    ("paonne", "pan"),
    ("paonneau", "pano"),
    ("faonne", "fan"),
    ("faonner", "fane"),
    ("faonneau", "fano"),
])
def test_irregular_word_reading(text, expected):
    assert o2i.transcribe(text, "fr-FR") == expected
