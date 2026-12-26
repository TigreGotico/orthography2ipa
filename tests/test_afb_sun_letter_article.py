"""Gulf Arabic bare article before a sun letter: the lām assimilates.

The article vowel is a with no word before it (Qafisheh 1970 p. 7: 'as-salaam)
and i in Kuwaiti (Yassin 1975 §1.4.6.2 p. 31: ʔil). An emphatic letter backs a to ɑ.

Qafisheh (1970) p. 7: "The l of the article is assimilated to dental and front
palatal consonants" ('as-salaam), and after a consonant the vowel is i (is-salaam).
Feghali (2008) §2.7.3 p. 64: the article is "totally assimilated" to the sun letters.
"""
import pytest

import orthography2ipa as o2i

LECTS = ("afb", "afb-AE", "afb-BH", "afb-KW", "afb-QA",
         "afb-SA-x-dawasir", "afb-SA-x-sharqiya", "abv-BH")
SUN_LETTERS = "تثدذرزسشنصضطظ"

EMPHATIC = "صضطظ"


def _vowel(lect, letter=""):
    if lect == "afb-KW":
        return "i"
    return "ɑ" if letter and letter in EMPHATIC else "a"


# The article vowel is written V; the Dawasir رجل differs (ج is [j]).
WORDS = {
    "الشمس": "ˈVʃʃms",
    "التمر": "ˈVttmr",
    "الدار": "Vdˈdaːr",
    "النور": "Vnˈnuːr",
    "السلام": "Vssˈlaːm",
    "الرجل": "ˈVrrdʒl",
}
DAWASIR_OVERRIDE = {"الرجل": "ˈVrrjl"}


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word, ipa", WORDS.items())
def test_sun_letter_word_takes_the_article_vowel_and_doubles(lect, word, ipa):
    if lect == "afb-SA-x-dawasir":
        ipa = DAWASIR_OVERRIDE.get(word, ipa)
    ipa = ipa.replace("V", _vowel(lect))
    assert o2i.transcribe(word, lect) == ipa


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("letter", SUN_LETTERS)
def test_each_sun_letter_is_doubled_after_the_article_vowel(lect, letter):
    value = o2i.transcribe(letter, lect).lstrip("ˈ")
    assert o2i.transcribe("ال" + letter, lect).replace("ˈ", "") == _vowel(lect, letter) + value + value


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word", ["القمر", "الباب", "الكتاب"])
def test_moon_letter_keeps_the_lam(lect, word):
    assert o2i.transcribe(word, lect).replace("ˈ", "").startswith(_vowel(lect) + "l")


@pytest.mark.parametrize("lect", LECTS)
def test_vocalized_word_is_not_touched(lect):
    assert o2i.transcribe("الشَّمْس", lect) == "aʃˈʃams"
    assert o2i.transcribe("الشَمس", lect) == _vowel(lect) + "lˈʃams"


def test_msa_is_unchanged():
    assert o2i.transcribe("الشمس", "ar") == "ˈaʃʃms"
