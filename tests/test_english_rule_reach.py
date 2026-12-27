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
    ("confront", "kənˈfɹʌnt"),  # p. 78
    ("company", "ˈkʌmpəni"),
    # the stress on the first syllable
    ("spiritual", "ˈspɪɹɪtʃuəl"),  # p. 350
    ("provost", "ˈpɹɒvəst"),  # p. 306
    ("decimal", "ˈdɛsɪməl"),
    # a hard ⟨g⟩ before ⟨i⟩
    ("gig", "ˈɡɪɡ"),
    ("unforgivable", "ˌʌnfəˈɡɪvəbəl"),  # p. 391
    # ⟨gh⟩ is [ɡ] outside the English words with a silent ⟨gh⟩
    ("afghan", "ˈæfɡæn"),  # p. 7
    ("spaghetti", "spəˈɡɛti"),
    # [juː] is no reading of the prefix ⟨un-⟩
    ("unimportant", "ˌʌnɪmˈpɔːtənt"),
    ("unpunished", "ʌnˈpʌnɪʃt"),  # p. 395
    ("uninvited", "ˌʌnɪnˈvaɪtɪd"),
    ("unit", "ˈjuːnɪt"),
    # ⟨ie⟩ of a stressed final syllable, and [ʌ] of ⟨-front⟩
    ("appetite", "ˈæpɪtaɪt"),  # p. 19
    ("waterfront", "ˈwɒtəfɹʌnt"),
    # the stress on the second syllable of the verb and its forms
    ("denied", "dɪˈnaɪd"), ("replied", "ɹɪˈplaɪd"), ("suppressed", "səˈpɹɛst"), ("maternal", "məˈtɜːnəl"),
    ("reactivate", "ɹiˈæktɪveɪt"),
    ("antichrist", "ˈæntikɹaɪst"),  # p. 17
    # a syllabic final ⟨m⟩ after [z]
    ("americanism", "əˈmɛɹɪkənɪzəm"),  # p. 13
    ("mechanism", "ˈmɛkənɪzəm"), ("organisms", "ˈɔːɡənɪzəmz"), ("prism", "ˈpɹɪzəm"),
    ("dismiss", "dɪsˈmɪs"),
    ("fraternize", "ˈfɹætənaɪz"),
    ("repossess", "ˌɹiːpəˈzɛs"),
    ("unidirectional", "ˌjuːnɪdɪˈɹɛkʃənəl"),
    ("occurred", "əˈkɜːd"), ("barred", "ˈbɑːd"),
    ("referring", "ɹɪˈfɜːɹɪŋ"), ("starry", "ˈstɑːɹi"), ("explorer", "ɪkˈsplɔːɹə"), ("undeniable", "ˌʌndɪˈnaɪəbəl"),
    ("unilateral", "ˌjuːnɪˈlætəɹəl"),
    ("debarred", "dɪˈbɑːd"),  # p. 96
    # frequent words that the spelling rules read wrong
    ("gross", "ˈɡɹəʊs"),  # p. 171
    ("safety", "ˈseɪfti"), ("sacred", "ˈseɪkɹɪd"),  # p. 329
    ("naked", "ˈneɪkɪd"),  # p. 256
    ("colour", "ˈkʌlə"),  # p. 73
    ("rumour", "ˈɹuːmə"),  # p. 328
    ("odour", "ˈəʊdə"),  # p. 266
    ("photos", "ˈfəʊtəʊz"),  # p. 289
    ("control", "kənˈtɹəʊl"), ("lived", "ˈlɪvd"), ("identity", "aɪˈdɛntɪti"), ("original", "əˈɹɪdʒɪnəl"),
    ("labour", "ˈleɪbə"), ("favour", "ˈfeɪvə"), ("forbidden", "fəˈbɪdən"), ("secure", "sɪˈkjʊə"),
]
AMERICAN = [
    ("poverty", "ˈpɑvɚti"), ("tolerate", "ˈtɑləɹeɪt"), ("postulate", "ˈpɑstəleɪt"),
    # Kenyon 1940 §20, p. 27: [ɹ] is a consonant before a vowel in the same syllable
    ("separation", "ˌsɛpəˈɹeɪʃən"), ("corporation", "ˌkɔɹpəˈɹeɪʃən"),
    ("society", "səˈsaɪəti"), ("anthony", "ˈænθəni"),
    ("spaghetti", "spəˈɡɛti"), ("afghanistan", "æfˈɡænɪstæn"), ("untie", "ʌnˈtaɪ"), ("poorest", "ˈpuɹəst"),
    ("criticism", "ˈkɹɪtɪsɪzəm"), ("tourist", "ˈtʊɹɪst"),
    ("control", "kənˈtɹoʊl"), ("colour", "ˈkʌlɚ"), ("figure", "ˈfɪɡjɚ"), ("schedule", "ˈskɛdʒul"), ("purr", "ˈpɝ"),
    # ⟨-ary -ory⟩ keep a full vowel
    ("military", "ˈmɪlətɛɹi"), ("secretary", "ˈsɛkɹətɛɹi"), ("dictionary", "ˈdɪkʃənɛɹi"), ("category", "ˈkætəɡɔɹi"),
]
KRIO = [("gi", "ɡi"), ("dis", "dis"), ("una", "una"), ("ples", "ples"), ("bigin", "biɡĩ"), ("bɔmb", "bɔ̃mb")]


@pytest.mark.parametrize(("lang", "word", "ipa"), [
    *(("en-GB", *row) for row in BRITISH), *(("en-US", *row) for row in AMERICAN), *(("kri", *row) for row in KRIO),
    *((lang, "castle", "ˈkæsəl") for lang in ("en-CA", "en-GB-x-scotland")),
    *((lang, word, ipa) for lang in ("en-CA", "en-IE", "en-GB-x-scotland") for word, ipa in [
        ("sarcasm", "ˈsɑːɹkæzəm"), ("george", "ˈdʒɔːɹdʒ"), ("yourself", "jɔːɹˈsɛlf"), ("past", "ˈpæst"),
        ("answer", "ˈænsəɹ"), ("suburb", "ˈsʌbɜːɹb"), ("labour", "ˈleɪbəɹ"), ("secure", "sɪˈkjʊəɹ"),
    ]),
    *((lang, "grandma", "ˈɡɹænmɑː") for lang in ("en-CA", "en-GB-x-scotland")),
])
def test_word(lang, word, ipa):
    assert G2P(lang).transcribe_word(word) == ipa


def test_krio_holds_no_rule_of_english():
    """The phonemic spelling of Krio has one value for each letter, so no English spelling rule applies."""
    assert not [rule.id for rule in get("kri").allophone_rules if rule.id.startswith("EN_")]


@pytest.mark.parametrize("word, gb, us", [
    # Jones 1919, pp. 5, 21, 133, 208, 287
    ("adolescent", "ˌædəˈlɛsənt", "ˌædəˈlɛsənt"),
    ("arithmetic", "əˈɹɪθmətɪk", "əˈɹɪθmətɪk"),
    ("eugenia", "juːˈdʒiːniə", "juˈdʒiniə"),
    ("intrepid", "ɪnˈtɹɛpɪd", "ɪnˈtɹɛpɪd"),
    ("peru", "pəˈɹuː", "pəˈɹu"),
    ("pertaining", "pəˈteɪnɪŋ", "pɚˈteɪnɪŋ"),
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
