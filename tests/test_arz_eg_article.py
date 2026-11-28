"""Cairene definite article: /il-/, also before a guttural, and l- after a vowel.

Willmore (1905): "il 'arab the Arabs", "il hamdu li llah".
Abdel-Massih et al. (1979), vol. 3, "Definite article: form": "In EA, the definite article is /il-/".
"""
import pytest

import orthography2ipa as o2i


@pytest.mark.parametrize("text, ipa", [
    ("الْعَرَبِيَّة", "ilʕaraˈbijja"),
    ("الْحَمْد", "ilˈħamd"),
    ("الْبِيت", "ilˈbiːt"),
    ("السَّاعَة", "isˈsaːʕa"),
    ("عَن الْعَرَبِيَّة", "ˈʕan ilʕaraˈbijja"),
    ("فِي الْبِيت", "fiː lˈbiːt"),
])
def test_the_cairene_article(text, ipa):
    assert o2i.transcribe(text, "arz-EG") == ipa
