"""Gulf Arabic bare article before a sun letter: the lām assimilates.

Qafisheh (1970) p. 7: "The l of the article is assimilated to dental and front
palatal consonants" ('as-salaam), and after a consonant the vowel is i (is-salaam).
Feghali (2008) §2.7.3 p. 64: the article is "totally assimilated" to the sun letters.
"""
import pytest

import orthography2ipa as o2i

LECTS = ("afb", "afb-AE", "afb-BH", "afb-KW", "afb-QA",
         "afb-SA-x-dawasir", "afb-SA-x-sharqiya", "abv-BH")
SUN_LETTERS = "تثدذرزسشنصضطظ"

# Same value in all eight lects; the Dawasir رجل differs (ج is [j]).
WORDS = {
    "الشمس": "ˈiʃʃms",
    "التمر": "ˈittmr",
    "الدار": "idˈdaːr",
    "النور": "inˈnuːr",
    "السلام": "issˈlaːm",
    "الرجل": "ˈirrdʒl",
}
DAWASIR_OVERRIDE = {"الرجل": "ˈirrjl"}


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word, ipa", WORDS.items())
def test_sun_letter_word_takes_i_and_doubles(lect, word, ipa):
    if lect == "afb-SA-x-dawasir":
        ipa = DAWASIR_OVERRIDE.get(word, ipa)
    assert o2i.transcribe(word, lect) == ipa


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("letter", SUN_LETTERS)
def test_each_sun_letter_is_doubled_after_i(lect, letter):
    value = o2i.transcribe(letter, lect).lstrip("ˈ")
    assert o2i.transcribe("ال" + letter, lect).replace("ˈ", "") == "i" + value + value


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word", ["القمر", "الباب", "الكتاب"])
def test_moon_letter_keeps_il(lect, word):
    assert o2i.transcribe(word, lect).replace("ˈ", "").startswith("il")


@pytest.mark.parametrize("lect", LECTS)
def test_vocalized_word_is_not_touched(lect):
    assert o2i.transcribe("الشَّمْس", lect) == "aʃˈʃams"
    assert o2i.transcribe("الشَمس", lect) == "ilˈʃams"


def test_msa_is_unchanged():
    assert o2i.transcribe("الشمس", "ar") == "ˈaʃʃms"
