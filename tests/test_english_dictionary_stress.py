"""Stress of frequent English words: Britfone (Llarena 2017) for en-GB and CMUdict for en-US."""
import pytest

from orthography2ipa import G2P


def stressed_nucleus(ipa):
    """The transcription from the main stress mark."""
    return ipa[ipa.index("ˈ") + 1:]


@pytest.mark.parametrize("word, british, american", [
    ("entertainment", "teɪnmənt", "teɪnmənt"), ("independent", "pɛndənt", "pɛndənt"),
    ("umbrella", "bɹɛlə", "bɹɛlə"), ("unexpected", "spɛktɪd", "spɛktɪd"),
    ("misunderstanding", "stændɪŋ", "stændɪŋ"), ("overwhelming", "wɛlmɪŋ", "wɛlmɪŋ"),
    ("fundamental", "mɛntəl", "mɛntəl"), ("personnel", "nɛl", "nɛl"),
])
def test_stress_words(word, british, american):
    assert stressed_nucleus(G2P("en-GB").transcribe_word(word)) == british
    assert stressed_nucleus(G2P("en-US").transcribe_word(word)) == american


@pytest.mark.parametrize("word, british, american", [
    ("theology", "θiˈɒlədʒi", "θiˈɑlədʒi"), ("priority", "pɹaɪˈɒɹɪti", "pɹaɪˈɔɹəti"),
    ("diameter", "daɪˈæmɪtə", "daɪˈæmətɚ"), ("radiation", "ɹeɪdiˈeɪʃən", "ɹeɪdiˈeɪʃən"),
    ("absolutely", "æbsəˈluːtli", "æbsəˈlutli"), ("violin", "vaɪəˈlɪn", "vaɪəˈlɪn"),
    ("irony", "ˈaɪɹəni", "ˈaɪɹəni"), ("unsure", "ʌnˈʃɔː", "ənˈʃʊɹ"), ("suite", "ˈswiːt", "ˈswit"),
    ("tomato", "təˈmɑːtəʊ", "təˈmeɪtoʊ"), ("clamoured", "ˈklæməd", "ˈklæmɚd"),
])
def test_word_rows(word, british, american):
    assert G2P("en-GB").transcribe_word(word) == british
    assert G2P("en-US").transcribe_word(word) == american


@pytest.mark.parametrize("word", ["overwhelm", "overweight", "supernatural", "superstar"])
def test_over_and_super_keep_their_long_vowel(word):
    first = {"o": ("əʊvə", "oʊvɚ"), "s": ("suːpə", "supɚ")}[word[0]]
    for lang, prefix in zip(("en-GB", "en-US"), first):
        assert G2P(lang).transcribe_word(word).replace("ˌ", "").startswith(prefix)
