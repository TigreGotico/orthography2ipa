"""Emphatic backing reaches the /a/ of the alif-lām digraph ال in ``ar``.

Undiacritized ال reads as the article ``al``. The bare sun-letter article rules
make ``al`` one segment, so the backing rules for /a/ must name ``al`` too, or
the vowel next to an emphatic stays plain [a] (Watson 2002, ch. 'Emphasis').
The expected values are the recorded output of ``ar`` before the article rules.
"""
from __future__ import annotations

import pytest

from orthography2ipa.g2p import G2P


@pytest.fixture(scope="module")
def ar():
    return G2P("ar")


@pytest.mark.parametrize("word,expected", [
    ("أبطالاً", "ˈʔabtˤɑlan"),
    ("إتصالاً", "ˈʔitsˤɑlan"),
    ("صالحاً", "ˈsˤɑlħan"),
    ("صالحًا", "ˈsˤɑlħan"),
    ("طالباً", "ˈtˤɑlban"),
])
def test_alif_lam_after_an_emphatic_is_backed(ar, word, expected):
    assert ar.transcribe_word(word) == expected


@pytest.mark.parametrize("code", ["ary-MA", "aeb-TN"])
def test_maghrebi_lects_back_the_alif_lam_too(code):
    assert G2P(code).transcribe_word("صالحاً") == "ˈsˤɑlħan"


def test_lam_between_the_vowel_and_a_following_emphatic_blocks_backing(ar):
    assert ar.transcribe_word("مالط") == "ˈmaltˤ"


def test_alif_lam_away_from_an_emphatic_stays_plain(ar):
    assert ar.transcribe_word("كالب") == "ˈkalb"
