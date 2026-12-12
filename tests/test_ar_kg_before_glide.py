"""A /k/ or /ɡ/ before kasra + yāʾ + vowel keeps its stop.

Velar affrication is lexical and optional. A velar stop also stands next to a
front vowel (Alrashed 2025, p. 24: [mɪskiːn], [sɪliːɡ]), so adjacency to a front
vowel does not decide the reading. No source names the context where the yāʾ
after the kasra is a consonant (كِيا /kija/), so the lects with an affrication
rule keep the stop there and affricate where the yāʾ is long (كِيس, كِيف).
The expected values of the first table equal the reading that arbtok's
ConsonantalGlideRescorer gives on the spec without this change (issue #3252).
"""
import importlib.util
from pathlib import Path

import pytest

import orthography2ipa as o

_SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "gen_kg_glide_guards.py"
_spec = importlib.util.spec_from_file_location("gen_kg_glide_guards", _SCRIPT)
guards = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(guards)

# word: kasra + yāʾ + vowel letter, or the same after a front vowel
STOP_KEPT = {
    "afb": {
        "كِيا": "ˈkijaː",
        "قِيا": "ˈɡijaː",
        "گِيا": "ˈɡijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
        "سِكِيا": "ˈsikijaː",
        "سِقِيا": "ˈsiɡijaː",
    },
    "afb-AE": {
        "كِيا": "ˈkijaː",
        "قِيا": "ˈɡijaː",
        "گِيا": "ˈɡijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
        "سِكِيا": "ˈsikijaː",
        "سِقِيا": "ˈsiɡijaː",
    },
    "afb-BH": {
        "كِيا": "ˈkijaː",
        "قِيا": "ˈɡijaː",
        "گِيا": "ˈɡijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
        "سِكِيا": "ˈsikijaː",
        "سِقِيا": "ˈsiɡijaː",
    },
    "afb-KW": {
        "كِيا": "ˈkijaː",
        "قِيا": "ˈɡijaː",
        "گِيا": "ˈɡijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
        "سِكِيا": "ˈsikijaː",
        "سِقِيا": "ˈsiɡijaː",
    },
    "afb-QA": {
        "كِيا": "ˈkijaː",
        "قِيا": "ˈɡijaː",
        "گِيا": "ˈɡijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
        "سِكِيا": "ˈsikijaː",
        "سِقِيا": "ˈsiɡijaː",
    },
    "afb-SA-x-dawasir": {
        "كِيا": "ˈkijaː",
        "قِيا": "ˈɡijaː",
        "گِيا": "ˈɡijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
        "سِكِيا": "ˈsikijaː",
        "سِقِيا": "ˈsiɡijaː",
    },
    "afb-SA-x-sharqiya": {
        "كِيا": "ˈkijaː",
        "قِيا": "ˈɡijaː",
        "گِيا": "ˈɡijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
        "سِكِيا": "ˈsikijaː",
        "سِقِيا": "ˈsiɡijaː",
    },
    "acm-IQ": {
        "كِيا": "ˈkijaː",
        "قِيا": "ˈɡijaː",
        "گِيا": "ˈɡijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
    },
    "acx-OM": {
        "كِيا": "ˈkijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
        "سِكِيا": "ˈsikijaː",
    },
    "adf-OM": {
        "كِيا": "ˈkijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
        "سِكِيا": "ˈsikijaː",
    },
    "ssh": {
        "كِيا": "ˈkijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
        "سِكِيا": "ˈsikijaː",
    },
    "ars-SA": {
        "كِيا": "ˈkijaː",
        "قِيا": "ˈɡijaː",
        "گِيا": "ˈɡijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
        "سِكِيا": "ˈsikijaː",
    },
    "ars-SA-x-qassim": {
        "كِيا": "ˈkijaː",
        "قِيا": "ˈɡijaː",
        "گِيا": "ˈɡijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
        "سِكِيا": "ˈsikijaː",
    },
    "ars-SA-x-shamali": {
        "كِيا": "ˈkijaː",
        "قِيا": "ˈɡijaː",
        "گِيا": "ˈɡijaː",
        "كِيُو": "ˈkijuː",
        "كِيى": "ˈkijaː",
        "كِيِي": "ˈkijiː",
        "سِكِيا": "ˈsikijaː",
    },
    "abv-BH": {
        "قِيا": "ˈkijaː",
        "گِيا": "ˈɡijaː",
        "سِقِيا": "ˈsikijaː",
    },
}

# Affrication stays where the yāʾ is long, before a consonant or a hamza, in a
# word with a written fatḥa on the yāʾ, and after a front vowel in the lects
# whose rule names a preceding vowel.
AFFRICATION_STAYS = {
    "afb": {
        "كِيس": "ˈtʃiːs",
        "كِيف": "ˈtʃiːf",
        "كِتاب": "tʃiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈdʒiːs",
        "قِيء": "ˈdʒiːʔ",
    },
    "afb-AE": {
        "كِيس": "ˈtʃiːs",
        "كِيف": "ˈtʃiːf",
        "كِتاب": "tʃiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈdʒiːs",
        "قِيء": "ˈdʒiːʔ",
    },
    "afb-BH": {
        "كِيس": "ˈtʃiːs",
        "كِيف": "ˈtʃiːf",
        "كِتاب": "tʃiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈdʒiːs",
        "قِيء": "ˈdʒiːʔ",
    },
    "afb-KW": {
        "كِيس": "ˈtʃiːs",
        "كِيف": "ˈtʃiːf",
        "كِتاب": "tʃiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈdʒiːs",
        "قِيء": "ˈdʒiːʔ",
    },
    "afb-QA": {
        "كِيس": "ˈtʃiːs",
        "كِيف": "ˈtʃiːf",
        "كِتاب": "tʃiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈdʒiːs",
        "قِيء": "ˈdʒiːʔ",
    },
    "afb-SA-x-dawasir": {
        "كِيس": "ˈtʃiːs",
        "كِيف": "ˈtʃiːf",
        "كِتاب": "tʃiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈdʒiːs",
        "قِيء": "ˈdʒiːʔ",
    },
    "afb-SA-x-sharqiya": {
        "كِيس": "ˈtʃiːs",
        "كِيف": "ˈtʃiːf",
        "كِتاب": "tʃiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈdʒiːs",
        "قِيء": "ˈdʒiːʔ",
    },
    "acm-IQ": {
        "كِيس": "ˈtʃiːs",
        "كِيف": "ˈtʃiːf",
        "كِتاب": "tʃiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈdʒiːs",
        "قِيء": "ˈdʒiːʔ",
    },
    "acx-OM": {
        "كِيس": "ˈtʃiːs",
        "كِيف": "ˈtʃiːf",
        "كِتاب": "tʃiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈqiːs",
        "قِيء": "ˈqiːʔ",
    },
    "adf-OM": {
        "كِيس": "ˈtʃiːs",
        "كِيف": "ˈtʃiːf",
        "كِتاب": "tʃiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈqiːs",
        "قِيء": "ˈqiːʔ",
    },
    "ssh": {
        "كِيس": "ˈtʃiːs",
        "كِيف": "ˈtʃiːf",
        "كِتاب": "tʃiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈqiːs",
        "قِيء": "ˈqiːʔ",
    },
    "ars-SA": {
        "كِيس": "ˈtsiːs",
        "كِيف": "ˈtsiːf",
        "كِتاب": "tsiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈdziːs",
        "قِيء": "ˈdziːʔ",
    },
    "ars-SA-x-qassim": {
        "كِيس": "ˈtsiːs",
        "كِيف": "ˈtsiːf",
        "كِتاب": "tsiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈdziːs",
        "قِيء": "ˈdziːʔ",
    },
    "ars-SA-x-shamali": {
        "كِيس": "ˈtsiːs",
        "كِيف": "ˈtsiːf",
        "كِتاب": "tsiˈtaːb",
        "كِيَان": "kiˈjaːn",
        "قِيس": "ˈdziːs",
        "قِيء": "ˈdziːʔ",
    },
    "abv-BH": {
        "كِيس": "ˈtʃiːs",
        "كِيف": "ˈtʃiːf",
        "كِتاب": "tʃiˈtaːb",
        "كِيَان": "tʃiˈjaːn",
        "قِيس": "ˈtʃiːs",
        "قِيء": "ˈtʃiːʔ",
    },
}


@pytest.mark.parametrize(
    "lect,word",
    [(lect, word) for lect, words in STOP_KEPT.items() for word in words])
def test_stop_kept_before_consonantal_yaa(lect, word):
    assert o.transcribe(word, lect) == STOP_KEPT[lect][word]


@pytest.mark.parametrize(
    "lect,word",
    [(lect, word) for lect, words in AFFRICATION_STAYS.items() for word in words])
def test_affrication_stays_elsewhere(lect, word):
    assert o.transcribe(word, lect) == AFFRICATION_STAYS[lect][word]


@pytest.mark.parametrize("lect", sorted(STOP_KEPT))
def test_the_letter_list_of_each_rule_is_the_computed_one(lect):
    """The list is the set of letters that make the spec read the yāʾ as /j/."""
    rules = [r for r in o.get(lect).allophone_rules
             if r.id.endswith("_STOP_BEFORE_GLIDE")]
    assert rules
    computed = set(guards.glide_keys(lect))
    for rule in rules:
        assert set(rule.followed_by_grapheme_2) == computed, rule.id


def test_the_article_keys_stay_out():
    """Before the article the spec reads a long vowel, not the glide (كِيالَة)."""
    rule = next(r for r in o.get("afb").allophone_rules
                if r.id == "GULF_K_STOP_BEFORE_GLIDE")
    assert "ال" not in rule.followed_by_grapheme_2
    assert o.transcribe("كِيالَة", "afb") == "ˈtʃiːala"
