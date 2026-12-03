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
])
def test_irregular_word_reading(text, expected):
    assert o2i.transcribe(text, "fr-FR") == expected


# Forms that no word exception covers. Each expected value follows from a
# cited simplex and a cited rule: femmes from femme (TLFi, femme [fam]) with
# the silent plural ⟨s⟩; messieurs from monsieur, where Martinon (1913, p. 91)
# makes the final ⟨r⟩ of ⟨-eur⟩ silent in monsieur and messieurs and TLFi
# (monsieur) gives the plural prefix [me-]; secondaire from second (TLFi,
# second, feminine [-ɔ̃:d]) with the suffix ⟨-aire⟩ [ɛʁ]. No page lists
# secondaire, so that row is a derivation and not a citation. yeux is TLFi,
# œil, plural [jø]; it is no entry, because the numeral liaison rules would
# lose six yeux [siz‿jø].
@pytest.mark.xfail(strict=True, reason="TigreGotico/orthography2ipa#3000: form of a listed word, no entry")
@pytest.mark.parametrize("text, expected", [
    ("femmes", "fam"),
    ("yeux", "jø"),
    ("messieurs", "mesjø"),
    ("secondaire", "səɡɔ̃dɛʁ"),
])
def test_forms_of_listed_words_are_not_covered(text, expected):
    assert o2i.transcribe(text, "fr-FR") == expected
