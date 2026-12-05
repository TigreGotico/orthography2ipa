"""rescorer — the lattice rescoring seam.

A rescorer re-costs, reorders, adds, drops or deletes the candidates of one
lattice slot, as a pure function of the slot and its :class:`RescoreContext`.
It runs after branch resolution and before beam path selection, over the fully
resolved lattice, so a list of rescorers applies in order and each sees the
output of the one before. The allophone pass is a rescorer.

An empty return deletes the slot. ``context.syll_idx``, ``stressed_syll_idx``
and ``is_stressed`` are ``None`` on the standalone tokenizer path, which has no
stress detection, so a rescorer that needs stress guards for ``None``.
Design and examples: ``docs/engine/lattice.md``.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import (
    TYPE_CHECKING, Iterable, List, Optional, Sequence, Tuple, Union,
)

if TYPE_CHECKING:  # avoid an import cycle with phonetok
    from orthography2ipa.phonetok import (
        Candidate, GraphemeContext, SegmentSlot,
    )

__all__ = [
    "LatticeRescorer",
    "RescoreContext",
    "normalize_rescorers",
    "apply_rescorers",
]


@dataclass(frozen=True, slots=True)
class RescoreContext:
    """Everything a :class:`LatticeRescorer` sees about one slot's context.

    A rescorer is a **pure function** of the slot it is handed and this
    context — it holds no global state, so it is trivially testable and
    composable. All the neighbour views describe the lattice *as resolved
    before this rescorer ran* (or, in a composed chain, as left by the
    previous rescorer); a rescorer therefore reasons over stable
    candidates rather than a half-selected beam path.
    """

    slot: "SegmentSlot"
    """The slot being rescored, with its current (pre-this-rescorer)
    candidates."""

    index: int
    """Zero-based position of this slot among the word's GRAPHEME slots."""

    slots: Sequence["SegmentSlot"]
    """All GRAPHEME slots **of the current word**, in surface order, so
    ``slots[index] is slot``. Word-local on both the engine and the
    standalone tokenizer path — a rescorer scanning ``slots`` or doing
    word-relative arithmetic on ``index`` never crosses a word boundary."""

    grapheme: "GraphemeContext"
    """The B1 context view for this grapheme: word-local ``prev``/``next``
    grapheme access and ``is_vowel``/``is_consonant``/``is_front``/
    ``is_back`` predicates (single source of truth =
    :mod:`orthography2ipa.vowels`)."""

    syll_idx: Optional[int] = None
    """Syllable index of this grapheme, or ``None`` when the entry path has
    no stress context (the standalone tokenizer)."""

    stressed_syll_idx: Optional[int] = None
    """Index of the stressed syllable of the word, or ``None`` when
    unavailable (standalone tokenizer)."""

    syll_indices: Optional[Sequence[int]] = None
    """Syllable index of every slot of the word, aligned with ``slots``, or
    ``None`` when the entry path has no stress context (the standalone
    tokenizer)."""

    # ─── neighbour convenience (word-local, honouring word boundaries) ──

    @property
    def prev_slot(self) -> Optional["SegmentSlot"]:
        """The resolved slot immediately before this one *within the same
        word*, or ``None`` at a word start **or when an earlier rescorer in
        the chain emptied (deleted) that neighbour**. A returned slot always
        has candidates, so ``context.prev_slot.top`` is safe; composed
        rescorers must handle ``None`` here exactly as at a word edge."""
        if self.grapheme.prev is None or self.index == 0:
            return None
        prev = self.slots[self.index - 1]
        return prev if prev.candidates else None

    @property
    def next_slot(self) -> Optional["SegmentSlot"]:
        """The resolved slot immediately after this one *within the same
        word*, or ``None`` at a word end **or when an earlier rescorer in
        the chain emptied (deleted) that neighbour**. A returned slot always
        has candidates, so ``context.next_slot.top`` is safe; composed
        rescorers must handle ``None`` here exactly as at a word edge."""
        if self.grapheme.next is None or self.index + 1 >= len(self.slots):
            return None
        nxt = self.slots[self.index + 1]
        return nxt if nxt.candidates else None

    @property
    def is_word_initial(self) -> bool:
        """True if this is the first grapheme of its word."""
        return self.grapheme.prev is None

    @property
    def is_word_final(self) -> bool:
        """True if this is the last *pronounced* grapheme of its word.

        Not merely the last grapheme: a word-final silent letter emits nothing,
        so the consonant before it is what a listener hears at the word's end. A
        rule keyed on ``word_final`` — final devoicing, above all — must fire on
        that consonant. French *grande* ends [ɡʁɑ̃d]→[ɡʁɑ̃t] over a mute ⟨e⟩;
        Walloon *rodje* likewise. Counting the mute ⟨e⟩ as the last grapheme
        hid the devoicing from every one of them.

        So this is true when every later grapheme in the word is silent — none
        of them can emit a non-empty candidate.
        """
        if self.grapheme.next is None:
            return True
        return all(
            self._slot_is_silent(self.slots[j])
            for j in range(self.index + 1, len(self.slots))
        )

    @staticmethod
    def _slot_is_silent(slot: "SegmentSlot") -> bool:
        """True when a slot's chosen reading emits nothing — a silent letter.

        Read off the top candidate, not the whole list: a word-final ⟨e⟩ carries
        the empty reading *and* its ordinary ⟨ɛ/ə⟩, and the positional table has
        already ranked the silence first. What matters for word-finality is what
        the slot actually contributes, which is its top."""
        return not slot.candidates or slot.top.ipa == ""

    @property
    def is_stressed(self) -> Optional[bool]:
        """Whether this grapheme sits in the stressed syllable.

        ``None`` when stress context is unavailable (standalone tokenizer);
        a rescorer needing stress must guard for ``None``.
        """
        if self.stressed_syll_idx is None or self.syll_idx is None:
            return None
        return self.syll_idx == self.stressed_syll_idx


class LatticeRescorer(ABC):
    """A pure, composable re-costing pass over one lattice slot.

    :meth:`rescore` returns the slot's new candidate list. Returning ``candidates`` unchanged
    is a no-op, and an empty sequence deletes the slot. The beam re-sorts the result by
    ``(cost, ipa)``, so a rescorer promotes a candidate by lowering its cost. It runs the same
    way on the tokenizer beam and the engine, except that ``context.is_stressed`` and the
    syllable fields are ``None`` on the tokenizer path. Keep it free of global state.

        class CBeforeFront(LatticeRescorer):
            def rescore(self, slot, context):
                nxt = context.grapheme.next
                if slot.grapheme == "c" and nxt and nxt.is_front:
                    return [Candidate("s", 0.0)] + [c for c in slot.candidates if c.ipa != "s"]
                return slot.candidates
    """

    @abstractmethod
    def rescore(
        self, slot: "SegmentSlot", context: RescoreContext,
    ) -> Sequence["Candidate"]:
        """Return the re-costed candidates for *slot*.

        Must be a pure function of *slot* and *context*. Return the
        existing candidates for a no-op, a new list to re-cost/reorder/
        add/remove, or an empty sequence to delete the slot.
        """
        raise NotImplementedError


# A rescorer argument: nothing, one rescorer, or an ordered collection.
RescorerArg = Union[None, LatticeRescorer, Iterable[LatticeRescorer]]


def normalize_rescorers(rescorer: RescorerArg) -> Tuple[LatticeRescorer, ...]:
    """Coerce the public ``rescorer=`` argument to an ordered tuple.

    Accepts ``None`` (→ empty tuple, the default byte-identical path), a
    single :class:`LatticeRescorer`, or any iterable of them (applied in
    iteration order). Raises :class:`TypeError` on anything else.
    """
    if rescorer is None:
        return ()
    if isinstance(rescorer, LatticeRescorer):
        return (rescorer,)
    out: List[LatticeRescorer] = []
    for r in rescorer:
        if not isinstance(r, LatticeRescorer):
            raise TypeError(
                f"rescorer entries must be LatticeRescorer, got {type(r)!r}")
        out.append(r)
    return tuple(out)


def apply_rescorers(
    slots: Sequence["SegmentSlot"],
    contexts: Sequence["GraphemeContext"],
    rescorers: Sequence[LatticeRescorer],
    *,
    syll_for_token: Optional[Sequence[int]] = None,
    stressed_syll_idx: Optional[int] = None,
) -> List["SegmentSlot"]:
    """Apply *rescorers* in order to every slot, returning new slots.

    *slots* are the resolved slots, aligned 1:1 with the grapheme views *contexts*. The
    slots are cut into word runs (a grapheme with ``ctx.prev is None`` begins a word), and
    each :class:`RescoreContext` gets only the slots of its own word and a word-local
    ``index``. For each rescorer in order, every slot is rebuilt from the returned
    candidates, re-sorted by ``(cost, ipa)``, so the next rescorer sees the output of the
    previous one. An empty return leaves a slot with empty ``candidates``, which the caller
    treats as deleted, and a later rescorer sees it as ``None`` through
    :attr:`RescoreContext.prev_slot` and :attr:`~RescoreContext.next_slot`. It never
    mutates *slots* and holds no state.
    """
    from orthography2ipa.phonetok import SegmentSlot

    n = len(contexts)
    # Word-run boundaries from the word-local contexts: a grapheme with no
    # word-local predecessor starts a new run.
    runs: List[Tuple[int, int]] = []
    start = 0
    for i in range(1, n):
        if contexts[i].prev is None:
            runs.append((start, i))
            start = i
    if n:
        runs.append((start, n))

    current: List["SegmentSlot"] = list(slots)
    for rescorer in rescorers:
        rescored: List["SegmentSlot"] = list(current)
        for run_start, run_end in runs:
            local = current[run_start:run_end]
            run_sylls = (syll_for_token[run_start:run_end]
                         if syll_for_token is not None else None)
            for local_idx, slot in enumerate(local):
                gi = run_start + local_idx
                ctx = RescoreContext(
                    slot=slot,
                    index=local_idx,
                    slots=local,
                    grapheme=contexts[gi],
                    syll_idx=(syll_for_token[gi]
                              if syll_for_token is not None else None),
                    stressed_syll_idx=stressed_syll_idx,
                    syll_indices=run_sylls,
                )
                new_cands = rescorer.rescore(slot, ctx)
                if new_cands is slot.candidates:
                    continue
                ordered = tuple(
                    sorted(new_cands, key=lambda c: (c.cost, c.ipa)))
                rescored[gi] = SegmentSlot(
                    grapheme=slot.grapheme,
                    span=slot.span,
                    candidates=ordered,
                )
        current = rescored
    return current
