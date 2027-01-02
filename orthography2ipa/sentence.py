"""sentence: the utterance as ordered words.

:class:`SentenceLattice` holds the utterance as ordered :class:`WordSlot`
objects, with the phrase and utterance position of each word.
``G2P.sentence_lattice`` builds it. :class:`WordContext` is what a sandhi
plugin reads. Design and examples: ``docs/engine/lattice.md``.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING, Optional, Tuple

if TYPE_CHECKING:  # avoid an import cycle with phonetok / g2p
    from orthography2ipa.phonetok import SegmentSlot

__all__ = [
    "Position",
    "WordSlot",
    "SentenceLattice",
]


class Position(str, Enum):
    """Where a word sits inside a bounded span (a phrase, or the utterance).

    A *phrase* is a run of words bounded by pause punctuation
    (``.,;:!?…``) or the utterance edges — the same boundary the engine
    already marks as *pausal*. Position is computed for both the phrase span
    and the whole-utterance span (see :attr:`WordSlot.phrase_position` and
    :attr:`WordSlot.utterance_position`).

    :attr:`SOLE` is the degenerate span of length one — the word is at once
    initial and final (a one-word phrase, or a one-word utterance), so both
    :meth:`is_initial` and :meth:`is_final` are true.
    """

    INITIAL = "initial"
    """First of at least two words in the span (not the last)."""

    MEDIAL = "medial"
    """Neither first nor last — the span has ≥ 3 words and this is interior."""

    FINAL = "final"
    """Last of at least two words in the span (not the first)."""

    SOLE = "sole"
    """The only word in the span — both initial and final."""

    def is_initial(self) -> bool:
        """True at the start of the span (``INITIAL`` or ``SOLE``)."""
        return self in (Position.INITIAL, Position.SOLE)

    def is_final(self) -> bool:
        """True at the end of the span (``FINAL`` or ``SOLE``)."""
        return self in (Position.FINAL, Position.SOLE)


def span_position(index: int, start: int, end: int) -> Position:
    """The :class:`Position` of word *index* in the half-open span
    ``[start, end)``.

    ``start``/``end`` bound a phrase (or the utterance) in word indices.
    A length-one span yields :attr:`Position.SOLE`.
    """
    first = index == start
    last = index == end - 1
    if first and last:
        return Position.SOLE
    if first:
        return Position.INITIAL
    if last:
        return Position.FINAL
    return Position.MEDIAL


@dataclass(frozen=True)
class WordSlot:
    """One word's place in a :class:`SentenceLattice`.

    Carries the word's per-grapheme lattice (so a consumer sees its ranked
    candidates, not just the flattened string) alongside the position
    metadata that a cross-word rule needs.
    """

    surface: str
    """Orthographic surface form (after normalization), as split from input."""

    ipa: str
    """The word's IPA in isolation: after stress, before sandhi."""

    slots: Tuple["SegmentSlot", ...]
    """The word's pronunciation lattice — one
    :class:`~orthography2ipa.phonetok.SegmentSlot` per GRAPHEME, in surface
    order, with ranked ``(ipa, cost)`` candidates (the engine-context
    lattice, identical to :meth:`~orthography2ipa.g2p.G2P.ipa_lattice`). Empty
    for a lexicon-``word_exceptions`` override or an all-unmapped word."""

    index: int
    """Zero-based position of this word in the utterance."""

    phrase_position: Position
    """This word's :class:`Position` within its punctuation-bounded phrase."""

    utterance_position: Position
    """This word's :class:`Position` within the whole utterance."""

    pausal: bool = False
    """The word stands immediately before a pause (pause punctuation or the
    end of input) — i.e. it is phrase-final. Conditions e.g. Arabic pausal
    realisation. Equivalent to ``phrase_position.is_final()``."""

    @property
    def initial_slot(self) -> Optional["SegmentSlot"]:
        """The word's first lattice slot (its *onset* edge), or ``None`` when
        the word has no lattice. A cross-word rule reads this to inspect the
        next word's initial candidates from the boundary."""
        return self.slots[0] if self.slots else None

    @property
    def final_slot(self) -> Optional["SegmentSlot"]:
        """The word's last lattice slot (its *coda* edge), or ``None`` when
        the word has no lattice. A cross-word rule reads this to inspect the
        previous word's final candidates from the boundary."""
        return self.slots[-1] if self.slots else None


@dataclass(frozen=True)
class SentenceLattice:
    """The whole utterance as an ordered list of :class:`WordSlot`.

    The sentence-scope analogue of the per-word lattice: it exposes every
    word's ranked candidates **in order** with word boundaries and phrase /
    utterance position, so a consumer can reason over the entire utterance's
    search space rather than a flattened IPA string. Read via
    :meth:`~orthography2ipa.g2p.G2P.sentence_lattice`.
    """

    words: Tuple[WordSlot, ...]
    """The utterance's words, in surface order."""

    lang: str = ""
    """The resolved canonical language code used."""

    @property
    def ipa(self) -> str:
        """The utterance IPA — each word's :attr:`WordSlot.ipa` joined with
        spaces (skipping empties). This is the *pre-sentence-rescore*,
        *pre-sandhi* reading; it matches
        :meth:`~orthography2ipa.g2p.G2P.transcribe` only when no sentence
        rescorer and no spec ``sandhi_rules`` apply."""
        return " ".join(w.ipa for w in self.words if w.ipa)

    def __len__(self) -> int:
        return len(self.words)

    def __iter__(self):
        return iter(self.words)

    def __getitem__(self, i: int) -> WordSlot:
        return self.words[i]


@dataclass(frozen=True)
class WordContext:
    """Context for a word in a sentence, enabling sandhi/liaison.

    All fields default so existing call sites keep working; engines
    populate as much as they know.
    """

    prev_word_ipa: Optional[str] = None
    """IPA of the preceding word, if already transcribed."""

    next_word_ipa: Optional[str] = None
    """IPA of the following word, if already transcribed."""

    is_pausal: bool = False
    """The word stands before a pause — punctuation or end of input.

    Pausal position conditions e.g. Arabic tanwīn suppression and
    tāʾ marbūṭa realisation."""

    is_sentence_initial: bool = False
    """The word opens the sentence (conditions e.g. hamzat al-waṣl)."""

    prev_word: Optional[str] = None
    """Orthographic form of the preceding word."""

    next_word: Optional[str] = None
    """Orthographic form of the following word."""

    is_sentence_final: bool = False
    """The word closes the sentence."""

    word_index: int = 0
    """Zero-based position of the word in the sentence."""

    word_count: int = 1
    """Total number of words in the sentence."""

    lang: Optional[str] = None
    """Resolved BCP-47 code the transcription was requested for —
    lets a multi-dialect plugin pick the right variety."""
