"""French whole-word readings of common irregular words.

Expected IPA comes from the sources, never from the engine. Mapping to the spec
conventions: TLFi [g] is ɡ (U+0261), [ɑ̃] and [ə] are kept,
Martinon è and TLFi [pεi] are read as the [e] of an open syllable.
Sources: Martinon (1913) pp. 64 (femme), 148 (monsieur), 190 (pays); TLFi,
section Prononciation et orthographe of each entry.
A word exception fixes the listed word only. The inflected and derived forms
at the end of this file are not listed, and each is a strict xfail.
"""
import pytest

import orthography2ipa as o2i


@pytest.mark.parametrize("text, expected", [
    ("femme", "fam"),
    ("monsieur", "məsjø"),
    ("second", "səɡɔ̃"),
    ("seconde", "səɡɔ̃d"),
    ("secondement", "səɡɔ̃dmɑ̃"),
    ("pays", "pei"),
    ("oeil", "œj"),
    ("œil", "œj"),
    ("fils", "fis"),
    ("août", "u"),
    ("paon", "pɑ̃"),
    ("faon", "fɑ̃"),
    ("paonne", "pan"),
    ("paonneau", "pano"),
    ("faonne", "fan"),
    ("faonner", "fane"),
    ("faonneau", "fano"),
    # Plurals in silent ⟨s⟩ read like their singular (derived, no page).
    ("femmes", "fam"),
    ("seconds", "səɡɔ̃"),
    ("secondes", "səɡɔ̃d"),
    ("paons", "pɑ̃"),
    ("faons", "fɑ̃"),
    ("paonnes", "pan"),
    # Martinon (1913: 91): the final ⟨r⟩ of monsieur and messieurs is silent;
    # TLFi, monsieur, gives the prefix [me-].
    ("messieurs", "mesjø"),
])
def test_irregular_word_reading(text, expected):
    assert o2i.transcribe(text, "fr-FR") == expected


# Forms that no word exception covers. secondaire follows from second (TLFi,
# second, feminine [-ɔ̃:d]) with the suffix ⟨-aire⟩ [ɛʁ]; no page lists it, so
# that row is a derivation and not a citation. yeux is TLFi, œil, plural [jø];
# it is no entry, because the numeral liaison rules would lose six yeux
# [siz‿jø]. Both are tracked in TigreGotico/orthography2ipa#3000.
@pytest.mark.xfail(strict=True, reason="TigreGotico/orthography2ipa#3000: no entry")
@pytest.mark.parametrize("text, expected", [
    ("yeux", "jø"),
    ("secondaire", "səɡɔ̃dɛʁ"),
])
def test_forms_of_listed_words_are_not_covered(text, expected):
    assert o2i.transcribe(text, "fr-FR") == expected


# The lects read the fr-FR entries too, and an entry bypasses the rules of a
# lect. Each lect restates the entry with its own reading. The expected form is
# what the lect's rules give for a regular respelling that reads as the fr-FR
# entry does in fr-FR, so the lect keeps its own conventions.
RESPELLING = {
    "femme": "fame", "femmes": "fame", "monsieur": "mecieu",
    "messieurs": "messieu", "second": "segon", "seconds": "segon",
    "seconde": "segonde", "secondes": "segonde",
    "secondement": "segondmant", "pays": "péi", "oeil": "œil", "août": "ou",
    "paon": "pan", "paons": "pan", "faon": "fan", "faons": "fan",
    "paonne": "pane", "paonnes": "pane", "paonneau": "pano",
    "faonne": "fane", "faonner": "faner", "faonneau": "fano",
}
LECTS = ["fr-FR-x-midi", "fr-CA", "fr-BE", "fr-CH", "fr-CI"]


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word", sorted(RESPELLING))
def test_a_lect_reads_the_word_by_its_own_rules(lect, word):
    assert o2i.transcribe(word, lect) == o2i.transcribe(RESPELLING[word], lect)


@pytest.mark.parametrize("lect, text, expected", [
    ("fr-FR-x-midi", "femme", "famə"),
    ("fr-FR-x-midi", "second", "søɡɔŋ"),
    ("fr-FR-x-midi", "seconde", "søɡɔndə"),
    ("fr-FR-x-midi", "paon", "paŋ"),
    ("fr-FR-x-midi", "monsieur", "møsjø"),
    ("fr-CA", "seconde", "səɡɔ̃u̯d"),
    ("fr-CA", "paon", "pã"),
])
def test_lect_readings(lect, text, expected):
    assert o2i.transcribe(text, lect) == expected
