"""Stress of frequent English words: Britfone (Llarena 2017) for en-GB and CMUdict for en-US."""
import re

import pytest

from orthography2ipa import G2P, get


def stressed_nucleus(ipa):
    """The transcription from the main stress mark."""
    return ipa[ipa.index("ˈ") + 1:]


@pytest.mark.parametrize("word, british, american", [
    ("independent", "pɛndənt", "pɛndənt"),
    ("umbrella", "bɹɛlə", "bɹɛlə"),
    ("fundamental", "mɛntəl", "mɛntəl"),
])
def test_stress_words(word, british, american):
    assert stressed_nucleus(G2P("en-GB").transcribe_word(word)) == british
    assert stressed_nucleus(G2P("en-US").transcribe_word(word)) == american


@pytest.mark.parametrize("word", ["overwhelm", "overweight", "supernatural", "superstar"])
def test_over_and_super_keep_their_long_vowel(word):
    first = {"o": ("əʊvə", "oʊvɚ"), "s": ("suːpə", "supɚ")}[word[0]]
    for lang, prefix in zip(("en-GB", "en-US"), first):
        assert G2P(lang).transcribe_word(word).replace("ˌ", "").replace("ˈ", "").startswith(prefix)


@pytest.mark.parametrize("word, british, american", [
    ("taiwanese", "ˌteɪwəˈniːz", "ˌteɪwəˈniz"),
])
def test_stressed_syllable_keeps_its_full_vowel(word, british, american):
    assert G2P("en-GB").transcribe_word(word) == british
    assert G2P("en-US").transcribe_word(word) == american


@pytest.mark.parametrize("lang", ["en-GB", "en-US"])
def test_no_word_of_the_table_has_a_stressed_schwa(lang):
    """A wrong number puts the mark on a mute ⟨e⟩, and the stressed vowel then reduces."""
    g2p = G2P(lang)
    table = dict(get("en-GB").stress.stress_words)
    wrong = {w: ipa for w in table if re.search("ˈ[^aeiouæɑɒɔɚɝɛɜɪʊʌ]*ə(?!ʊ)", ipa := g2p.transcribe_word(w))}
    assert wrong == {}


@pytest.mark.parametrize("word, british, american", [
])
def test_british_stress_comes_from_a_british_dictionary(word, british, american):
    assert G2P("en-GB").transcribe_word(word) == british
    assert G2P("en-US").transcribe_word(word) == american
