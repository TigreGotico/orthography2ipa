"""``stress.marked_vowel_is_nucleus`` is an opt-in of the spec.

Russian sets it: every vowel letter is a nucleus (Kamalova, KFU lecture 6,
p. 3: «Максимально звучными в русском языке являются гласные, они и бывают
слогообразующими»; MSU, Современный русский язык. Фонетика, §28 item 6:
«В русском языке нет дифтонгов»).

Greek writes a vowel digraph (⟨ου ει αι ευ⟩) with the tonos on its second
letter, and the digraph is one syllable. Greek does not set the key, so the
tonos on the second letter of a digraph names the digraph, as before. The
forms below put the stress on the syllable the tonos is written in; the WikiPron
Greek rows (``ell_grek_broad``) give the segments: ούτως [u t o s], ψεύτικος
[p s e f t i k o s], μουσείο [m u s i o].
"""
from __future__ import annotations

import pytest

from orthography2ipa import G2P, get

GREEK = [
    ("ακούω", "aˈkuo"),
    ("ούτως", "ˈutos"),
    ("ψεύτικος", "ˈpseftikos"),
    ("μουσείο", "muˈsio"),
]


@pytest.mark.parametrize("word, expected", GREEK)
def test_greek_digraph_with_tonos_stays_one_syllable(word, expected):
    assert G2P("el").transcribe_word(word) == expected


def test_only_russian_opts_in():
    assert get("ru").stress.marked_vowel_is_nucleus is True
    assert get("el").stress.marked_vowel_is_nucleus is False
