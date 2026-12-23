"""A pretonic ⟨u⟩ or reduced ⟨o⟩ before a stressed vowel is the glide [w].

The expected readings follow the Infopédia pt-PT rows of the unified lexicon.
"""
import pytest

from orthography2ipa import G2P


@pytest.fixture(scope="module")
def engine():
    return G2P("pt-PT")


@pytest.mark.parametrize("word, ipa", [
    ("pessoal", "pɨˈswaɫ"), ("toalha", "ˈtwaʎɐ"), ("suave", "ˈswavɨ"),
    ("duelo", "ˈdwɛlu"), ("jesuíta", "ʒɨˈzwitɐ"), ("ruína", "ˈʁwinɐ"),
    ("aluado", "ɐˈlwadu"), ("moinho", "ˈmwiɲu"), ("abotoado", "ɐbuˈtwadu"),
])
def test_glide_before_a_stressed_vowel(engine, word, ipa):
    assert engine.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("pessoa", "pɨˈsoɐ"), ("lua", "ˈluɐ"),      # the vowel carries the stress
    ("cruel", "kɾuˈɛɫ"), ("zoólogo", "zuˈɔluɡu"),
])
def test_the_vowel_stays(engine, word, ipa):
    assert engine.transcribe_word(word) == ipa


@pytest.mark.parametrize("code", ["pt-AO", "pt-MZ", "pt-PT-x-madeira"])
def test_a_lect_with_no_source_keeps_the_vowel(code):
    assert "sw" not in G2P(code).transcribe_word("pessoal")
