"""Dutch reads each accented letter of loans, names and emphasis."""
import pytest

from orthography2ipa import G2P


# The segments of WikiPron (nld_latn_broad), and of INT for the plain spelling of the emphatic words.
@pytest.mark.parametrize("word, ipa", [
    ("façade", "faːˈsaːdə"), ("piñata", "ˈpinjaːtaː"), ("Nijlân", "ˈnɛilɑn"), ("Kanaän", "ˈkaːnaːɑn"),
    ("Wielenpôlle", "ˈʋiləpɔlə"), ("knäckebrood", "ˈknɛkəbrout"),
    ("wàt", "ˈʋɑt"), ("dàn", "ˈdɑn"), ("òf", "ˈɔf"), ("nù", "ˈny"), ("ìk", "ˈɪk"), ("zò", "ˈzou")])
def test_an_accented_letter_has_a_sound(word, ipa):
    assert G2P("nl-NL").transcribe(word) == ipa


@pytest.mark.parametrize("letter", "àâãäåçìîñòôøùû")
@pytest.mark.parametrize("code", ["nl-NL", "nl-BE", "nl-NL-x-polder", "nl-NL-x-limburg"])
def test_no_accented_letter_is_lost(code, letter):
    g2p = G2P(code)
    assert len(g2p.transcribe(f"p{letter}t")) > len(g2p.transcribe("pt"))
