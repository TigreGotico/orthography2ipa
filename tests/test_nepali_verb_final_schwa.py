"""Nepali final schwa on verb forms and a few cited headwords.

Turner, A Comparative and Etymological Dictionary of the Nepali Language
(1931), Introduction p. xvii: a final virām is "generally confined to verbal
forms", and a noun's final -a "is no longer pronounced". Headwords with a
pronounced final -a: अब aba (p. 18), छ cha (p. 189), छैन chaina (p. 203),
जब jaba (p. 208), तर tara (p. 273).
"""
import pytest

from orthography2ipa import G2P


@pytest.mark.parametrize("word, expected", [
    ("अब", "ʌbʌ"),
    ("तर", "t̪ʌrʌ"),
    ("जब", "dzʌbʌ"),
    ("छ", "tsʰʌ"),
    ("छैन", "tsʰʌinʌ"),
    ("हुनेछ", "ɦunetsʰʌ"),
    ("हुँदैन", "ɦũd̪ʌinʌ"),
])
def test_nepali_final_schwa_kept(word, expected):
    assert G2P("ne").transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("घर", "ɡʱʌr"),
    ("काम", "käm"),
])
def test_nepali_noun_final_schwa_deleted(word, expected):
    assert G2P("ne").transcribe_word(word) == expected
