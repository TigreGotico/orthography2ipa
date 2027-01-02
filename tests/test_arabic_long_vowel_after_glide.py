"""A bare yāʾ or wāw after a vowelled glide is a letter of prolongation.

Wright, A Grammar of the Arabic Language, 3rd ed., vol. I, §6, p. 9: the long
vowels ā, ī, ū "are indicated by placing the marks of the short vowels before
the letters ا, ي, and و" and the combinations kasra + yāʾ and ḍamma + wāw "must
always be pronounced ī and ū". A glide that carries its own vowel mark, or a
shadda, stays a consonant. The grapheme table consumes a vowelled glide together
with its vowel (َوِ, وُ), which left the next bare letter to read as a glide.
"""
import pytest

from orthography2ipa.g2p import G2P

AR = G2P("ar")


@pytest.mark.parametrize("word,expected", [
    ("طَوِيل", "tˤɑˈwiːl"),
    ("دَاوُود", "daːˈwuːd"),
    ("وِيل", "ˈwiːl"),
    ("يُوسُف", "ˈjuːsuf"),
    ("وُجُود", "wuˈdʒuːd"),
    ("يَوْم", "ˈjawm"),
    ("بَيْت", "ˈbajt"),
    ("قَوِيّ", "qaˈwijj"),
    ("دُوَل", "ˈduwal"),
    ("سَيِّد", "ˈsajjid"),
    ("نَوِيَ", "ˈnawija"),
])
def test_ar(word, expected):
    assert AR.transcribe(word) == expected


@pytest.mark.parametrize("code,word,expected", [
    ("arz-EG", "طَوِيل", "tˤaˈwiːl"),
    ("afb-AE", "طَوِيل", "tˤɑˈwiːl"),
    ("ar-SA", "طَوِيل", "tˤɑˈwiːl"),
    ("arz-EG", "دَاوُود", "daːˈwuːd"),
])
def test_dialects(code, word, expected):
    assert G2P(code).transcribe(word) == expected
