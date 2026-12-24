"""The written syllables of Dutch words with the letters ⟨sh⟩."""
import pytest

from orthography2ipa.ir.cache import interpreter


@pytest.mark.parametrize("word, syllables", [
    ("huishouden", "huis-hou-den"),
    ("bondshotel", "bonds-ho-tel"),
    ("loshaken", "los-ha-ken"),
])
def test_a_compound_splits_between_s_and_h(word, syllables):
    assert "-".join(interpreter("nl-NL").syllables(word)) == syllables


@pytest.mark.xfail(strict=True, reason="#3398: the splitter reads the sh of a loanword as two letters")
@pytest.mark.parametrize("word, syllables", [
    ("workshop", "work-shop"),
    ("slaapshirt", "slaap-shirt"),
    ("talkshow", "talk-show"),
    ("damesshirt", "da-mes-shirt"),
])
def test_a_loanword_keeps_sh_in_one_syllable(word, syllables):
    assert "-".join(interpreter("nl-NL").syllables(word)) == syllables
