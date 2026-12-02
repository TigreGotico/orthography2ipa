"""A written stress mark on a vowel beside another vowel places the stress.

Russian writes every vowel letter as a syllable nucleus, and a stress mark
names the stressed vowel of the word: "Максимально звучными в русском языке
являются гласные, они и бывают слогообразующими" (Kamalova, KFU lecture 6,
p. 3), and "Russian has no diphthongs" (Kerek and Niemi 2009, Reading in a
Foreign Language 21(1), p. 7). A vowel with a written mark is therefore a
nucleus of its own. Unmarked vowel sequences keep their merged syllable until
a cited syllabification rule exists.

Expected forms follow the WikiPron Russian rows (``rus_cyrl_narrow``): мои
[m ɐ i], стоит [s t ɐ i t] and [s t o ɪ t], наука [n ɐ u k ə], молоко
[m ə ɫ ɐ k o], война [v ɐ j n a], бой [b o j], май [m a j]. The rows carry no
stress mark, so the mark falls on the vowel the input marks. The unmarked
forms in ``UNMARKED`` are the output of origin/dev before the change.
"""
from __future__ import annotations

import pytest

from orthography2ipa import G2P

ACUTE = "́"

MARKED = [
    ("мои" + ACUTE, "mɐˈi"),
    ("стои" + ACUTE + "т", "stɐˈit"),
    ("сто" + ACUTE + "ит", "ˈstoɪt"),
    ("нау" + ACUTE + "ка", "nɐˈukə"),
]

CONTROLS = [
    ("молоко" + ACUTE, "məɫɐˈko"),
    ("война" + ACUTE, "vɐjˈna"),
    ("бой", "ˈboj"),
    ("май", "ˈmaj"),
]

UNMARKED = [
    ("моя", "moˈja"),
    ("пауза", "ˈpauzə"),
    ("наука", "ˈnaukə"),
    ("мои", "ˈmoi"),
    ("стоит", "ˈstoit"),
]


@pytest.mark.parametrize("word, expected", MARKED)
def test_mark_beside_another_vowel(word, expected):
    assert G2P("ru").transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", CONTROLS)
def test_mark_outside_a_vowel_sequence_is_unchanged(word, expected):
    assert G2P("ru").transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", UNMARKED)
def test_unmarked_vowel_sequence_is_unchanged(word, expected):
    assert G2P("ru").transcribe_word(word) == expected


def test_minimal_pair_differs_only_by_the_mark_position():
    g2p = G2P("ru")
    first = g2p.transcribe_word("сто" + ACUTE + "ит")
    second = g2p.transcribe_word("стои" + ACUTE + "т")
    assert (first, second) == ("ˈstoɪt", "stɐˈit")
