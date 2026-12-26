"""Words whose mute ⟨e⟩, syllabic ending or vowel pair sets the number of syllables."""

import pytest

from orthography2ipa import G2P

WORDS = [
    # word, Received Pronunciation, General American
    ("metre", "ˈmiːtə", "ˈmitɚ"), ("acres", "ˈeɪkəz", "ˈeɪkɚz"), ("fibre", "ˈfaɪbə", "ˈfaɪbɚ"),
    ("easiest", "ˈiːziɪst", "ˈiziəst"), ("pigeon", "ˈpɪdʒən", "ˈpɪdʒən"), ("dryer", "ˈdɹaɪə", "ˈdɹaɪɚ"),
    ("suing", "ˈsuːɪŋ", "ˈsuɪŋ"), ("persuade", "pəˈsweɪd", "pɚˈsweɪd"), ("crooked", "ˈkɹʊkɪd", "ˈkɹʊkəd"),
    ("muffled", "ˈmʌfəld", "ˈmʌfəld"), ("excitement", "ɪkˈsaɪtmənt", "ɪkˈsaɪtmənt"),
    ("refinement", "ɹɪˈfaɪnmənt", "ɹɪˈfaɪnmənt"), ("hopeless", "ˈhəʊpləs", "ˈhoʊpləs"),
    ("lifelong", "ˈlaɪflɒŋ", "ˈlaɪflɔŋ"), ("gateway", "ˈɡeɪtweɪ", "ˈɡeɪtweɪ"),
    ("framework", "ˈfɹeɪmwɜːk", "ˈfɹeɪmwɝk"), ("eyeball", "ˈaɪbɔːl", "ˈaɪbɔl"),
    ("trademark", "ˈtɹeɪdmɑːk", "ˈtɹeɪdmɑɹk"), ("racehorses", "ˈɹeɪshɔːsɪz", "ˈɹeɪshɔɹsɪz"),
    ("likelihood", "ˈlaɪklɪhʊd", "ˈlaɪklɪhʊd"),
]


@pytest.mark.parametrize("word, british, american", WORDS)
def test_number_of_syllables(word, british, american):
    assert G2P("en-GB").transcribe_word(word) == british
    assert G2P("en-US").transcribe_word(word) == american


@pytest.mark.parametrize("word, ipa", [("metre", "ˈmiːtəɹ"), ("dryer", "ˈdɹaɪəɹ"), ("trademark", "ˈtɹeɪdmɑːɹk")])
@pytest.mark.parametrize("lang", ["en-IE", "en-GB-x-scotland"])
def test_rhotic_accents_keep_the_r(lang, word, ipa):
    assert G2P(lang).transcribe_word(word) == ipa


@pytest.mark.parametrize("word", ["element", "implement", "genre", "bled", "pres", "priest", "skeleton"])
def test_words_outside_the_rules(word):
    outside = {"element": "ˈɛlɪmənt", "implement": "ˈɪmplɪmənt", "genre": "ˈʒɒnɹə", "bled": "ˈblɛd",
               "pres": "ˈpɹɛz", "priest": "ˈpɹiːst", "skeleton": "ˈskɛlɪtən"}
    assert G2P("en-GB").transcribe_word(word) == outside[word]
