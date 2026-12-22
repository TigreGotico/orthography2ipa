"""A ⟨ِي⟩ before an article key is kasra + consonantal yāʾ, not a long /iː/.

Inside a word the key ⟨ال⟩ is not the definite article, and the yāʾ before the
alif bears its own vowel (Wright I §3, p. 7; §6, p. 9). The expected values of
the first table are the readings that arbtok's ConsonantalGlideRescorer gave on
the spec before this change (issue #3296). The second table pins real article
words, which must not move.
"""
import importlib.util
from pathlib import Path

import pytest

import orthography2ipa as o
from orthography2ipa import PhonetokTokenizer, compile_allophone_rescorer, get

_SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "gen_glide_article_keys.py"
_spec = importlib.util.spec_from_file_location("gen_glide_article_keys", _SCRIPT)
keys_script = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(keys_script)

KASRA_YA = "ِي"
VOWEL_ONSETS = "aiueoɑə"

GLIDE = {
    "ar": {"كِيالَة": "ˈkijala", "غِيالَة": "ˈɣijala", "سِكِيالَة": "siˈkijala",
           "مَكِيالَة": "maˈkijala", "كِيالنَا": "kiˈjalnaː"},
    "arb": {"كِيالَة": "ˈkijala", "غِيالَة": "ˈɣijala", "سِكِيالَة": "siˈkijala"},
    "afb": {"كِيالَة": "ˈkijala", "غِيالَة": "ˈʁijala", "سِكِيالَة": "siˈkijala",
            "كِيوية": "kiˈjuːja"},
    "acm-IQ": {"كِيالَة": "ˈkijala", "غِيالَة": "ˈɣijala", "سِكِيالَة": "siˈtʃijala"},
    "ars-SA": {"كِيالَة": "ˈkijala"},
    "acx-OM": {"كِيالَة": "ˈkijala"},
    "aao": {"كِيالَة": "ˈkijala", "غِيالَة": "ˈɣijala", "كِيالنَا": "kiˈjalnaː"},
    "arz-EG": {"كِيالَة": "ˈkijila", "غِيالَة": "ˈɣijila"},
    "apc-LB": {"كِيالَة": "ˈkijile", "كِيالشَمْس": "kijilˈʃams"},
}

# real article words: the article key stays at the start of the word and
# after a proclitic
ARTICLE_WORDS = {
    "ar": {"الشمس": "ˈaʃʃms", "القمر": "ˈalqmr", "والشمس": "ˈwalʃms",
           "بالكتاب": "balkˈtaːb", "كالبيت": "ˈkalbjt", "وَٱلْقَمَرُ": "walˈqamaru"},
    "arb": {"الشمس": "ˈaʃʃms", "القمر": "ˈalqmr", "والشمس": "ˈwalʃms",
            "بالكتاب": "ˈbalktʔb", "كالبيت": "ˈkalbjt", "وَٱلْقَمَرُ": "walˈqamaru"},
    "afb": {"الشمس": "ˈaʃʃms", "القمر": "ˈalɡmr", "والشمس": "ˈwalʃms",
            "بالكتاب": "balkˈtaːb", "كالبيت": "kalˈbiːt", "وَٱلْقَمَرُ": "walˈɡamaru"},
    "acm-IQ": {"الشمس": "ˈaʃʃms", "القمر": "ˈalɡmr", "والشمس": "ˈwalʃms",
               "بالكتاب": "balkˈtaːb", "كالبيت": "ˈkalbjt", "وَٱلْقَمَرُ": "walˈɡamaru"},
}


def _cases(table):
    return [(lang, word, ipa) for lang, words in table.items() for word, ipa in words.items()]


@pytest.mark.parametrize("lang,word,ipa", _cases(ARTICLE_WORDS))
def test_article_words_keep_their_reading(lang, word, ipa):
    assert o.transcribe(word, lang) == ipa


@pytest.mark.parametrize("lang,word,ipa", _cases(GLIDE))
def test_glide_before_article_key(lang, word, ipa):
    assert o.transcribe(word, lang) == ipa


def _lects():
    out = []
    for code in o.available_codes():
        spec = get(code)
        keys = set(spec.graphemes) | set(spec.positional_graphemes or {})
        if KASRA_YA in keys and "ال" in keys:
            out.append(code)
    return out


def _first_reading(spec, key):
    cands = spec.graphemes.get(key) or spec.positional_graphemes[key]["default"]
    return cands[0]


@pytest.mark.parametrize("code", _lects())
def test_every_vowel_initial_key_makes_the_yaa_consonantal(code):
    """The kasra + yāʾ digraph reads /ij/ before every key whose first reading begins with a vowel."""
    spec = get(code)
    tokenizer = PhonetokTokenizer(spec)
    rescorer = compile_allophone_rescorer(spec.allophone_rules)
    wrong = []
    for key in sorted(set(spec.graphemes) | set(spec.positional_graphemes or {})):
        if key in ("و", "ي") or key[0] in "َُِّْ":
            continue
        reading = _first_reading(spec, key)
        if not reading or reading[0] not in VOWEL_ONSETS:
            continue
        for tail in ("", "ن"):
            slots = tokenizer.ipa_lattice("ك" + KASRA_YA + key + tail, rescorer=[rescorer])
            if slots[1].grapheme == KASRA_YA and slots[2].grapheme == key and slots[1].top.ipa != "ij":
                wrong.append((key, tail, slots[1].top.ipa))
    assert wrong == []


def test_the_rule_list_is_the_computed_list():
    rule = next(r for r in get("arb").allophone_rules if r.id == keys_script.RULE_ID)
    assert list(rule.followed_by_grapheme) == keys_script.article_keys()
