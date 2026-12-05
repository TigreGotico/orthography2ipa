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


def _specs_with_sun_rules():
    from orthography2ipa import available_codes, get
    codes = []
    for code in sorted(available_codes(include_stubs=True)):
        try:
            spec = get(code)
        except Exception:
            continue
        ids = {r.id for r in spec.allophone_rules or ()}
        if "ال" in (spec.graphemes or {}) and "AR_SUN_ARTICLE" in ids and any(
                i.startswith("AR_SUN_GEMINATE_") for i in ids):
            codes.append(code)
    return codes


@pytest.mark.parametrize("code", _specs_with_sun_rules())
def test_sun_rules_match_the_lects_own_letter_values(code):
    # The article loses its lām and the sun letter doubles with this lect's
    # own value of it, never an inherited MSA value.
    from orthography2ipa import get
    spec = get(code)
    rules = {r.id: r for r in spec.allophone_rules if r.id.startswith("AR_SUN_")}
    article = spec.graphemes["ال"][0]
    for rid in ("AR_SUN_ARTICLE", "AR_SUN_ARTICLE_EMPHATIC"):
        assert tuple(rules[rid].phonemes) == (article,), (code, rid)
        assert rules[rid].surface in (article[0], "ɑ"), (code, rid)
    geminates = [r for r in rules.values() if r.id.startswith("AR_SUN_GEMINATE_")]
    assert len(geminates) == len(SUN), code
    for rule in geminates:
        value = spec.graphemes[rule.grapheme[0]][0]
        assert tuple(rule.phonemes) == (value,), (code, rule.id)
        assert rule.append == value, (code, rule.id)


@pytest.mark.parametrize("code", ["arb", "jrb", "xaa"])
def test_specs_without_geminate_rules_assimilate_the_article_only(code):
    # These specs write no second copy of the sun letter: the article loses its
    # lām and the letter keeps its single value.
    from orthography2ipa import get
    spec = get(code)
    ids = {r.id for r in spec.allophone_rules}
    assert not any(i.startswith("AR_SUN_GEMINATE_") for i in ids)
    article = spec.graphemes["ال"][0]
    for rid in ("AR_SUN_ARTICLE", "AR_SUN_ARTICLE_EMPHATIC"):
        rule = next(r for r in spec.allophone_rules if r.id == rid)
        assert tuple(rule.phonemes) == (article,), (code, rid)
        assert rule.surface in (article[0], "ɑ"), (code, rid)


def test_vocalized_word_without_shadda_keeps_the_lam(ar):
    # The author pointed the word and wrote no shadda on the sun letter.
    assert _plain(ar.transcribe_word("الصْبَاح")) == "alsˤbaːħ"


def test_article_stays_its_own_slot(ar):
    # Downstream rescorers (arbtok SunLetterRescorer) find the article by its
    # grapheme; a fused article+letter grapheme would hide it.
    from orthography2ipa.phonetok import PhonetokTokenizer
    tokens = PhonetokTokenizer(ar.spec).tokenize("الشمس")
    assert tokens[0].grapheme == "ال"
