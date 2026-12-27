"""Each rule stays in the word class that its note names."""
import pytest

from orthography2ipa import G2P


@pytest.mark.parametrize("code", ["en-CA", "en-IE", "en-GB-x-scotland"])
@pytest.mark.parametrize("word, ipa", [
    ("intervened", "ˌɪntəɹˈviːnd"), ("overjoyed", "ˌəʊvəɹˈdʒɔɪd"), ("undermined", "ˌʌndəɹˈmaɪnd"),
])
def test_a_prefix_in_er_keeps_its_schwa_in_a_rhotic_accent(code, word, ipa):
    assert G2P(code).transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    # CMUdict OW0 P AA1 S AH0 M (opossum): the lax vowel
    ("opossum", "əˈpɑsəm"), ("stratosphere", "ˈstɹætəsfɪɹ"), ("hemispheres", "ˈhɛmɪsfɪɹz"), ("apodosis", "əˈpɑdəsɪs"),
    ("avocados", "ˌævəˈkɑdoʊz"), ("mosquitos", "məˈskitoʊz"), ("tacos", "ˈtɑkoʊz"),
])
def test_the_foreign_plural_is_at_the_end_of_the_word(word, ipa):
    assert G2P("en-US").transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("transgender", "ˈtɹænsdʒɛndə"), ("goaltender", "ˈɡəʊltɛndə"), ("ornamented", "ˈɔːnəmɛntɪd"),
    ("calendar", "ˈkæləndə"), ("lavender", "ˈlævəndə"), ("talented", "ˈtæləntɪd"),
])
def test_a_verb_in_ment_and_a_second_element_keep_the_full_vowel(word, ipa):
    assert G2P("en-GB").transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("hetero", "ˈhɛtəɹoʊ"), ("reinforcer", "ɹinˈfɔɹsɚ"), ("secularism", "ˈsɛkjələɹɪzəm"),
    ("dispensary", "dɪˈspɛnsəɹi"), ("secondary", "ˈsɛkəndɛɹi"), ("presenter", "pɹɪˈzɛntɚ"),
])
def test_stress_and_half_stress(word, ipa):
    assert G2P("en-US").transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    # CMUdict AE1 M AH0 Z AA2 N Z, S AE1 L AH0 Z AA0 R: the z is not the plural
    ("amazon's", "ˈæməzənz"), ("salazar", "ˈsæləzɚ"),
    # CMUdict OW1 in the first syllable: the exclusion is not for the letter o
    ("bozos", "ˈboʊzoʊz"),
])
def test_a_z_inside_the_word_is_not_the_foreign_plural(word, ipa):
    assert G2P("en-US").transcribe_word(word) == ipa
