"""The Gulf article vowel: al with no word before it, i after a consonant, Kuwaiti il.

Qafisheh 1970, Basic Gulf Arabic (Abu Dhabi), p. 7 gives 'al-ḥamd, 'al-ḥaal and
'as-salaam for a noun alone and «If the article prefix is preceded by a consonant,
the 'a changes into i» (keef il-ḥaal, ʿaleek is-salaam). pp. 22-23: after a vowel,
'al- «is reduced to l- or an assimilated consonant only» (fii l-madrasa,
haaδi l-mudiira). Yassin 1975 §1.4.6.2 p. 31 gives the Kuwaiti article as ʔil
(ʔilcibiir, ʔilmuṭar), its i elided after a vowel-final word (filbeet).
"""
import pytest

import orthography2ipa as o2i

FOLLOW_AFB = ("afb", "afb-AE", "afb-BH", "afb-QA",
              "afb-SA-x-dawasir", "afb-SA-x-sharqiya", "abv-BH")

# abv-BH has its own k, ð and q values; the article part is the same.
ABV_BH_CONSONANTS = {
    "عليك السلام": "ˈʕliːtʃ issˈlaːm",
    "هذي المديرة": "ˈhdiː lmˈdiːra",
    "قال": "ˈkal",
    "القمر": "ˈalkmr",
}

# Qafisheh p. 7: 'as-salaam (sun letter doubles after a), 'al-ḥaal (moon letter).
ISOLATED_AL = {
    "الشمس": "ˈaʃʃms",
    "القمر": "ˈalɡmr",
    "التمر": "ˈattmr",
    "الباب": "alˈbaːb",
    "البيت": "alˈbiːt",
    "اللي": "ˈalliː",
}

# Yassin p. 31: ʔilcibiir, ʔilmuṭar.
ISOLATED_IL = {
    "الشمس": "ˈiʃʃms",
    "القمر": "ˈilɡmr",
    "التمر": "ˈittmr",
    "الباب": "ilˈbaːb",
    "البيت": "ilˈbiːt",
    "اللي": "ˈilliː",
}


@pytest.mark.parametrize("lect", FOLLOW_AFB)
@pytest.mark.parametrize("word, ipa", ISOLATED_AL.items())
def test_article_alone_reads_al(lect, word, ipa):
    ipa = ABV_BH_CONSONANTS.get(word, ipa) if lect == "abv-BH" else ipa
    assert o2i.transcribe(word, lect) == ipa


@pytest.mark.parametrize("lect", FOLLOW_AFB + ("afb-KW",))
def test_other_vowel_stays_a_candidate(lect):
    firsts = {p.segments[0] for p in o2i.G2P(lect).candidates("القمر")}
    assert {"al", "il"} <= firsts


@pytest.mark.parametrize("word, ipa", ISOLATED_IL.items())
def test_kuwaiti_article_alone_reads_il(word, ipa):
    assert o2i.transcribe(word, "afb-KW") == ipa


@pytest.mark.parametrize("lect", FOLLOW_AFB + ("afb-KW",))
@pytest.mark.parametrize("phrase, ipa", [
    ("عليك السلام", "ˈʕliːk issˈlaːm"),   # Qafisheh p. 7 ʿaleek is-salaam
    ("كيف الحال", "ˈtʃiːf ˈilħal"),       # Qafisheh p. 7 keef il-ḥaal
    ("من البيت", "ˈmn ilˈbiːt"),
    ("في المدينة", "ˈfiː lmˈdiːna"),      # Qafisheh p. 22 fii l-madrasa; Yassin p. 31 filbeet
    ("هذي المديرة", "ˈhðiː lmˈdiːra"),    # Qafisheh p. 23 haaδi l-mudiira
])
def test_article_in_a_phrase(lect, phrase, ipa):
    ipa = ABV_BH_CONSONANTS.get(phrase, ipa) if lect == "abv-BH" else ipa
    assert o2i.transcribe(phrase, lect) == ipa


@pytest.mark.parametrize("lect", FOLLOW_AFB + ("afb-KW",))
@pytest.mark.parametrize("word, ipa", [("خالد", "ˈχald"), ("قال", "ˈɡal")])
def test_alif_lam_inside_a_word_is_not_the_article(lect, word, ipa):
    ipa = ABV_BH_CONSONANTS.get(word, ipa) if lect == "abv-BH" else ipa
    assert o2i.transcribe(word, lect) == ipa


@pytest.mark.parametrize("lect, word, ipa", [
    ("arz-EG", "الشمس", "ˈiʃʃms"),
    ("ar", "الشمس", "ˈaʃʃms"),
    ("ar", "القمر", "ˈalqmr"),
])
def test_other_lects_unchanged(lect, word, ipa):
    assert o2i.transcribe(word, lect) == ipa
