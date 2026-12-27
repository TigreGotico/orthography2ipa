"""American half stress, the vowels of foreign endings and the stress of long verbs.

Expected values come from Kenyon (1940), Britfone 3.0.1 and CMUdict, not from the engine.
"""
import re

import pytest

from orthography2ipa import G2P


def ipa(lang, word):
    return G2P(lang).transcribe_word(word)


def tail(text, sound):
    """True if ``sound`` stands directly after the main stress mark."""
    return text[text.index("ˈ") + 1:].startswith(sound)


@pytest.mark.parametrize("word, american", [
    # Kenyon §§115-120: auditory, territory, commentary, imaginary, millinery, ceremony.
    ("auditory", "ɔɹi"), ("territory", "ɔɹi"), ("commentary", "ɛɹi"), ("imaginary", "ɛɹi"),
    ("millinery", "ɛɹi"), ("ceremony", "oʊni"), ("matrimony", "oʊni"),
])
def test_american_half_stress(word, american):
    assert ipa("en-US", word).endswith(american)
    assert not ipa("en-GB", word).endswith(("ɔːɹi", "ɛɹi", "əʊni"))


@pytest.mark.parametrize("word", ["factory", "history", "salary", "bakery"])
def test_no_half_stress_next_to_the_main_stress(word):
    """Kenyon §112."""
    assert not ipa("en-US", word).endswith(("ɔɹi", "ɛɹi"))


@pytest.mark.parametrize("word, american, british", [
    ("administrative", "eɪtɪv", "ətɪv"), ("legislative", "eɪtɪv", "ətɪv"),
])
def test_ative(word, american, british):
    """Kenyon §120."""
    assert ipa("en-US", word).endswith(american)
    assert ipa("en-GB", word).endswith(british)


@pytest.mark.parametrize("word", ["fertile", "fragile", "hostile", "agile"])
def test_ile(word):
    """Kenyon §258."""
    assert ipa("en-US", word).endswith("əl")
    assert ipa("en-GB", word).endswith("aɪl")


@pytest.mark.parametrize("word, british", [
    # Britfone 3.0.1
    ("argentina", "tiːnə"), ("avocado", "kɑːdəʊ"), ("bikini", "kiːni"), ("marina", "ɹiːnə"),
    ("tsunami", "nɑːmi"), ("quota", "kwəʊtə"), ("hepatitis", "taɪtɪs"), ("arthritis", "θɹaɪtɪs"),
    ("silo", "saɪləʊ"), ("referenda", "ɹɛndə"), ("memoranda", "ɹændə"),
])
def test_foreign_endings(word, british):
    assert tail(ipa("en-GB", word), british)


@pytest.mark.parametrize("word, american", [
    # CMUdict 0.7b
    ("neurosis", "ɹoʊ"), ("thrombosis", "boʊ"), ("cantina", "ti"), ("mimosa", "moʊ"),
    ("saliva", "laɪ"), ("alabama", "bæ"), ("halo", "heɪ"), ("sentimental", "mɛntəl"),
    ("bituminous", "tu"), ("gelatinous", "læ"),
])
def test_foreign_endings_american(word, american):
    assert tail(ipa("en-US", word), american)


@pytest.mark.parametrize("word, before", [
    # CMUdict 0.7b: the number of vowels before the main stress. Jones (1922, §592):
    # a word in -ate is stressed on the last syllable but two.
    ("reiterate", 1), ("recuperated", 1), ("emancipation", 3), ("perpetuating", 1), ("facilitator", 1),
    ("rehabilitate", 2), ("excommunicated", 2), ("undergraduate", 2), ("designates", 0), ("indicate", 0),
])
def test_stress_of_ate(word, before):
    head = ipa("en-US", word).split("ˈ")[0]
    assert len(re.findall("aɪ|aʊ|ɔɪ|eɪ|oʊ|[aeiouəɪʊɛæɑɔʌɚɝ]", head)) == before


@pytest.mark.parametrize("word, british, american", [
    ("crises", "ˈkɹaɪsiːz", "ˈkɹaɪsiz"), ("hypotheses", "haɪˈpɒθəsiːz", "haɪˈpɑθəsiz"),
    ("oases", "əʊˈeɪsiːz", "oʊˈeɪsiz"), ("roses", "ˈɹəʊzɪz", "ˈɹoʊzɪz"),
    ("gourd", "ˈɡʊəd", "ˈɡɔɹd"), ("bonjour", "bɒnˈʒʊə", "bənˈʒʊɹ"),
    ("tambourine", "ˌtæmbəˈɹiːn", "ˌtæmbɚˈin"),
])
def test_words(word, british, american):
    assert ipa("en-GB", word) == british
    assert ipa("en-US", word) == american


@pytest.mark.parametrize("word, gb, us", [
    # Britfone 3.0.1 and CMUdict entries of the same words
    ("quartz", "ˈkwɔːts", "ˈkwɔɹts"), ("gruesome", "ˈɡɹuːsəm", "ˈɡɹusəm"),
    ("nemesis", "ˈnɛmɪsɪs", "ˈnɛmɪsɪs"), ("voltage", "ˈvəʊltɪdʒ", "ˈvoʊltɪdʒ"),
    ("observe", "əbˈzɜːv", "əbˈzɝv"), ("resolve", "ɹɪˈzɒlv", "ɹɪˈzɑlv"),
    ("excellent", "ˈɛksələnt", "ˈɛksələnt"), ("talented", "ˈtæləntɪd", "ˈtæləntɪd"),
])
def test_consonants_and_weak_e(word, gb, us):
    assert G2P("en-GB").transcribe_word(word) == gb
    assert G2P("en-US").transcribe_word(word) == us


@pytest.mark.parametrize("word, ipa", [
    ("documented", "ˈdɒkjʊmɛntɪd"), ("bookseller", "ˈbʊksɛlə"),
])
def test_the_new_rules_leave_other_words(word, ipa):
    assert G2P("en-GB").transcribe_word(word) == ipa


@pytest.mark.parametrize("word, gb, us", [
    ("termination", "ˌtɜːmɪˈneɪʃən", "ˌtɝmɪˈneɪʃən"),
    ("organised", "ˈɔːɡənaɪzd", "ˈɔɹɡənaɪzd"), ("conserve", "kənˈsɜːv", "kənˈsɝv"),
    ("magazine", "ˈmæɡəziːn", "ˈmæɡəzin"), ("elizabeth", "ɪˈlɪzəbəθ", "ɪˈlɪzəbəθ"),
])
def test_full_vowels_and_derived_stress(word, gb, us):
    assert G2P("en-GB").transcribe_word(word) == gb
    assert G2P("en-US").transcribe_word(word) == us
