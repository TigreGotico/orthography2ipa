"""A written stress mark on the second vowel of a vowel pair places the stress.

Russian writes every vowel letter as a nucleus of its own: two adjacent vowel
letters are always two syllables. ``stress.split_vowel_runs`` says so, because
a spec that lists no diphthong would otherwise merge a vowel run into one
nucleus, and the combining acute (U+0301) on the second vowel named a syllable
that did not exist.

Expected forms follow the WikiPron Russian rows (``rus_cyrl_narrow``): мои
[m ɐ i], стои́т [s t ɐ i t], сто́ит [s t o ɪ t], наука [n ɐ u k ə], молоко
[m ə ɫ ɐ k o], война [v ɐ j n a], бой [b o j], май [m a j]. The rows carry no
stress mark, so the mark falls on the vowel the input marks.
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


@pytest.mark.parametrize("word, expected", MARKED)
def test_mark_on_second_vowel_of_a_pair(word, expected):
    assert G2P("ru").transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", CONTROLS)
def test_mark_outside_a_vowel_pair_is_unchanged(word, expected):
    assert G2P("ru").transcribe_word(word) == expected


def test_minimal_pair_differs_only_by_the_mark_position():
    g2p = G2P("ru")
    first = g2p.transcribe_word("сто" + ACUTE + "ит")
    second = g2p.transcribe_word("стои" + ACUTE + "т")
    assert (first, second) == ("ˈstoɪt", "stɐˈit")


def test_every_vowel_of_a_run_is_a_syllable():
    from orthography2ipa.stress import _syllables_for

    assert _syllables_for("наука", "ru") == ["на", "у", "ка"]
