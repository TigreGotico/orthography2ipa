"""Dutch reads each accented letter of loans, names and emphasis."""
import pytest

from orthography2ipa import G2P, get
from orthography2ipa.inventory import phoneme_inventory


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


@pytest.mark.parametrize("code", ["nl-NL", "nl-BE", "nl-NL-x-polder", "nl-NL-x-limburg", "nl-NL-x-groninge"])
@pytest.mark.parametrize("accented, plain", [
    ("díe", "die"), ("híer", "hier"), ("dóet", "doet"), ("jóuw", "jouw"), ("zéer", "zeer"), ("dóor", "door"),
    ("úit", "uit"), ("béide", "beide"), ("áuto", "auto"), ("híj", "hij"), ("matinée", "matinee"),
    ("áanpakken", "aanpakken"), ("tóonbank", "toonbank"), ("áangaan", "aangaan")])
def test_one_accent_on_a_vowel_of_two_letters_changes_no_sound(code, accented, plain):
    g2p = G2P(code)
    assert g2p.transcribe(accented).replace("ˈ", "") == g2p.transcribe(plain).replace("ˈ", "")


# The segments of WikiPron: kaːnaːaːnit, aːaːrɔn, ɦytənkeːzə, oːlɑnt; naäper is na-aper.
@pytest.mark.parametrize("word, ipa", [
    ("Kanaäniet", "ˈkaːnaːaːnit"), ("Aäron", "ˈaːaːrɔn"), ("Åland", "ˈoulɑnt"), ("naäper", "ˈnaːaːpəɹ"), ("Käse", "ˈkeisə")])
def test_an_accented_letter_is_long_in_an_open_syllable(word, ipa):
    assert G2P("nl-NL").transcribe(word) == ipa


def test_two_syllables_stay_apart():
    assert G2P("nl-NL").transcribe("réunion").startswith("ˈrei")


@pytest.mark.parametrize("code", ["nl-NL", "nl-BE", "nl-NL-x-polder", "nl-NL-x-limburg", "nl-NL-x-groninge"])
def test_the_vowels_of_loans_are_in_the_inventory(code):
    assert {"œː", "ɒː"} <= set(phoneme_inventory(get(code)))
