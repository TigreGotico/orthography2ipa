"""allophony — IPA segmentation and the atoms of the allophone rules.

A spec declares an ordered list of :class:`~orthography2ipa.types.AllophoneRule`
objects, which are pure-data ``phoneme → surface`` rewrites keyed on phonological
context. The IR compiler and the interpreter apply them; this module holds the
segmentation that they share. See ``docs/engine/allophony.md``.
"""
from __future__ import annotations

import unicodedata
from functools import lru_cache
from typing import List, Optional, Sequence, Tuple

from orthography2ipa.types import AllophoneRule

__all__ = [
    "segment_ipa",
]


def _is_modifier(ch: str) -> bool:
    """Whether *ch* attaches to the preceding IPA base character.

    Combining marks (tense ◌͈, unreleased ◌̚, nasal ◌̃), modifier letters
    (ʰ ʲ ˠ ː) and modifier symbols never start a segment of their own.
    """
    return bool(unicodedata.combining(ch)) or \
        unicodedata.category(ch) in ("Lm", "Sk")


def segment_ipa(ipa: str, atoms: Sequence[str] = ()) -> List[str]:
    """Split an IPA candidate string into phoneme-sized segments.

    *atoms* — multi-character phonemes the caller cares about (affricates
    like ``tɕ``, rule targets/surfaces), in any order. The longest match
    wins, so ``tɕʰ`` is one segment, never ``t`` + ``ɕʰ``. Everything
    else groups as one base character plus its trailing modifiers. A
    single-phoneme string round-trips to itself, so single-segment slots
    stay whole.
    """
    segments: List[str] = []
    i, n = 0, len(ipa)
    while i < n:
        seg = _match_atom(ipa, i, atoms)
        if seg is None:
            j = i + 1
            while j < n and _is_modifier(ipa[j]):
                j += 1
            seg = ipa[i:j]
        segments.append(seg)
        i += len(seg)
    return segments


def _match_atom(ipa: str, start: int, atoms: Sequence[str]) -> Optional[str]:
    """The longest *atom* starting at *start*, or ``None``.

    The order of *atoms* does not matter: ``t`` listed before ``tʃ`` still
    yields ``tʃ``. An atom only matches when not immediately followed by a
    modifier — ``k`` must not steal the base of ``k͈`` (tense) or ``kʰ``
    (aspirated), which are different phonemes.
    """
    node = _atom_trie(tuple(atoms))
    longest = None
    n = len(ipa)
    for end in range(start, n):
        node = node.get(ipa[end])
        if node is None:
            break
        if "" in node and not (end + 1 < n and _is_modifier(ipa[end + 1])):
            longest = node[""]
    return longest


@lru_cache(maxsize=256)
def _atom_trie(atoms: Tuple[str, ...]) -> dict:
    root: dict = {}
    for atom in atoms:
        if atom:
            node = root
            for c in atom:
                node = node.setdefault(c, {})
            node[""] = atom
    return root


def _applied(rule: AllophoneRule, ipa: str) -> str:
    """What *ipa* becomes when *rule* fires: a rewrite or an insertion."""
    return ipa + rule.append if rule.append else rule.surface


def _rule_atoms(rules: Sequence[AllophoneRule]) -> Tuple[str, ...]:
    """Every multi-character phoneme the rules mention, longest first.

    These are the segmentation atoms: a rule about ``tɕ`` must see ``tɕ``
    as one segment, never ``t`` + ``ɕ``. Single characters segment
    naturally and need no atom entry.
    """
    atoms = set()
    for rule in rules:
        atoms.update(rule.phonemes or ())
        atoms.update(rule.preceded_by_phoneme or ())
        atoms.update(rule.followed_by_phoneme or ())
        atoms.update(rule.preceded_by_phoneme_2 or ())
        atoms.update(rule.followed_by_phoneme_2 or ())
        atoms.update(rule.followed_by_phoneme_3 or ())
        atoms.update(rule.preceded_by_surface_phoneme_2 or ())
        if rule.surface:
            atoms.add(rule.surface)
        if rule.append:
            atoms.add(rule.append)
    return tuple(sorted((a for a in atoms if len(a) > 1),
                        key=len, reverse=True))
