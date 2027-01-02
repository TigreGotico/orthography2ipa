"""G2P.stress_ipa marks the stress of an IPA word from the IPA alone."""
import pytest

from orthography2ipa import G2P


@pytest.mark.parametrize("ipa, expected", [
    ("kitaːb", "kiˈtaːb"),      # superheavy final syllable
    ("mudarris", "muˈdarris"),  # heavy penult
    ("madrasa", "ˈmadrasa"),    # antepenult
    ("saːliq", "ˈsaːliq"),      # the length mark stays on its vowel
    ("qalam", "ˈqalam"),
])
def test_arabic_stress_follows_syllable_weight(ipa, expected):
    assert G2P("ar").stress_ipa(ipa) == expected


def test_a_spec_without_weight_takes_its_default_position():
    assert G2P("es").stress_ipa("kasa") == "ˈkasa"


@pytest.mark.parametrize("ipa", ["", ".", "ktb", "kiˈtaːb"])
def test_no_vowel_or_a_marked_word_returns_unchanged(ipa):
    assert G2P("ar").stress_ipa(ipa) == ipa


def test_a_spec_without_stress_rules_returns_the_ipa():
    assert G2P("acy").stress_ipa("kitaːb") == "kitaːb"


def test_apply_stress_does_not_silence_an_explicit_call():
    assert G2P("ar", apply_stress=False).stress_ipa("kitaːb") == "kiˈtaːb"
