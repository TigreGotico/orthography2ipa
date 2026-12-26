"""English: inflection and the stress-neutral suffixes keep the stress of the base (Gimson 1989, §9.3 and §9.10)."""
import pytest

from orthography2ipa import G2P, Pipeline


@pytest.fixture(scope="module")
def engines():
    return {code: G2P(code, pipeline=Pipeline(lexicon={}))
            for code in ("en-GB", "en-US", "en-CA", "en-IE", "en-GB-x-scotland")}


# The base has its entry in Britfone or in Jones 1919: dictate, tutorial, conform, surveyor, interest,
# prejudice, sacrifice, romantic, individual, volunteer, referee, email, seaweed.
@pytest.mark.parametrize("word, ipa", [
    ("dictated", "dɪkˈteɪtɪd"), ("tutorials", "təˈtɔːɹiəlz"), ("conforms", "kənˈfɔːmz"),
    ("surveyors", "səˈviːəz"), ("emotionally", "ɪˈməʊʃənəli"), ("romanticism", "ɹəˈmæntɪsɪzəm"),
    ("volunteered", "ˌvɒlənˈtɪəd"), ("insanely", "ɪnˈseɪnli"), ("academies", "əˈkædɪmiz"),
    ("interested", "ˈɪntəɹɛstɪd"), ("sacrificed", "ˈsækɹɪfaɪst"),
])
def test_the_stress_of_the_base(engines, word, ipa):
    assert engines["en-GB"].transcribe_word(word) == ipa


@pytest.mark.parametrize("word, first", [("prejudices", "ˈpɹ"), ("comparable", "ˈk"), ("seaweed", "ˈs"),
                                         ("horseradish", "ˈh"), ("cheerleader", "ˈtʃ"), ("downloaded", "ˈd")])
def test_letters_that_are_not_the_suffix(engines, word, first):
    for engine in engines.values():
        assert engine.transcribe_word(word).startswith(first)


# Britfone: GORGEOUS, OUTRAGEOUS without a vowel for the ⟨e⟩; SPONTANEOUS, HIDEOUS, NAUSEOUS with one.
@pytest.mark.parametrize("word, end", [("outrageously", "dʒəsli"), ("spontaneous", "ˈteɪniəs"), ("hideous", "diəs"),
                                       ("cassettes", "ˈsɛts"), ("brunettes", "ˈnɛts")])
def test_mute_and_spoken_e(engines, word, end):
    for engine in engines.values():
        assert engine.transcribe_word(word).endswith(end)


# Britfone BEWARE, REGIME; Wiktionary, UK pronunciation: outlive, relive, caprice, atheism.
@pytest.mark.parametrize("code, word, ipa", [
    ("en-GB", "beware", "bɪˈwɛə"), ("en-US", "beware", "bɪˈwɛɹ"), ("en-IE", "beware", "bɪˈwɛəɹ"),
    ("en-GB", "regime", "ɹeɪˈʒiːm"), ("en-GB", "outlived", "aʊtˈlɪvd"), ("en-GB", "relive", "ɹiːˈlɪv"),
    ("en-GB", "caprice", "kəˈpɹiːs"), ("en-GB", "atheism", "ˈeɪθiɪzəm"),
])
def test_word_rows(engines, code, word, ipa):
    assert engines[code].transcribe_word(word) == ipa


# Compounds, and bases that are another word (Jones 1919: orifice, precipice, moralism, tablespoon, bumble-bee, overseer, dissuade).
@pytest.mark.parametrize("word, ipa", [
    ("overpriced", "ˈəʊvəpɹaɪst"), ("orifices", "ˈɒɹɪfaɪsɪz"), ("precipices", "ˈpɹɛsɪpaɪsɪz"),
    ("appendices", "əˈpɛndaɪsɪz"), ("policed", "pəˈliːst"), ("moralism", "ˈmɒɹəlɪzəm"),
    ("localism", "ˈləʊkəlɪzəm"), ("tablespoons", "ˈteɪblɛspuːnz"), ("bumblebees", "ˈbʌmblɪbiːz"),
    ("overseers", "ˈəʊvəsɪəz"), ("falconer", "ˈfælkənə"), ("impish", "ˈɪmpɪʃ"),
    ("emailing", "ˈiːmeɪlɪŋ"), ("emailed", "ˈiːmeɪld"), ("dissuade", "dɪˈsweɪd"), ("eyewitness", "ˈaɪwɪtnəs"),
])
def test_a_letter_run_is_not_the_base(engines, word, ipa):
    assert engines["en-GB"].transcribe_word(word) == ipa
