"""A word method reads a capital letter as transcribe() reads it."""
import pytest

from orthography2ipa import G2P


@pytest.mark.parametrize("lang, word, expected", [
    ("pt-PT", "África", "ˈafɾikɐ"),
    ("pt-PT", "ÁFRICA", "ˈafɾikɐ"),
    ("es-ES", "Ángel", "ˈaŋxel"),
    ("it-IT", "È", "ˈɛ"),
])
def test_an_accent_on_a_capital_letter_marks_the_stress(lang, word, expected):
    g2p = G2P(lang)
    assert g2p.transcribe_word(word) == g2p.transcribe(word) == expected
    assert g2p.transcribe_word(word) == g2p.transcribe_word(word.lower())
