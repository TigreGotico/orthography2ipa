"""English word stress of Jones 1922, An Outline of English Phonetics, §§580-636, and of
single words in Jones 1919, An English Pronouncing Dictionary.

Each row gives the part of the word before the stress mark.
"""
import dataclasses

import pytest

from orthography2ipa import G2P, registry

# §580 Rule I, §584 Rule III: a prefix with no distinct meaning of its own is unstressed
PREFIXED = [
    "away", "absurd", "allow", "appeal", "arrive", "become", "confuse", "collapse",
    "correct", "effect", "forgive", "obtain", "offend", "perform", "pronounce", "receive",
    "select", "success", "supply", "surprise", "within", "accomplish", "consider",
    "remember", "between", "enjoy", "believe",
]
# §581, §585: the same letters with the stress on the first syllable
FIRST = [
    "accent", "college", "comment", "conflict", "contract", "distance", "expert", "income",
    "instance", "problem", "product", "present", "subject", "absent", "instant", "suffer",
    "offer", "possible", "exercise", "definite", "elegant", "ignorant",
]
# syllables before the stress: §607 Rule XV, §608 exceptions, §611 Rule XVII, §636 note 2,
# and Jones 1919 p. 188, 212, 236, 295, 375, 389
COUNTED = {
    "career": 1, "balloon": 1, "cascade": 1, "referee": 2, "burlesque": 1,
    "coffee": 0, "committee": 1, "comrade": 0, "pedigree": 0,
    "memorial": 1, "librarian": 1, "convenient": 1, "mysterious": 1, "habitual": 1,
    "himself": 1, "themselves": 1, "whenever": 1,
    "hotel": 1, "japan": 1, "machine": 1, "reward": 1, "police": 1, "today": 1, "understand": 2,
}
VOWELS = set("aeiouɑɒɔəɛɜɝɚɪʊʌæ")
ROWS = {**dict.fromkeys(PREFIXED, 1), **dict.fromkeys(FIRST, 0), **COUNTED}


def nuclei(ipa):
    runs, inside = 0, False
    for ch in ipa:
        if ch in VOWELS and not inside:
            runs += 1
        inside = ch in VOWELS or (inside and ch == "ː")
    return runs


@pytest.mark.parametrize("word", ROWS)
def test_syllables_before_the_stress(word):
    ipa = G2P("en-GB").transcribe_word(word)
    assert nuclei(ipa.split("ˈ")[0]) == ROWS[word], ipa


@pytest.mark.parametrize("word,gb", [
    ("village", "ˈvɪlɪdʒ"), ("extremely", "ɪkˈstɹiːmli"), ("completely", "kəmˈpliːtli"),
    ("sign", "ˈsaɪn"), ("signal", "ˈsɪɡnəl"), ("magnet", "ˈmæɡnɪt"), ("language", "ˈlæŋɡwɪdʒ"),
    ("actual", "ˈæktʃuəl"), ("individual", "ˌɪndɪˈvɪdʒuəl"), ("four", "ˈfɔː"), ("bear", "ˈbɛə"),
    ("laugh", "ˈlɑːf"), ("tough", "ˈtʌf"), ("doubt", "ˈdaʊt"), ("honest", "ˈɒnəst"),
    ("movie", "ˈmuːvi"), ("coffee", "ˈkɒfi"), ("office", "ˈɒfɪs"), ("exact", "ɪɡˈzækt"),
    ("exhaust", "ɪɡˈzɔːst"), ("serious", "ˈsɪəɹiəs"), ("marriage", "ˈmæɹɪdʒ"),
    ("unusual", "ʌnˈjuːʒuəl"), ("school", "ˈskuːl"),
])
def test_spelling(word, gb):
    assert G2P("en-GB").transcribe_word(word) == gb


def with_stress(**kw):
    spec = registry.get("en-GB")
    return G2P("en-GB", spec=dataclasses.replace(
        spec, stress=dataclasses.replace(spec.stress, **kw)))


def test_second_stress_beginnings_apply_to_the_beginning_only():
    g = with_stress(second_stress_beginnings=("rem",), stress_words=())
    assert g.transcribe_word("remember").count("ˈ") == 1
    assert nuclei(g.transcribe_word("remember").split("ˈ")[0]) == 1
    assert nuclei(g.transcribe_word("become").split("ˈ")[0]) == 0
    assert nuclei(g.transcribe_word("premium").split("ˈ")[0]) == 0


def test_an_ending_and_a_listed_word_win_over_the_beginning():
    g = with_stress(second_stress_beginnings=("ref", "com"), stress_words=(("comrade", 3),))
    assert nuclei(g.transcribe_word("referee").split("ˈ")[0]) == 2
    assert nuclei(g.transcribe_word("comrade").split("ˈ")[0]) == 0


def test_a_one_syllable_word_keeps_its_stress():
    g = with_stress(second_stress_beginnings=("ste",), stress_words=())
    assert g.transcribe_word("step") == "ˈstɛp"


@pytest.mark.parametrize("word,ipa", [
    ("obrigado", "ɔbɾiˈɡa"), ("verdade", "vɨɾˈda"), ("cidade", "siˈa"), ("estado", "iʃˈta"),
])
def test_mark_stays_when_the_final_syllable_is_lost(word, ipa):
    """The stressed vowel is the penultimate of the spelling and the last of the sound."""
    assert G2P("pt-PT-x-alentejo").transcribe_word(word) == ipa


@pytest.mark.parametrize("lang,word,before", [
    ("mwl", "biologia", "bjolu"), ("mwl", "dicionário", "dis̻jo"), ("mwl", "raciocínio", "rɐs̻jo"),
    ("ro-RO", "ziua", ""), ("ro-RO", "nicaragua", "nika"),
])
def test_mark_stays_when_a_vowel_letter_is_read_as_a_glide(lang, word, before):
    """⟨io⟩ [jo] and ⟨ua⟩ [wa] are two written syllables and one syllable of the sound."""
    assert G2P(lang).transcribe_word(word).split("ˈ")[0] == before


@pytest.mark.parametrize("word, british, american", [
    # Britfone 3.0.1 or Jones 1919, and CMUdict
    ("hereby", "hɪəˈbaɪ", "hɪɹˈbaɪ"), ("whereby", "wɛəˈbaɪ", "wɛɹˈbaɪ"), ("therein", "ðɛəˈɹɪn", "ðɛˈɹɪn"),
    ("thereafter", "ðɛəˈɹɑːftə", "ðɛˈɹæftɚ"), ("guava", "ˈɡwɑːvə", "ˈɡwɑvə"), ("guano", "ˈɡwɑːnəʊ", "ˈɡwɑnoʊ"),
    ("overcome", "ˌəʊvəˈkʌm", "ˌoʊvɚˈkʌm"), ("outsider", "aʊtˈsaɪdə", "aʊtˈsaɪdɚ"),
    ("pageant", "ˈpædʒənt", "ˈpædʒənt"), ("bicycles", "ˈbaɪsɪkəlz", "ˈbaɪsɪkəlz"), ("changeable", "ˈtʃeɪndʒəbəl", "ˈtʃeɪndʒəbəl"),
    ("likeable", "ˈlaɪkəbəl", "ˈlaɪkəbəl"), ("dyed", "ˈdaɪd", "ˈdaɪd"), ("impress", "ɪmˈpɹɛs", "ɪmˈpɹɛs"),
    ("purveyor", "pɜːˈveɪə", "pɚˈveɪɚ"), ("outpatient", "ˈaʊtpeɪʃənt", "ˈaʊtpeɪʃənt"),
    ("rarest", "ˈɹɛəɹəst", "ˈɹɛɹəst"),
])
def test_closed_sets_and_silent_e_before_a_suffix(word, british, american):
    assert G2P("en-GB").transcribe_word(word) == british
    assert G2P("en-US").transcribe_word(word) == american


@pytest.mark.parametrize("lang", ["en-CA", "en-IE", "en-GB-x-scotland"])
def test_a_rhotic_accent_keeps_the_r_of_these_words(lang):
    assert G2P(lang).transcribe_word("hereby") == "hɪəɹˈbaɪ"


@pytest.mark.parametrize("word, british, american", [
    # Britfone 3.0.1 and CMUdict
    ("receipt", "ɹɪˈsiːt", "ɹɪˈsit"), ("clerk", "ˈklɑːk", "ˈklɝk"), ("oven", "ˈʌvən", "ˈʌvən"),
    ("bicycle", "ˈbaɪsɪkəl", "ˈbaɪsɪkəl"), ("mosquito", "məˈskiːtəʊ", "məˈskitoʊ"), ("ache", "ˈeɪk", "ˈeɪk"),
    ("sphere", "ˈsfɪə", "ˈsfɪɹ"), ("ohio", "əʊˈhaɪəʊ", "oʊˈhaɪoʊ"), ("queue", "ˈkjuː", "ˈkju"),
    ("convey", "kənˈveɪ", "kənˈveɪ"), ("process", "ˈpɹəʊsɛs", "ˈpɹɑsɛs"), ("surround", "səˈɹaʊnd", "sɚˈaʊnd"),
])
def test_frequent_words_with_an_irregular_spelling(word, british, american):
    assert G2P("en-GB").transcribe_word(word) == british
    assert G2P("en-US").transcribe_word(word) == american


@pytest.mark.parametrize("lang", ["en-CA", "en-IE", "en-GB-x-scotland"])
@pytest.mark.parametrize("word, ipa", [
    ("sunglasses", "ˈsʌnɡlæsɪz"), ("thereafter", "ðɛəˈɹæftəɹ"), ("aunty", "ˈænti"),
    ("overcome", "ˌəʊvəɹˈkʌm"), ("outsiders", "aʊtˈsaɪdəɹz"), ("spheres", "ˈsfɪəɹz"),
])
def test_a_rhotic_lect_has_its_own_bath_vowel_and_r(lang, word, ipa):
    """These lects read glass, after and aunt with [æ]."""
    assert G2P(lang).transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    # CMUdict TOMATOES, MAYOR, LESLIE, DEPOT
    ("tomatoes", "təˈmeɪtəʊz"), ("mayor", "ˈmeɪəɹ"), ("leslie", "ˈlɛsli"), ("depots", "ˈdiːpəʊz"),
])
def test_canadian_rows_are_north_american(word, ipa):
    assert G2P("en-CA").transcribe_word(word) == ipa
