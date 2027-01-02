"""Cairene definite article: /il-/, also before a guttural, and l- after a vowel.

Willmore (1905): "il 'arab the Arabs", "il hamdu li llah".
Abdel-Massih et al. (1979), vol. 3, "Definite article: form": "In EA, the definite article is /il-/".
"""
import json
from pathlib import Path

import pytest

import orthography2ipa as o2i


@pytest.mark.parametrize("text, ipa", [
    ("الْعَرَبِيَّة", "ilʕaraˈbijja"),
    ("الْحَمْد", "ilˈħamd"),
    ("الْبِيت", "ilˈbiːt"),
    ("السَّاعَة", "isˈsaːʕa"),
    ("عَن الْعَرَبِيَّة", "ˈʕan ilʕaraˈbijja"),
    ("فِي الْبِيت", "fiː lˈbiːt"),
    ("فِي السَّاعَة", "fiː sˈsaːʕa"),
    ("يَا الرَّاجِل", "jaː rˈraːɡil"),
    ("فِي اللَّيْل", "fiː lˈleːl"),
])
def test_the_cairene_article(text, ipa):
    assert o2i.transcribe(text, "arz-EG") == ipa


@pytest.mark.parametrize("text", ["اللَّه", "اللّٰه", "الله"])
def test_the_name_of_god_keeps_a(text):
    # Willmore (1905) writes Allah 99 times and never Illah.
    assert o2i.transcribe(text, "arz-EG") == "alˈlaːh"


@pytest.mark.parametrize("rule_id", ["AR_SUN_ARTICLE", "AR_SUN_ARTICLE_EMPHATIC"])
def test_the_article_rules_cite_abdel_massih_p83(rule_id):
    spec = json.loads((Path(o2i.__file__).parent / "data" / "arz-EG.json").read_text(encoding="utf-8"))
    rule = next(r for r in spec["allophone_rules"] if r["id"] == rule_id)
    assert rule["source_id"] == "abdelmassih1979"
    assert rule["citation_status"] == "cited"
    assert rule["locator"].startswith("p. 83")
    assert any(s["id"] == "abdelmassih1979" for s in spec["sources"])
