"""Italian ⟨mezzora⟩ and its elided spelling ⟨mezz'ora⟩ have a voiced ⟨zz⟩.

The sources are in the note of the it-IT rule IT_Z_VOICED_WORD.
"""
import pytest

from orthography2ipa import G2P, inventory

MEZZORA = ["mezzora", "mezz'ora", "mezz\u2019ora"]


@pytest.mark.xfail(strict=True, reason="orthography2ipa#3344")
@pytest.mark.parametrize("word", MEZZORA)
def test_mezzora_has_close_e_and_voiced_zz(word):
    assert G2P("it-IT").transcribe_word(word) == "meˈdːzora"


@pytest.mark.xfail(strict=True, reason="orthography2ipa#3344")
def test_elided_mezzora_in_a_sentence():
    assert G2P("it-IT").transcribe("una mezz'ora fa") == "ˈuna meˈdːzora ˈfa"


@pytest.mark.parametrize("word, ipa", [("mezzo", "ˈmɛdːzo"), ("mezza", "ˈmɛdːza")])
def test_full_mezzo_and_mezza_keep_open_e_and_voiced_zz(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


def test_mezzora_readings_are_in_the_token_inventory():
    g = G2P("it-IT")
    phones = inventory.phoneme_inventory(g.spec)
    for word in MEZZORA + ["mezzo", "mezza"]:
        tokens = inventory.tokenize(g.transcribe_word(word), g.spec)
        assert tokens and set(tokens) <= phones, (word, tokens)


# A token-final apostrophe is outside the word_internal_apostrophe contract,
# so the standalone elided token is not a clitic of a host and the word rule
# does not reach it.
@pytest.mark.xfail(strict=True, reason="orthography2ipa#3345")
@pytest.mark.parametrize("apostrophe", ["'", "\u2019"])
def test_standalone_elided_mezz_has_voiced_zz(apostrophe):
    reading = G2P("it-IT").transcribe_word(f"mezz{apostrophe}")
    assert "dːz" in reading and "tːs" not in reading
