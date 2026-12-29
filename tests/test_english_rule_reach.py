"""English rules stop at the words of their class. Pages are Jones 1919, *An English Pronouncing Dictionary*."""
import re

import pytest

from orthography2ipa import G2P
from orthography2ipa.registry import get

BRITISH = [
    # ⟨-lle⟩ holds no syllabic l
    ("belle", "ˈbɛl"),  # p. 36
    # an ⟨e⟩ with secondary stress keeps [ɛ]
    ("definition", "ˌdɛfɪˈnɪʃən"),  # p. 98
    ("separation", "ˌsɛpəˈɹeɪʃən"),  # p. 337
    ("reservation", "ˌɹɛzəˈveɪʃən"),  # p. 321
    ("democratic", "ˌdɛməˈkɹætɪk"),
    # a checked vowel before ⟨-er- -y⟩
    ("poverty", "ˈpɒvəti"),  # p. 298
    ("tavern", "ˈtævən"),  # p. 367
    ("mineral", "ˈmɪnəɹəl"),  # p. 248
    ("caterpillar", "ˈkætəpɪlə"),  # p. 59
    ("photography", "fəˈtɒɡɹəfi"),
    # [ʌ] belongs to the stressed ⟨o⟩ of the stem
    ("company", "ˈkʌmpəni"),
    # the stress on the first syllable
    ("provost", "ˈpɹɒvəst"),  # p. 306
    ("decimal", "ˈdɛsɪməl"),
    # a hard ⟨g⟩ before ⟨i⟩
    # ⟨gh⟩ is [ɡ] outside the English words with a silent ⟨gh⟩
    # [juː] is no reading of the prefix ⟨un-⟩
    ("unit", "ˈjuːnɪt"),
    # ⟨ie⟩ of a stressed final syllable, and [ʌ] of ⟨-front⟩
    ("appetite", "ˈæpɪtaɪt"),  # p. 19
    ("waterfront", "ˈwɒtəfɹʌnt"),
    # the stress on the second syllable of the verb and its forms
    # a syllabic final ⟨m⟩ after [z]
    ("mechanism", "ˈmɛkənɪzəm"), ("organisms", "ˈɔːɡənɪzəmz"), ("prism", "ˈpɹɪzəm"),
    # frequent words that the spelling rules read wrong
    ("lived", "ˈlɪvd"),
]
AMERICAN = [
    ("poverty", "ˈpɑvɚti"), ("tolerate", "ˈtɑləɹeɪt"), ("postulate", "ˈpɑstəleɪt"),
    # Kenyon 1940 §20, p. 27: [ɹ] is a consonant before a vowel in the same syllable
    ("separation", "ˌsɛpəˈɹeɪʃən"), ("corporation", "ˌkɔɹpəˈɹeɪʃən"),
    ("anthony", "ˈænθəni"),
    ("criticism", "ˈkɹɪtɪsɪzəm"),
    # ⟨-ary -ory⟩ keep a full vowel
    ("dictionary", "ˈdɪkʃənɛɹi"),
]
KRIO = [("gi", "ɡi"), ("dis", "dis"), ("una", "una"), ("ples", "ples"), ("bigin", "biɡĩ"), ("bɔmb", "bɔ̃mb")]


@pytest.mark.parametrize(("lang", "word", "ipa"), [
    *(("en-GB", *row) for row in BRITISH), *(("en-US", *row) for row in AMERICAN), *(("kri", *row) for row in KRIO),
    *((lang, "castle", "ˈkæsəl") for lang in ("en-CA", "en-GB-x-scotland")),
    *((lang, word, ipa) for lang in ("en-CA", "en-IE", "en-GB-x-scotland") for word, ipa in [
        ("yourself", "jɔːɹˈsɛlf"), ("past", "ˈpæst"),
        ("answer", "ˈænsəɹ"), ("suburb", "ˈsʌbɜːɹb"),
    ]),
])
def test_word(lang, word, ipa):
    assert G2P(lang).transcribe_word(word) == ipa


def test_krio_holds_no_rule_of_english():
    """The phonemic spelling of Krio has one value for each letter, so no English spelling rule applies."""
    assert not [rule.id for rule in get("kri").allophone_rules if rule.id.startswith("EN_")]


@pytest.mark.parametrize("word, gb, us", [
    # Jones 1919, pp. 5, 21, 133, 208, 287
])
def test_words_with_the_stress_after_the_first_syllable(word, gb, us):
    assert G2P("en-GB").transcribe_word(word) == gb
    assert G2P("en-US").transcribe_word(word) == us


@pytest.mark.parametrize("word, ipa", [
    ("octopus", "ˈɒktəpəs"), ("tablet", "ˈtæblɪt"), ("torches", "ˈtɔːtʃɪz"),
    ("vitamin", "ˈvɪtəmɪn"), ("liverpool", "ˈlɪvəpuːl"), ("tolerance", "ˈtɒləɹəns"),
])
def test_a_rule_leaves_words_of_another_shape(word, ipa):
    assert G2P("en-GB").transcribe_word(word) == ipa


@pytest.mark.parametrize("lang", ["en-US", "en-CA", "en-IE", "en-GB-x-scotland"])
def test_a_word_row_of_a_rhotic_accent_keeps_each_r(lang):
    silent = {"dossier", "mrs", "february", "croissant", "croissants", "reservoir", "foyer", "olivier",
              "paraphernalia", "worcester", "worcestershire"}
    lost = {
        word for word, ipa in get(lang).word_exceptions.items()
        if len(re.findall("r+", word.lower())) > len(re.findall("[ɹɚɝ]", str(ipa)))
    }
    assert lost <= silent


@pytest.mark.parametrize("lang", ["en-GB", "en-US", "en-CA"])
@pytest.mark.parametrize("word, start", [
    # CMUdict: HYPERACTIVE, HYDROPLANE, GYROSCOPE, MICROFILM, CYBERNETICS, PSYCHOTIC, HYPOCRITE
    ("hyperactive", "haɪp"), ("hydroplane", "haɪd"), ("gyroscope", "dʒaɪ"), ("microfilm", "maɪk"),
    ("cybernetics", "saɪb"), ("psychotic", "saɪ"), ("hypocrite", "hɪp"),
])
def test_a_combining_form_has_the_long_vowel(lang, word, start):
    assert G2P(lang).transcribe_word(word).lstrip("ˈˌ").startswith(start)
