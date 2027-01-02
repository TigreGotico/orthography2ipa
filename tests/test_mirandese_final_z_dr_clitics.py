"""Mirandese final ⟨z⟩, stops before ⟨r⟩ after a vowel, and proclitics.

Final ⟨z⟩: Convenção Ortográfica (1999) PDF p. 17 says ⟨z⟩ is not used at the
end of a word; PDF p. 13 gives the final predorsal sibilant [s], voiced before
a voiced consonant of the next word (paç de la tiêrra, [z]).
Stops before ⟨r⟩: Leite de Vasconcellos (1900, vol. I, pp. 187, 188, 192) and the
Convenção (PDF pp. 13-14) list where the stops b d g occur; after an oral vowel
and before ⟨r⟩ none of the lists names the stop, so the spirant follows.
Clitics: Leite de Vasconcellos (1900, vol. I) pp. 208, 231, 237, 251, 257, 467; Convenção PDF p. 19 for the final -n of nun.
"""
import pytest

from orthography2ipa import G2P
from orthography2ipa.g2p import Pipeline

CODES = ("mwl", "mwl-x-sendim", "mwl-x-ifanes")
_G = {}


def ipa(text, code="mwl"):
    if code not in _G:
        _G[code] = G2P(code, pipeline=Pipeline(lexicon={}))
    return _G[code].transcribe(text)


@pytest.mark.parametrize("word, want", [
    ("diz", "ˈdis̻"),
    ("diz de", "ˈdiz̻ ðɨ"),
    ("diz tu", "ˈdis̻ ˈtu"),
    ("paç", "ˈpas̻"),
    ("paç de la casa", "ˈpaz̻ ðɨ lɐ ˈkaz̺ɐ"),
    ("zona", "ˈz̻onɐ"),
    ("fazer", "fɐˈz̻eɾ"),
])
def test_final_z_reads_as_final_ç(word, want):
    for code in CODES:
        assert ipa(word, code) == want, code


@pytest.mark.parametrize("word, want", [
    ("cunsidrada", "kũs̺iˈðɾaðɐ"),
    ("padre", "ˈpaðɾɨ"),
    ("madre", "ˈmaðɾɨ"),
    ("quadro", "ˈkwaðɾu"),
    ("bidro", "ˈbiðɾu"),
    ("pobre", "ˈpoβɾɨ"),
    ("abril", "ɐˈβɾiɫ"),
    ("negro", "ˈneɣɾu"),
    ("agre", "ˈaɣɾɨ"),
])
def test_stop_before_r_after_an_oral_vowel_is_a_spirant(word, want):
    for code in CODES:
        assert ipa(word, code) == want, code


@pytest.mark.parametrize("code, word, want", [
    ("mwl", "piedra", "ˈpjeðɾɐ"),
    ("mwl-x-ifanes", "piedra", "ˈpeðɾɐ"),
    ("mwl-x-sendim", "piedra", "ˈpiðɾɐ"),
    ("mwl", "lhibro", "ˈʎiβɾu"),
    ("mwl-x-sendim", "lhibro", "ˈliβɾu"),
])
def test_spirant_before_r_with_the_vowels_and_lh_of_each_variety(code, word, want):
    assert ipa(word, code) == want


@pytest.mark.parametrize("word, want", [
    ("andar", "ɐ̃ˈdaɾ"),
    ("mundo", "ˈmũdu"),
    ("caldo", "ˈkaɫdu"),
    ("bida", "ˈbiðɐ"),
    ("brabo", "ˈbɾaβu"),
    ("grande", "ˈɡɾɐ̃dɨ"),
    ("dreito", "ˈdɾejtu"),
])
def test_stops_stay_where_the_sources_name_them(word, want):
    assert ipa(word) == want


def test_stop_after_a_nasal_before_r_is_kept():
    assert ipa("sangre") == "ˈs̺ɐ̃ɡɾɨ"
    assert ipa("ambre") == "ˈɐ̃bɾɨ"
    assert ipa("andrina") == "ɐ̃ˈdɾinɐ"


@pytest.mark.parametrize("clitic", [
    "l", "an", "cun", "nũ", "nun", "cumo", "me", "te", "lo", "la",
    "mos", "bos", "los", "las", "le",
])
def test_proclitics_of_vasconcellos_carry_no_stress(clitic):
    first, second = ipa(f"{clitic} casa").split(" ")
    assert "ˈ" not in first
    assert second.startswith("ˈ")


@pytest.mark.parametrize("word", ["mas", "para", "al", "u", "mui"])
def test_words_without_a_source_keep_their_stress(word):
    first, second = ipa(f"{word} casa").split(" ")
    assert first.startswith("ˈ")


def test_nun_and_nu_with_tilde_before_a_verb():
    assert ipa("nun sei") == "nũ ˈs̺ej"
    assert ipa("nũ sei") == "nũ ˈs̺ej"


@pytest.mark.parametrize("word, want", [
    ("frauga", "ˈfɾawɣɐ"),
    ("leigo", "ˈlejɣu"),
    ("eigreija", "ejˈɣɾejʒɐ"),
])
def test_g_after_the_glide_of_a_falling_diphthong_is_a_spirant(word, want):
    # The glide counts as the vowel before ⟨g⟩, before a vowel and before ⟨r⟩
    # alike (MWL_SPIRANT_G_BEFORE_R). frauga is a mirandese_g2p gold row.
    for code in CODES:
        assert ipa(word, code) == want, code
