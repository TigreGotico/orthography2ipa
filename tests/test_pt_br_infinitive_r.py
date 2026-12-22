"""The word-final tap of a Brazilian Portuguese infinitive stays.

The spec writes the careful register. Barbosa & Albano (2004) print the tap in
their citation forms (pagar [paˈɡaɾ], p. 227; acabar [akaˈbaɾ], p. 228; ganhar
[ɡɐ̃ˈɲaɾ], p. 229) and in the read passage (soprar com, p. 231). The drop of
casual speech ("In infinitives, however, this sound usually drops word-finally
except if followed by a vowel", pp. 228-229) is not in the spec.

Expected forms combine the tap with the other values of the same source: the
oral vowels [a e i o] in the stressed syllable, the coda tap inside the word
and /t/ affricated before [i] (p. 228).
"""
import json
from pathlib import Path

import pytest

import orthography2ipa
from orthography2ipa import G2P, transcribe

DATA = Path(orthography2ipa.__file__).parent / "data"
DROP_RULE_IDS = ("BR_FINAL_R_NONVERB", "BR_INFINITIVE_R_DROP", "BR_INFINITIVE_R_DROP_POR")


@pytest.mark.parametrize("word,expected", [
    ("falar", "faˈlaɾ"),
    ("pagar", "paˈɡaɾ"),
    ("acabar", "akaˈbaɾ"),
    ("ganhar", "ɡɐ̃ˈɲaɾ"),
    ("comer", "koˈmeɾ"),
    ("partir", "paɾˈt͡ʃiɾ"),
    ("sair", "saˈiɾ"),
    ("ser", "ˈseɾ"),
    ("ter", "ˈteɾ"),
    ("pôr", "ˈpoɾ"),
    ("compor", "kõˈpoɾ"),
    ("fizer", "fiˈzeɾ"),
    ("for", "ˈfoɾ"),
    ("Falar", "faˈlaɾ"),
])
def test_infinitive_and_future_subjunctive_keep_the_tap(word, expected):
    assert transcribe(word, "pt-BR") == expected


@pytest.mark.parametrize("text,expected", [
    ("falar alto", "faˈlaɾ ˈawtu"),
    ("Vou abrir um protocolo.", "ˈvow aˈbɾiɾ ˈũ pɾotoˈkolu"),
    ("Quero comer agora.", "ˈkeɾu koˈmeɾ aˈɡoɾɐ"),
    ("vai ficar bem", "ˈvaj fiˈkaɾ ˈbẽj̃"),
    ("pôr a mesa", "ˈpoɾ ɐ ˈmezɐ"),
])
def test_the_tap_stays_before_a_vowel_a_consonant_and_a_pause(text, expected):
    assert G2P("pt-BR").transcribe(text) == expected


@pytest.mark.parametrize("word,expected", [
    ("mar", "ˈmaɾ"),
    ("lugar", "luˈɡaɾ"),
    ("mulher", "muˈʎeɾ"),
    ("amor", "aˈmoɾ"),
    ("quer", "ˈkeɾ"),
    ("açúcar", "aˈsukaɾ"),
    ("revólver", "ʁeˈvɔwveɾ"),
])
def test_a_non_verb_keeps_the_tap(word, expected):
    assert transcribe(word, "pt-BR") == expected


@pytest.mark.parametrize("code", ["pt-BR-x-sp", "pt-BR-x-sul", "pt-BR-x-pr", "pt-BR-x-floripa", "pt-UY"])
def test_children_with_the_tap_keep_it_in_an_infinitive(code):
    assert transcribe("falar", code) == "faˈlaɾ"
    assert transcribe("mar", code) == "ˈmaɾ"


@pytest.mark.parametrize("code,falar,mar", [
    ("pt-BR-x-rj", "faˈlah", "ˈmah"),
    ("pt-BR-x-fluminen", "faˈlah", "ˈmah"),
    ("pt-BR-x-mg", "faˈlah", "ˈmah"),
    ("pt-BR-x-caipira", "faˈlaɻ", "ˈmaɻ"),
    ("pt-BR-x-bahia", "faˈla", "ˈma"),
    ("pt-BR-x-recife", "faˈla", "ˈma"),
])
def test_children_with_their_own_final_r_keep_their_value(code, falar, mar):
    assert transcribe("falar", code) == falar
    assert transcribe("mar", code) == mar


@pytest.mark.parametrize("code", ["pt-BR", "pt-BR-x-rj", "pt-BR-x-fluminen", "pt-UY"])
def test_no_spec_names_the_drop_rules(code):
    spec = json.loads((DATA / f"{code}.json").read_text(encoding="utf-8"))
    ids = {r["id"] for r in spec.get("allophone_rules", [])}
    assert not ids & set(DROP_RULE_IDS)
