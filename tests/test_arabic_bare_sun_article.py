"""The article ال- assimilates to a sun letter in undiacritized ``ar`` input.

Written MSA omits the shadda that marks the assimilation, so the letter class
is the only signal: before a sun letter the lām drops and the letter doubles
(aš-šams), before a moon letter the lām stays (al-qamar). The expected values
spell the article as ``a`` plus the sun letter's own IPA value twice.
"""
from __future__ import annotations

import pytest

from orthography2ipa.g2p import G2P

# The 13 sun letters other than lām, with their ``ar`` consonant values.
SUN = {
    "ت": "t", "ث": "θ", "د": "d", "ذ": "ð", "ر": "r", "ز": "z", "س": "s",
    "ش": "ʃ", "ص": "sˤ", "ض": "dˤ", "ط": "tˤ", "ظ": "ðˤ", "ن": "n",
}


@pytest.fixture(scope="module")
def ar():
    return G2P("ar")


def _plain(ipa: str) -> str:
    return ipa.replace("ˈ", "").replace("ˌ", "")


@pytest.mark.parametrize("letter,ipa", sorted(SUN.items()))
def test_bare_article_assimilates_to_each_sun_letter(ar, letter, ipa):
    # An emphatic backs the adjacent /a/ to [ɑ] (AR_EMPH_BACK_A_BEFORE).
    vowel = "ɑ" if ipa.endswith("ˤ") else "a"
    out = _plain(ar.transcribe_word("ال" + letter + "م"))
    assert out.startswith(vowel + ipa + ipa), out


@pytest.mark.parametrize("word,expected", [
    ("الشمس", "aʃʃms"),
    ("الناس", "annaːs"),
    ("الدار", "addaːr"),
])
def test_bare_sun_words(ar, word, expected):
    assert _plain(ar.transcribe_word(word)) == expected


@pytest.mark.parametrize("word,expected", [
    ("القمر", "alqmr"),
    ("الشَّمْس", "aʃʃams"),
    ("قالت", "qalt"),
])
def test_moon_shadda_and_medial_forms_are_unchanged(ar, word, expected):
    assert _plain(ar.transcribe_word(word)) == expected


@pytest.mark.parametrize("word,expected", [
    ("الذي", "allaðiː"),
    ("التي", "allatiː"),
    ("الذين", "allaðiːna"),
    ("التزام", "iltizaːm"),
    ("التحق", "iltaħaqa"),
])
def test_relatives_and_form_viii_keep_the_lam(ar, word, expected):
    assert _plain(ar.transcribe_word(word)) == expected


@pytest.mark.parametrize("code,word,expected", [
    ("arz-EG", "الثوم", "ittuːm"),
    ("arz-EG", "الذهب", "iddhb"),
    ("apc-LB", "الثوم", "ittwm"),
    ("ary-MA", "الذهب", "addhb"),
    ("ar-x-maghrebi", "الظهر", "ɑdˤdˤhr"),
])
def test_lect_doubles_its_own_reflex_of_the_letter(code, word, expected):
    # These lects merge the interdentals into stops, so the doubled
    # consonant after the article is a stop, never θ/ð/ðˤ.
    assert _plain(G2P(code).transcribe_word(word)) == expected
