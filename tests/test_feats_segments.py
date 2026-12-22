"""Feature vectors of affricates, apical and laminal sibilants, and [ɦ].

Expected values follow the feature definitions in the module docstring and the
IPA chart (IPA Handbook, 1999):

* An affricate is a stop with a fricative release: [-continuant,
  +delayed_release], with the place and voicing of its fricative part.
* [ɦ] is the voiced glottal fricative.
* The apical diacritic ◌̺ marks [-distributed] and the laminal ◌̻ marks
  [+distributed] (Hayes, *Introductory Phonology*, 2009; edition not
  consulted).
"""
import pytest

from orthography2ipa.feats import phone_features, phonetic_distance, vectorize_phones

CONTINUANT, DELAYED_RELEASE, VOICE, DISTRIBUTED = 3, 4, 8, 13


@pytest.mark.parametrize("tied, fricative", [
    ("t͡ʃ", "ʃ"), ("d͡ʒ", "ʒ"), ("t͡s", "s"), ("d͡z", "z"),
    ("tʃ", "ʃ"), ("dʒ", "ʒ"), ("ts", "s"), ("dz", "z"),
])
def test_affricate_is_a_stop_with_the_fricative_place(tied, fricative):
    vec = vectorize_phones(tied)
    assert vec[CONTINUANT] is False
    assert vec[DELAYED_RELEASE] is True
    fric = phone_features[fricative]
    for i in range(len(vec)):
        if i not in (CONTINUANT, DELAYED_RELEASE):
            assert vec[i] == fric[i], f"{tied} feature {i}"


def test_tie_bar_does_not_change_the_affricate():
    assert vectorize_phones("t͡ʃ") == vectorize_phones("tʃ")
    assert vectorize_phones("d͜ʒ") == vectorize_phones("dʒ")


def test_affricate_is_nearer_its_parts_than_a_vowel():
    assert phonetic_distance("t͡ʃ", "ʃ") < 0.5
    assert phonetic_distance("t͡ʃ", "a") == 1.0


def test_a_listed_multi_symbol_phone_is_read_as_listed():
    assert vectorize_phones("tʃʼ") == tuple(phone_features["tʃʼ"])
    assert vectorize_phones("ᵐb") == tuple(phone_features["ᵐb"])


def test_breathy_glottal_fricative_is_voiced():
    assert phone_features["ɦ"][VOICE] is True
    assert phone_features["h"][VOICE] is False


@pytest.mark.parametrize("phone", ["s̺", "z̺", "ʃ̺"])
def test_apical_is_not_distributed(phone):
    assert vectorize_phones(phone)[DISTRIBUTED] is False


@pytest.mark.parametrize("phone", ["s̻", "z̻"])
def test_laminal_is_distributed(phone):
    assert vectorize_phones(phone)[DISTRIBUTED] is True


def test_apical_s_is_nearest_plain_s():
    others = ["ʃ", "z", "t", "θ", "ʂ"]
    assert all(phonetic_distance("s̺", "s") < phonetic_distance("s̺", o) for o in others)
