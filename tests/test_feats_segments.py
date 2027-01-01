"""Feature vectors of affricates, apical and laminal sibilants, and [ɦ].

Expected values follow the feature definitions in the module docstring and the
IPA chart (IPA Handbook, 1999; not consulted):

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


@pytest.mark.parametrize("affricate, fricative", [
    ("t͡ɕ", "ɕ"), ("tɕ", "ɕ"), ("d͡ʑ", "ʑ"), ("ʈ͡ʂ", "ʂ"), ("ɖʐ", "ʐ"),
    ("p͡f", "f"), ("pf", "f"), ("b͡v", "v"), ("p͡ɸ", "ɸ"), ("t̠ʃ", "ʃ"),
    ("t͡θ", "θ"), ("t͡ɬ", "ɬ"), ("d͡ɮ", "ɮ"), ("c͡ç", "ç"), ("k͡x", "x"),
    ("kx", "x"), ("q͡χ", "χ"), ("t͡ɕː", "ɕː"), ("p͡fʲ", "fʲ"), ("ts̺", "s̺"),
])
def test_every_affricate_differs_from_its_fricative(affricate, fricative):
    vec = vectorize_phones(affricate)
    assert vec[CONTINUANT] is False
    assert vec[DELAYED_RELEASE] is True
    assert phonetic_distance(affricate, fricative) > 0.0


@pytest.mark.parametrize("cluster", ["ps", "ks", "th", "tv"])
def test_a_cluster_is_not_an_affricate(cluster):
    assert vectorize_phones(cluster)[DELAYED_RELEASE] is False


@pytest.mark.parametrize("long, short, fricative", [
    ("tʃː", "tʃ", "ʃ"), ("t͡ɕː", "t͡ɕ", "ɕ"), ("p͡fː", "p͡f", "f"),
])
def test_length_costs_less_than_the_stop_part(long, short, fricative):
    assert phonetic_distance(long, short) < phonetic_distance(short, fricative)


@pytest.mark.parametrize("apical, plain", [("s̺", "s"), ("z̺", "z")])
def test_apical_mark_has_a_small_cost(apical, plain):
    assert phonetic_distance(apical, plain) == pytest.approx(1 / 16)


def test_apical_and_laminal_are_further_apart_than_either_from_plain():
    contrast = phonetic_distance("s̺", "s̻")
    assert contrast > phonetic_distance("s̺", "s")
    assert contrast > phonetic_distance("s̻", "s")


@pytest.mark.parametrize("phone", ["", "\u0361", "\u035c"])
def test_a_phone_without_a_letter_raises(phone):
    with pytest.raises(ValueError, match="empty"):
        vectorize_phones(phone)
