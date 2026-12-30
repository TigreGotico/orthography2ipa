"""Dutch acute stress marks keep the vowel and mark the stressed syllable."""
import warnings

import pytest

from orthography2ipa import G2P, get
from orthography2ipa.stress import detect_stress


@pytest.mark.parametrize("accented,plain", [
    ("dát", "dat"),
    ("nóg", "nog"),
    ("vóór", "voor"),
    ("máát", "maat"),
    ("móói", "mooi"),
    ("góéd", "goed"),
    ("váder", "vader"),
    ("zómer", "zomer"),
])
def test_an_acute_stress_mark_keeps_the_base_reading(accented, plain):
    g2p = G2P("nl-NL")
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        # A function word has no mark, and its accented form has one: dát.
        assert g2p.transcribe(accented) == "ˈ" + g2p.transcribe(plain).lstrip("ˈ")
    assert not [w for w in caught if "UnmappedGraphemeWarning" in str(w.message)]


def test_an_acute_stress_mark_selects_the_stressed_syllable():
    stress = get("nl-NL").stress
    assert detect_stress("voorkómen", stress, lang="nl-NL") == 1
    assert detect_stress("vóórkomen", stress, lang="nl-NL") == 0


# Taalunie (2016), Technische Handleiding, section 12.2, p. 119: on a vowel
# written with more than one letter the mark goes on the first two letters,
# "al is dat bij de ij technisch zelden mogelijk": écht, één, góéd, sáái, wíjk.
@pytest.mark.parametrize("accented,plain", [
    ("wíjk", "wijk"),
    ("kúnnen", "kunnen"),
    ("lí", "li"),
    ("díé", "die"),
    ("dúúr", "duur"),
    ("néús", "neus"),
    ("kléín", "klein"),
    ("áúto", "auto"),
    ("hóút", "hout"),
    ("húís", "huis"),
    ("níéuw", "nieuw"),
    ("tróúw", "trouw"),
])
def test_a_mark_on_i_u_or_a_two_letter_vowel_keeps_the_base_reading(accented, plain):
    g2p = G2P("nl-NL")
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        # A function word has no mark, and its accented form has one: dát.
        assert g2p.transcribe(accented) == "ˈ" + g2p.transcribe(plain).lstrip("ˈ")
    assert not [w for w in caught if "UnmappedGraphemeWarning" in str(w.message)]


def test_een_reads_as_the_article_and_een_with_marks_as_the_numeral():
    """ipadict nl gives een as /ən/ (article) and /eːn/ (numeral, één)."""
    g2p = G2P("nl-NL")
    assert g2p.transcribe("een") == "ən"
    assert g2p.transcribe("één") == "ˈein"


def test_a_mark_on_i_or_u_selects_the_stressed_syllable():
    stress = get("nl-NL").stress
    assert detect_stress("uitkíjken", stress, lang="nl-NL") == 1
    assert detect_stress("úítkijken", stress, lang="nl-NL") == 0


@pytest.mark.parametrize("accented,plain", [
    ("níéuwe", "nieuwe"),
    ("kíéuwen", "kieuwen"),
    ("ééuwen", "eeuwen"),
    ("lééuwen", "leeuwen"),
    ("rúwe", "ruwe"),
    ("dúwen", "duwen"),
])
def test_a_marked_w_group_before_a_vowel_keeps_the_base_reading(accented, plain):
    g2p = G2P("nl-NL")
    assert g2p.transcribe(accented) == g2p.transcribe(plain)
