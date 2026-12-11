"""The article after a proclitic reads like the word-initial article.

و ب ف ك ل and the pairs وب فب وك وف are written as one word with the article.
Before a sun letter the lām drops and the letter doubles, as in الشمس
(Wright 1896 vol. I §14, p. 15); before a moon letter the lām stays; a
vocalized word follows its written marks. The expected strings are the
proclitic IPA, the lect's article vowel and the sun letter's value twice.
"""
from __future__ import annotations

import pytest

from orthography2ipa.g2p import G2P


def _plain(ipa: str) -> str:
    return ipa.replace("ˈ", "").replace("ˌ", "")


# ar and the lects that inherit its article: article vowel a.
MSA = {
    "والشمس": "waʃʃms",
    "بالشمس": "baʃʃms",
    "فالشمس": "faʃʃms",
    "كالشمس": "kaʃʃms",
    "لالشمس": "laʃʃms",
    "وبالشمس": "wbaʃʃms",
    "فبالشمس": "fbaʃʃms",
    "وكالشمس": "wkaʃʃms",
    "وفالشمس": "wfaʃʃms",
    "والتا": "wattaː",
    "والصا": "wɑsˤsˤɑː",
    "والنا": "wannaː",
    "والثالث": "waθθalθ",
    "فبالثا": "fbaθθaː",
    "والقمر": "walqmr",
    "وَالشَّمْس": "waʃʃams",
    "وَالشَمْس": "walʃams",
}
MSA_CONTROLS = {
    "فقالت": "fqalt",
    "خالد": "xald",
    "الثالث": "aθθalθ",
    "والله": "waɫɫɑːh",
    "اللي": "alliː",
}

# The lects whose article is il: the vowel is i and a vocalized word is as before.
EGYPTIAN = {
    "والشمس": "wiʃʃms",
    "بالشمس": "biʃʃms",
    "فالشمس": "fiʃʃms",
    "كالشمس": "kiʃʃms",
    "وبالشمس": "wbiʃʃms",
    "والتا": "wittaː",
    "والصا": "wisˤsˤɑː",
    "والنا": "winnaː",
    "وَالشَّمْس": "waʃʃams",
}
EGYPTIAN_CONTROLS = {
    "فقالت": {"arz-EG": "fʔilt", "aec-EG": "fɡilt", "arz-EG-x-fayyum": "fʔilt", "avl-EG": "fɡilt"},
    "خالد": {"arz-EG": "xild", "aec-EG": "xild", "arz-EG-x-fayyum": "xild", "avl-EG": "xild"},
    "والله": {"arz-EG": "wallaːh", "aec-EG": "wallaːh", "arz-EG-x-fayyum": "wallaːh", "avl-EG": "wallaːh"},
    "اللي": {"arz-EG": "illiː", "aec-EG": "illiː", "arz-EG-x-fayyum": "illiː", "avl-EG": "illiː"},
}
EGYPTIAN_LECTS = ["arz-EG", "aec-EG", "arz-EG-x-fayyum", "avl-EG"]


def _t(code: str, word: str) -> str:
    return _plain(G2P(code).transcribe_word(word))


@pytest.mark.parametrize("word,expected", sorted(MSA.items()))
def test_ar_proclitic_article(word, expected):
    assert _t("ar", word) == expected


@pytest.mark.parametrize("word,expected", sorted(MSA_CONTROLS.items()))
def test_ar_controls_are_unchanged(word, expected):
    assert _t("ar", word) == expected


@pytest.mark.parametrize("word,expected", [
    ("والشمس", "waʃʃms"), ("بالشمس", "baʃʃms"), ("فالشمس", "faʃʃms"),
    ("كالشمس", "kaʃʃms"), ("وبالشمس", "wbaʃʃms"), ("والقمر", "walqmr"),
    ("وَالشَّمْس", "waʃʃams"), ("فقالت", "fqalt"), ("خالد", "xald"),
    ("الثالث", "aθθalθ"), ("والله", "waɫɫɑːh"),
])
def test_arb_proclitic_article(word, expected):
    assert _t("arb", word) == expected


@pytest.mark.parametrize("word,expected", [
    ("كالشمس", "tsaʃʃms"),
    ("كالتا", "tsattaː"),
    ("وكالتا", "wkattaː"),
    ("كاتب", "tsaːtb"),
    ("كالقمر", "kalɡmr"),
    ("كَالتا", "kaltaː"),
    ("والشمس", "waʃʃms"),
    ("والقمر", "walɡmr"),
    ("فقالت", "fɡalt"),
    ("خالد", "xald"),
])
def test_shamali_keeps_kaf_affrication(word, expected):
    assert _t("ars-SA-x-shamali", word) == expected


@pytest.mark.parametrize("code", EGYPTIAN_LECTS)
@pytest.mark.parametrize("word,expected", sorted(EGYPTIAN.items()))
def test_egyptian_proclitic_article(code, word, expected):
    assert _t(code, word) == expected


@pytest.mark.parametrize("code", EGYPTIAN_LECTS)
@pytest.mark.parametrize("word", sorted(EGYPTIAN_CONTROLS))
def test_egyptian_controls_are_unchanged(code, word):
    assert _t(code, word) == EGYPTIAN_CONTROLS[word][code]


@pytest.mark.parametrize("word,expected", [
    ("والثالث", "wiθθilθ"),
    ("فبالثا", "fbiθθaː"),
    ("الثالث", "iθθilθ"),
])
def test_avl_keeps_its_own_theta(word, expected):
    assert _t("avl-EG", word) == expected


@pytest.mark.parametrize("word,expected", [
    ("والشمس", "wiʃʃms"),
    ("وبالشمس", "wbiʃʃms"),
    ("والتا", "witteː"),
    ("والنا", "winneː"),
    ("والصا", "wisˤsˤɑː"),
    ("والقمر", "wilʔmr"),
    ("اللي", "illiː"),
])
def test_apc_lb_proclitic_article(word, expected):
    assert _t("apc-LB", word) == expected


@pytest.mark.parametrize("word,expected", [
    ("والشمس", "wiʃʃms"),
    ("وبالشمس", "wbiʃʃms"),
    ("والتا", "wittaː"),
    ("الشمس", "iʃʃms"),
])
def test_afb_kw_proclitic_article(word, expected):
    assert _t("afb-KW", word) == expected
