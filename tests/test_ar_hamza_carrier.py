"""Hamza on an alif or alif-kasra seat: the seat adds no vowel of its own.

Wright, A Grammar of the Arabic Language, 3rd ed., vol. I, §15, p. 16, calls
the hamza "a consonant, pronounced like the spiritus lenis", and §15 rem. c,
p. 17, writes it "between the elif and the vowel that accompanies it, or the
gèzma". So رَأْس is r-a-ʔ-s, with the jazma on the hamza, and مَسْأَلَة is
mas-ʔa-la ("mas-'alatun" in Wright). The expected strings below follow from
that text. They are not read back from the engine or from the arbtok
``HamzaCarrierRescorer`` that this data replaces. The word-final reading is
inferred from the same text and is rated partial in the spec.
"""
import pytest

from orthography2ipa.g2p import G2P

LECTS = [
    "arb", "ar", "ar-x-mashriqi", "ar-x-maghrebi", "ar-x-peninsul",
    "arz-EG", "ayn-YE-x-manakha", "aao", "shu-TD",
]


def plain(lang, word):
    return G2P(lang).transcribe(word).replace("ˈ", "").replace("ˌ", "")


@pytest.mark.parametrize("lang", LECTS)
@pytest.mark.parametrize("word,expected,why", [
    ("رَأْس", "raʔs", "Wright §15 example: seat with jazma is the bare consonant"),
    ("مَأْمُون", "maʔmuːn", "seat with jazma before a consonant"),
    ("مَأْكُول", "maʔkuːl", "seat with jazma, medial"),
    ("بَدَأْتُ", "badaʔtu", "seat with jazma before the subject suffix"),
    ("أَأْمُر", "ʔaʔmur", "initial seat with fatha, then seat with jazma"),
    ("نَبَأ", "nabaʔ", "word-final seat with no mark"),
    ("مُبْتَدَأ", "mubtadaʔ", "word-final seat with no mark"),
    ("مُبْتَدَأْ", "mubtadaʔ", "word-final seat with jazma"),
    ("بَدَأَ", "badaʔa", "a written fatha supplies the vowel"),
    ("سَأَلَ", "saʔala", "a written fatha supplies the vowel"),
    ("أَمِير", "ʔamiːr", "a written fatha supplies the vowel, initial"),
    ("مَسْأَلَة", "masʔala", "Wright §15 rem. d: mas-'alatun, not ma-salatun"),
    ("تَبْدَأُ", "tabdaʔu", "a written damma supplies the vowel"),
])
def test_alif_seat_adds_no_vowel(lang, word, expected, why):
    assert plain(lang, word) == expected, why


@pytest.mark.parametrize("lang", LECTS)
@pytest.mark.parametrize("word,expected", [
    ("مُؤْمِن", "muʔmin"),
    ("رَئِيس", "raʔiːs"),
    ("سُؤَال", "suʔaːl"),
])
def test_waw_and_ya_seats_are_unchanged(lang, word, expected):
    """The seats ؤ and ئ already read /ʔ/; the new rows leave them alone."""
    assert plain(lang, word) == expected


@pytest.mark.parametrize("lang", LECTS)
def test_one_letter_hamza_word_keeps_its_vowel(lang):
    assert plain(lang, "أ") == "ʔa"
