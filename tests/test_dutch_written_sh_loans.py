"""The written division keeps an English or Japanese ⟨sh⟩ in one syllable.

The INT pronunciation data prints the full stop before the ʃ: workshop /ˈʋʉrk.ʃɔp/,
cashewnoot /ˈkɛ.ʃuːʋ.noːt/, maharishi /maː.haː.ˈriː.ʃiː/.
"""
import pytest

from orthography2ipa.ir.cache import interpreter


@pytest.mark.parametrize("word, division", [
    ("workshop", "work-shop"), ("talkshow", "talk-show"), ("slaapshirt", "slaap-shirt"),
    ("damesshirt", "da-mes-shirt"), ("koffieshop", "kof-fie-shop"), ("cashewnoot", "ca-shew-noot"),
    ("maharishi", "ma-ha-ri-shi"), ("sushi", "su-shi"), ("geisha", "gei-sha"),
])
def test_a_loan_keeps_sh_in_one_syllable(word, division):
    assert "-".join(interpreter("nl-NL").syllables(word)) == division


@pytest.mark.parametrize("word, division", [
    ("huishouden", "huis-hou-den"), ("bondshotel", "bonds-ho-tel"), ("loshaken", "los-ha-ken"),
    ("mishandelen", "mis-han-de-len"), ("wijsheid", "wijs-heid"),
])
def test_a_dutch_compound_splits_between_s_and_h(word, division):
    assert "-".join(interpreter("nl-NL").syllables(word)) == division
