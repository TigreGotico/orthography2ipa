"""Belgian Dutch has monophthongs where the Netherlands close the long mid vowels.

Verhoeven (2005, JIPA 35(2), pp. 245-246): in Belgian Dutch [eː], [øː] and [oː] "are always monophthongs".
"""
import pytest

from orthography2ipa import G2P, get

NORTHERN = ("ei", "ou", "øy", "ᵊ")


@pytest.mark.parametrize("code", ["nl-BE", "nl-BE-x-antwerp"])
def test_no_rule_writes_a_northern_vowel(code):
    assert [r.id for r in get(code).allophone_rules if any(v in (r.surface or "") for v in NORTHERN)] == []


# INT pronunciation data: reflectie reː.ˈflɛk.siː, leproos leː.ˈproːs, rekwisiet reː.kʋiː.ˈsiːt, debrailleren.
@pytest.mark.parametrize("word, reading", [("rekwisieten", "reːkwiˈzitən"), ("debrailleren", "deːbraːiˈleːrən"), ("reflecteren", "reːflɛkˈteːrən")])
def test_an_unstressed_open_e_before_a_liquid_onset(word, reading):
    assert G2P("nl-BE").transcribe(word) == reading
