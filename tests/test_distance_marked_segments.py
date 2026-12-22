"""segment_distance prices a tone mark and a syllabic mark as a feature, not as an unknown symbol.

Weights come from the feature table in orthography2ipa.feats as multiples of 1/58:
consonant comparison total 47/58, vowel comparison total 35/58, every other compared feature 1/58 or 2/58.
"""
import pytest

import orthography2ipa
from orthography2ipa.distance import segment_distance
from orthography2ipa.feats import _is_vowel_phone

# Real outputs of specs: tone-marked vowels of dga, syllabic consonants of ak and ii.
MARKED = [
    ("á", "a"), ("é", "e"), ("í", "i"), ("ó", "o"), ("ú", "u"),
    ("à", "a"), ("ê", "e"), ("ɛ́", "ɛ"), ("ɔ̀", "ɔ"),
    ("m̩", "m"), ("n̩", "n"), ("l̩", "l"), ("r̩", "r"),
]


def test_marked_segments_occur_in_the_specs():
    dga = {g for ipa in orthography2ipa.get("dga").graphemes.values() for g in ipa}
    ak = set(orthography2ipa.get("ak").phonemes) | set(orthography2ipa.get("ii").phonemes)
    for marked, _ in MARKED:
        assert marked in dga | ak, marked


@pytest.mark.parametrize("marked,base", MARKED)
def test_marked_segment_is_never_maximal_against_its_base(marked, base):
    assert segment_distance(marked, base) < 0.2
    assert segment_distance(marked, base) == segment_distance(base, marked)


@pytest.mark.parametrize("marked,base", MARKED[:9])
def test_tone_costs_nothing(marked, base):
    # Tone is suprasegmental: the base keeps all of its features, so the
    # distance is the 0.0 of identical segments.
    assert segment_distance(marked, base) == 0.0


def test_tone_is_closer_than_a_vowel_contrast():
    # a and e differ in low and back, 2/58 each: (4/58) / (35/58) = 4/35.
    assert segment_distance("a", "e") == pytest.approx(4 / 35)
    assert 0.0 == segment_distance("á", "a") < segment_distance("a", "e")


@pytest.mark.parametrize("base", ["m", "n", "l", "r"])
def test_syllabic_mark_is_one_feature_flip(base):
    # One flip of the syllabic feature at the uniform weight 1/23,
    # on the consonant scale: 2 * (1/23) / (47/58) = 116 / 1081.
    assert segment_distance(base + "̩", base) == pytest.approx(116 / 1081)


def test_syllabic_mark_is_closer_than_a_place_contrast():
    # m and n differ in strident (1/58), coronal (2/58), distributed (1/58) and
    # labial (2/58): 2 * (6/58) / (47/58) = 12/47.
    assert segment_distance("m", "n") == pytest.approx(12 / 47)
    assert segment_distance("m̩", "m") < segment_distance("m", "n")


def test_syllabic_consonant_keeps_its_place():
    assert segment_distance("m̩", "n̩") == segment_distance("m", "n")


def test_unknown_base_stays_maximal():
    assert segment_distance("ℵ", "p") == 1.0
    assert segment_distance("ℵ́", "p") == 1.0
    with pytest.raises(ValueError):
        segment_distance("ℵ́", "p", strict=True)


@pytest.mark.parametrize("phone", [
    "o̞", "e̞ː", "ä", "ă", "ṳ", "ḛ", "a̰", "i̤", "ɯ̽", "aˑ", "e̘", "ʊ̙", "ɔ́", "ã́", "ɛ̃́",
])
def test_vowel_with_a_mark_is_a_vowel(phone):
    # A vowel symbol stays a vowel under any combining mark.
    assert _is_vowel_phone(phone)


@pytest.mark.parametrize("phone", ["m̩", "ɹ̩"])
def test_syllabic_consonant_is_a_syllable_nucleus(phone):
    assert _is_vowel_phone(phone)


def test_laminal_mark_costs_one_feature():
    # The distributed weight is 1/58 on a consonant scale of 47/58, doubled.
    assert segment_distance("s̻", "s") == pytest.approx(2 / 47)


def test_apical_mark_adds_nothing_to_a_non_distributed_base():
    assert segment_distance("s̺", "s") == 0.0


def test_dental_mark_is_outside_the_table():
    assert segment_distance("s̪", "s") == 1.0


@pytest.mark.parametrize("marked,base", [("o̞", "o"), ("ä", "a"), ("i̤", "i"), ("e̘", "e"), ("ḛ", "e")])
def test_quality_and_phonation_marks_cost_one_flip(marked, base):
    # One flip at the uniform weight 1/23 on the vowel scale:
    # (1/23) / (35/58) = 58/805.
    assert segment_distance(marked, base) == pytest.approx(58 / 805)


def test_quality_mark_is_between_zero_and_a_vowel_contrast():
    # o and u differ in 2 features of 2/58 each: 4/35 = 0.1143 > 58/805 = 0.0720.
    assert 0.0 < segment_distance("o̞", "o") < segment_distance("o", "u")
    assert segment_distance("o", "u") == pytest.approx(4 / 35)
    # a and e differ by 4/35 as well.
    assert 0.0 < segment_distance("ä", "a") < segment_distance("a", "e")


def test_a_string_without_a_base_phone_is_not_a_phone():
    # Tone letters and marks alone name no segment: the feature table raises,
    # so the vowel test answers False and the inventory skips them.
    from orthography2ipa.feats import vectorize_phones
    for text in ("˥˥", "ː˥", "́"):
        with pytest.raises(ValueError):
            vectorize_phones(text)
        assert _is_vowel_phone(text) is False


def test_phoneme_inventory_of_ycl_keeps_125_tokens():
    from orthography2ipa.inventory import phoneme_inventory
    assert len(phoneme_inventory(orthography2ipa.get("ycl"))) == 125


def test_a_marked_affricate_stays_a_stop():
    from orthography2ipa.vowels import SONORITY_STOP, SONORITY_UNKNOWN, sonority_class
    assert sonority_class("t̠ʃ") == SONORITY_STOP
    assert sonority_class("d̠ʒ") == SONORITY_STOP
    assert sonority_class("˥˥") == SONORITY_UNKNOWN
