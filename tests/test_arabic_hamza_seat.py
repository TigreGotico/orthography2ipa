"""Arabic hamza seats: the carrier letter is not a vowel.

The letters أ ؤ ئ are the hamza /ʔ/ written on a seat (alif, wāw, yāʾ). The
seat adds no sound of its own. When a sukūn follows, or when no vowel mark
follows at the end of the word, the hamza is the bare consonant /ʔ/.

The expected forms come from the arbtok ``HamzaCarrierRescorer`` tests
(arbtok tests/test_lattice.py and tests/test_msa_pausal.py), which were
written against Arabic grammars, not read back from this spec. Stress marks
are removed before the compare, because the arbtok pausal set has none.
"""
import pytest

from orthography2ipa.g2p import G2P

AR = G2P("ar")


def _plain(ipa):
    return ipa.replace("ˈ", "").replace("ˌ", "")


@pytest.mark.parametrize("word,expected", [
    ("تَأْثِير", "taʔˈθiːr"),
    ("نَبَأ", "ˈnabaʔ"),
])
def test_hamza_seat_with_stress(word, expected):
    assert AR.transcribe(word) == expected


@pytest.mark.parametrize("word,expected,why", [
    ("رَأْس", "raʔs", "alif seat + sukūn"),
    ("مَأْكُول", "maʔkuːl", "alif seat + sukūn, medial"),
    ("يَبْدَأ", "jabdaʔ", "final alif seat, no vowel mark"),
    ("يَلْجَأ", "jaldʒaʔ", "final alif seat, no vowel mark"),
    ("مُؤْمِن", "muʔmin", "wāw seat + sukūn"),
    ("مُؤْتَمَر", "muʔtamar", "wāw seat + sukūn"),
    ("سُؤَال", "suʔaːl", "wāw seat + fatḥa"),
    ("بِئْر", "biʔr", "yāʾ seat + sukūn"),
    ("جِئْتُ", "dʒiʔtu", "yāʾ seat + sukūn"),
    ("فِئَات", "fiʔaːt", "yāʾ seat + fatḥa"),
    ("مَسْأَلَة", "masʔala", "alif seat + fatḥa"),
    ("أَمِير", "ʔamiːr", "alif seat + fatḥa, initial"),
])
def test_hamza_seat_adds_no_vowel(word, expected, why):
    assert _plain(AR.transcribe(word)) == expected, why


@pytest.mark.parametrize("lang", ["ar", "arz-EG", "apc-LB", "ary-MA"])
def test_one_letter_hamza_word_keeps_its_vowel(lang):
    """The word_final /ʔ/ must not reach a one-letter أ; the lects inherit it."""
    assert G2P(lang).transcribe("أ") == "ˈʔa"
