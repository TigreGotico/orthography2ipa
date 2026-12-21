"""Mirandese function words with no stress of their own.

The sources of each word are in the stress notes of ``data/mwl.json``.
"""
import pytest

from orthography2ipa import G2P

LECTS = ("mwl", "mwl-x-sendim", "mwl-x-ifanes")

# Words that stress.cliticless_words lists: no stress mark.
UNSTRESSED = {
    "pa": "pɐ",
    "pra": "pɾɐ",
    "zde": "z̻ðɨ",
    "çque": "s̻kɨ",
    "les": "lɨs̺",
    "mui": "muj",
    "ou": "ow",
    "porque": "puɾkɨ",
}

# The forms at a pause are stressed by the ending rule, with no entry.
PAUSAL = {
    "quei": "ˈkej",
    "porquei": "puɾˈkej",
}


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word,ipa", sorted({**UNSTRESSED, **PAUSAL}.items()))
def test_word_alone(lect, word, ipa):
    assert G2P(lect).transcribe(word) == ipa


def test_mui_before_adjective():
    out = G2P("mwl").transcribe("Este pan mirandés stá mui buôno.")
    assert out == "ˈes̺tɨ ˈpɐ̃ miɾɐ̃ˈdɛs̺ ˈs̺ta muj ˈβwonu"


def test_porque_in_proclisis_porquei_at_pause():
    # Leite de Vasconcellos 1900, vol. I, p. 454: "porque nũ t' hei-de bér? Porquei?"
    out = G2P("mwl").transcribe("porque nun te hei de ber? Porquei?")
    words = out.split()
    assert words[0] == "puɾkɨ"
    assert words[-1] == "puɾˈkej"
