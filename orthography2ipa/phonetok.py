"""phonetok — the token and lattice types, and the text rules the IR compiler reads.

The types (:class:`Token`, :class:`GraphemeContext`, :class:`IPAPath`,
:class:`Candidate`, :class:`SegmentSlot`) carry the results of the engine.
The constants and predicates are the input of :mod:`orthography2ipa.ir.compiler`.
Nothing here knows a language.
"""
from __future__ import annotations

import math
import re
import unicodedata
from dataclasses import dataclass
from enum import Enum, auto
from typing import Dict, FrozenSet, List, Optional, Sequence, Tuple

from orthography2ipa.ir import unidata
from orthography2ipa.vowels import (
    SYLLABIC_MARKS,
    grapheme_is_vowel,
    grapheme_vowel_axis,
    is_ipa_vowel,
    is_palatal_consonant,
    is_pharyngealized_consonant,
)

# ── Nasal carriers ──
# The combining tilde a coda ⟨m/n⟩ slot emits to nasalise the preceding
# vowel. It is a valid segment only when it lands on an ORAL vowel or a
# glide; on a consonant or a nasal nucleus it is invalid IPA.
_NASAL_TILDE = "̃"
_NASAL_CARRIERS = frozenset(
    # oral IPA vowels (deliberately excludes the precomposed nasal vowels
    # ã ẽ ĩ õ ũ and every combining mark, so a second tilde never stacks)
    "aeiou"
    "ɛɔəɨʉɯæɐʌɒœøɪʏʊɤɵɞɑɘɚɜɝɶy"
    # glides that legitimately carry a nasal offglide (nasal diphthongs
    # ɐ̃w̃ / ɐ̃j̃ from ⟨ão ãe õe⟩)
    "wjɥɰ"
)
#: Trailing suprasegmental marks that sit AFTER the vowel they modify and
#: must not be mistaken for the vowel itself when checking whether a
#: segment can carry the nasal tilde (``aː`` is a long ORAL vowel, not the
#: consonant-shaped thing ``"ː"`` looks like in isolation).
_LENGTH_MARKS = frozenset("ːˑ")


def _carrier_split_index(seg: str) -> int:
    """Index right after *seg*'s base vowel/glide character.

    Walks back over trailing length marks (``ː``/``ˑ``) and any other
    non-tilde combining diacritic (stress, breathiness, etc.), so a long
    or otherwise modified vowel like ``aː`` or ``a̤ː`` is split after its
    base vowel ``a``, not after the trailing mark. Returns ``0`` for an
    empty or all-diacritic segment.
    """
    j = len(seg)
    while j > 0 and (seg[j - 1] in _LENGTH_MARKS or
                      (seg[j - 1] != _NASAL_TILDE and
                       unicodedata.combining(seg[j - 1]))):
        j -= 1
    return j


def _carrier_tail(seg: str) -> str:
    """The character a following nasal tilde would actually attach to.

    See :func:`_carrier_split_index`. Returns ``""`` for an empty or
    all-diacritic segment.
    """
    j = _carrier_split_index(seg)
    return seg[j - 1] if j > 0 else ""


__all__ = [
    "TokenKind",
    "Token",
    "IPAPath",
    "Candidate",
    "SegmentSlot",
    "GraphemeContext",
    "TokenSequence",
    "flat_contexts",
    "slot_confidence",
    "lattice_confidence",
    "lower_str",
    "PAUSE_PUNCTUATION",
]


# ═══════════════════════════════════════════════════════════════════════════
# Arabic-script pre-tokenization normalization
# ═══════════════════════════════════════════════════════════════════════════
#
# Two normalizations run *before* grapheme matching for
# Arabic-script specs. Both are opt-in by script/spec so no other script is
# ever touched (Latin, Devanagari, … are byte-identical).
#
# 1. Presentation-form / ligature decomposition. The Arabic Presentation
#    Forms-A (U+FB50–U+FDFF) and Forms-B (U+FE70–U+FEFF) blocks hold
#    contextual glyph variants and ligatures — most importantly the four
#    lam-alif ligatures ﻻ/ﻷ/ﻵ/ﻹ (U+FEFB/FEF7/FEF5/FEF9), which decompose to
#    ل + ا/أ/آ/إ. These are *glyphs*, not letters: the base grapheme table
#    keys them on the canonical letters, so a bare ﻻ would otherwise
#    tokenize to nothing and yield an empty transcription. We NFKC-decompose
#    only codepoints inside those two blocks (leaving every other codepoint,
#    and every other script, untouched — a plain global NFKC would also fold
#    Latin ligatures, full-width forms, etc.).
# 2. Gemination (shadda, ّ U+0651). A consonant carrying shadda is a
#    geminate — it surfaces as a doubled/long consonant, and this holds for
#    the glides ي/و, which geminate as the consonants they are (Ryding 2005,
#    *A Reference Grammar of Modern Standard Arabic*, "Phonology and script",
#    doubling of consonants and the approximants/semivowels waaw & yaa,
#    pp. 15–16; Watson 2002, *The Phonology and Morphology of Arabic*, on MSA
#    gemination via shadda). We model it as a text-level transform: double
#    the base consonant and drop the shadda,
#    so downstream per-slot resolution sees two ordinary consonant slots
#    (surface e.g. عَمَّ → [ʕamma], not a length mark stranded on the vowel).
#    Both Unicode orderings of the mark cluster are handled: the canonical
#    consonant+shadda+harakat and the equally-valid consonant+harakat+shadda
#    (they render identically and NFC does not reorder them, since shadda
#    ccc=33 and the harakat ccc=27–32 are distinct non-zero classes).

def _arabic_script_letters() -> str:
    """Every letter of the Arabic script, across the blocks the specs draw on.

    A shadda geminates any consonant, and the Arabic script did not stop at yeh:
    the Perso-Arabic letters (پ چ ڤ گ, and the wider set behind Urdu, Pashto,
    Kurdish, Balochi and Kashmiri) are ordinary consonants in the specs that
    declare them. ``afb`` lists پ and ڤ among its own defining features.
    Selecting on the Unicode letter category rather than on a codepoint range
    keeps the class and the specs in step as either grows.
    """
    blocks = ((0x0600, 0x06FF),   # Arabic
              (0x0750, 0x077F),   # Arabic Supplement
              (0x0870, 0x089F),   # Arabic Extended-B
              (0x08A0, 0x08FF))   # Arabic Extended-A
    return "".join(chr(cp) for lo, hi in blocks for cp in range(lo, hi + 1)
                   if unidata.category(chr(cp)) == "Lo")


#: Arabic-script letters that a shadda geminates. Category-selected, so the
#: Perso-Arabic consonants are included; marks, digits and the modifier letters
#: U+06E5–U+06E6 are not.
_AR_LETTER = _arabic_script_letters()
#: Arabic short-vowel / nunation / sukun / superscript-alef marks that may
#: sit between a consonant and its shadda (or after it).
_AR_HARAKAT = "ً-ِْٰ"
_AR_SHADDA = "ّ"

# consonant + shadda + harakat  →  consonant consonant harakat
_AR_GEM_SHADDA_FIRST = re.compile(
    f"([{_AR_LETTER}]){_AR_SHADDA}([{_AR_HARAKAT}])"
)
# consonant + harakat + shadda  →  consonant consonant harakat
_AR_GEM_HARAKAT_FIRST = re.compile(
    f"([{_AR_LETTER}])([{_AR_HARAKAT}]){_AR_SHADDA}"
)
# consonant + shadda (no adjacent harakat, e.g. before a consonant / pause)
_AR_GEM_BARE = re.compile(f"([{_AR_LETTER}]){_AR_SHADDA}")


def expand_arabic_gemination(text: str) -> str:
    """Expand shadda gemination: double the carrying consonant, drop shadda.

    Handles both mark orderings, then any remaining bare shadda (gemination
    with no adjacent harakat). See the module block comment for the sources.
    """
    if _AR_SHADDA not in text:
        return text
    text = _AR_GEM_SHADDA_FIRST.sub(r"\1\1\2", text)
    text = _AR_GEM_HARAKAT_FIRST.sub(r"\1\1\2", text)
    text = _AR_GEM_BARE.sub(r"\1\1", text)
    return text


#: The private name stays for one stable cycle; arbtok imports it.
_expand_arabic_gemination = expand_arabic_gemination


# Gurmukhi gemination. The addak ੱ (U+0A71) is written after the vowel of the
# syllable before a geminate, but it doubles the consonant letter AFTER it
# (Unicode Standard, South and Central Asia-I, Gurmukhi: "U+0A71 GURMUKHI ADDAK
# is a special sign to indicate that the following consonant is geminate"; the
# ISCII-1991 spelling of ਪੱਗ pagg is <pa, ga, virama, ga>). Like the Arabic
# shadda, it is modelled as a text-level transform that writes the ISCII
# cluster: the following consonant letter (with its nukta), a virama, and the
# letter again. The engine then reads two consonant slots, as it does for a
# virama cluster in the other Indic scripts.
_GURMUKHI_ADDAK = re.compile("\u0A71+([\u0A15-\u0A39]\u0A3C?)")
_GURMUKHI_VIRAMA = "\u0A4D"


# ═══════════════════════════════════════════════════════════════════════════
# Locale-aware casing
# ═══════════════════════════════════════════════════════════════════════════

# Python's `str.lower()` is locale-agnostic and mishandles Turkish
# dotted/dotless I: 'I'.lower() == 'i' (should be dotless 'ı'), and
# 'İ'.lower() == 'i̇' (a combining-dot artifact, should be plain
# 'i'). Explicit substitution tables, applied only for Turkish
# (`tr`, `tr-*`), keep every other language on plain `str.lower()`.
_TR_LOWER_MAP: Dict[str, str] = {"I": "ı", "İ": "i"}


#: Cap on candidate combinations synthesized for one canonically-decomposed
#: character (step d2 in ``tokenize``): pieces' candidate lists multiply, and
#: a 3-piece Hangul syllable with ambiguous jamo must not explode the beam.
_MAX_DECOMPOSED_COMBOS = 4

#: Combining marks that move their base letter between the consonant
#: REGISTERS of a two-series abugida. They rewrite which inherent vowel the
#: letter carries, never whether it carries one, so a key spelling one is a
#: consonant letter. Named rather than ranged, and listed exhaustively
#: because Unicode gives register shifters no shared name element the way it
#: does subjoined letters and medials.
_REGISTER_SHIFTER_NAMES = frozenset((
    "KHMER SIGN MUUSIKATOAN",
    "KHMER SIGN TRIISAP",
))


def _is_subjoined_letter_cluster(grapheme: str) -> bool:
    """True when *grapheme* is a base letter followed by onset consonant marks.

    Three kinds of mark qualify, all decided from the Unicode name so the
    test needs no codepoint range. A subjoined letter is a full consonant
    encoded as a combining mark (Tibetan ``SUBJOINED LETTER KA``): ⟨ཀྲ⟩ is
    [ʈɑ]. A medial consonant sign adds a glide to the onset (Myanmar
    ``CONSONANT SIGN MEDIAL YA``): ⟨ကျ⟩ is [tɕa̰]. A register shifter moves the
    letter between the two vowel series (Khmer ``MUUSIKATOAN``, ``TRIISAP``):
    ⟨ប៉ង⟩ is [pɑːŋ]. Modifier marks (``SIGN NUKTA``, anusvara, visarga) do not
    qualify.
    """
    if len(grapheme) < 2:
        return False
    if unicodedata.category(grapheme[0]) in ("Mn", "Mc"):
        return False
    tail = grapheme[1:]
    return all(
        "SUBJOINED LETTER" in unicodedata.name(ch, "")
        or "CONSONANT SIGN MEDIAL" in unicodedata.name(ch, "")
        or unicodedata.name(ch, "") in _REGISTER_SHIFTER_NAMES
        for ch in tail
    )


#: Combining marks that make the segment they attach to SYLLABIC — i.e. a
#: nucleus. U+0329 (below) and U+030D (above) are the IPA syllabicity marks;
#: they are what makes /r̩/ in ⟨कृ⟩ a nucleus rather than an onset. Owned by
#: :mod:`orthography2ipa.vowels`, which shares the notion with the
#: script-agnostic vowel-hood predicates.
_SYLLABIC_MARKS = SYLLABIC_MARKS


def _is_nucleus(ipa: str) -> bool:
    """True if *ipa* can be a syllable nucleus.

    A nucleus is a vowel **or a syllabic consonant**. The second half matters
    for abugidas: the vocalic-R/L matras map to /r̩/, /l̩/ — consonant letters
    carrying a syllabicity mark — and they are the syllable's nucleus just as
    a vowel is.
    """
    return (any(is_ipa_vowel(c) for c in ipa)
            or any(m in ipa for m in _SYLLABIC_MARKS))


def _ends_in_a_vowel(ipa: str) -> bool:
    """True if *ipa* ends on a vowel, ignoring length and tone diacritics.

    A reading that ends open still needs a coda; one that ends on a consonant
    or glide — Thai ⟨ไ⟩ /aj/ — has closed its syllable itself.
    """
    for ch in reversed(ipa):
        if unicodedata.category(ch) in ("Mn", "Lm") or ch in ("ː", "ˑ"):
            continue
        return is_ipa_vowel(ch)
    return False


def _is_a_mark(ch: str) -> bool:
    """True if *ch* is a combining mark, which rides the letter it is on."""
    return unicodedata.combining(ch) != 0 or unicodedata.category(ch) == "Mn"


def _is_turkish(lang: str) -> bool:
    return lang == "tr" or lang.startswith("tr-")


def _lower(ch: str, lang: str) -> str:
    """Language-aware lowercasing for a single character.

    Falls back to plain :meth:`str.lower` for every language except
    Turkish, where dotted/dotless I is handled via explicit mapping.
    """
    if lang and _is_turkish(lang):
        return _TR_LOWER_MAP.get(ch) or ch.lower()
    return ch.lower()


def lower_str(text: str, lang: str) -> str:
    """Language-aware lowercasing for a whole string.

    Same rationale as :func:`_lower`, applied character-by-character
    so it is a drop-in replacement for ``text.lower()`` at call sites
    that need Turkish-correct casing (e.g. word-exception lookups)."""
    if lang and _is_turkish(lang):
        return "".join(_lower(ch, lang) for ch in text)
    return text.lower()


# ═══════════════════════════════════════════════════════════════════════════
# Token types
# ═══════════════════════════════════════════════════════════════════════════

class TokenKind(Enum):
    """Classification of a single token of a text."""

    GRAPHEME = auto()
    """A linguistically meaningful grapheme from the language's table."""

    WHITESPACE = auto()
    """One or more whitespace characters (space, tab, newline, …)."""

    PUNCTUATION = auto()
    """Punctuation mark (.,;:!?…—–-/\\()[]{}⟨⟩«»""''‹›)."""

    DIGIT = auto()
    """One or more consecutive digit characters."""

    UNKNOWN = auto()
    """Character(s) not matched by any grapheme, punctuation, or digit."""

    BOS = auto()
    """Beginning-of-sequence sentinel."""

    EOS = auto()
    """End-of-sequence sentinel."""


@dataclass(frozen=True, slots=True)
class Token:
    """One token of a text: a grapheme, a space, a mark, a number or an unknown."""

    kind: TokenKind
    """What kind of token this is."""

    grapheme: str
    """The grapheme key this token matched (lower-cased for GRAPHEME tokens;
    original case for others).

    This is the *table key*, not necessarily the full input span: an abugida
    consonant followed by a virama matches the bare consonant key while
    consuming the virama too. Use :meth:`text_span` to recover the characters
    actually consumed — ``length`` is authoritative, ``len(grapheme)`` is not.
    """

    ipa: Tuple[str, ...]
    """Possible IPA values for this token.  Empty for non-GRAPHEME tokens."""

    position: int
    """Character offset into the original input string."""

    length: int
    """Number of characters consumed from the input."""

    def text_span(self, text: str) -> str:
        """The characters this token consumed from *text*.

        *text* must be the same (normalised) string the token was produced
        from, since :attr:`position` indexes into it.
        """
        return text[self.position:self.position + self.length]

    def __repr__(self) -> str:
        ipa_str = "|".join(self.ipa) if self.ipa else ""
        return (
            f"Token({self.kind.name}, {self.grapheme!r}, "
            f"[{ipa_str}], pos={self.position})"
        )


# ═══════════════════════════════════════════════════════════════════════════
# IPA path (a single candidate transcription)
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True, slots=True)
class IPAPath:
    """One possible IPA transcription path through a token sequence."""

    segments: Tuple[str, ...]
    """IPA segment for each GRAPHEME token (whitespace etc. excluded)."""

    score: float
    """Heuristic score (lower = more canonical). By default the first IPA
    listed for each grapheme is the canonical form (cost 0) and
    alternatives receive +1 each. When a spec declares per-candidate
    weights the per-grapheme cost is ``-log(p)`` instead — see
    :mod:`orthography2ipa.weights` and ``docs/engine/lattice.md#how-cost-works``."""

    graphemes: Tuple[str, ...] = ()
    """The grapheme key each segment came from, parallel to
    :attr:`segments` and empty when the producer did not record it. A
    reading whose tone is computed from the syllable's shape (see
    :func:`orthography2ipa.tone.assign_computed_tones`) needs to know
    which letter opened each syllable, and the segment alone does not
    say: a slot can spell nothing, and a preposed vowel is read by the
    consonant that follows it."""

    @property
    def ipa(self) -> str:
        """Concatenated IPA string."""
        return "".join(self.segments)

    def __repr__(self) -> str:
        return f"IPAPath({self.ipa!r}, score={self.score:.1f})"


# ═══════════════════════════════════════════════════════════════════════════
# Structured lattice (per-position ranked candidates)
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True, slots=True)
class Candidate:
    """One ranked IPA option for a single lattice slot.

    ``cost`` is the additive beam cost of choosing this option: for a spec
    that declares per-candidate weights it is the ``-log P`` of the
    candidate's (normalised) probability; for a plain-list spec it is the
    uniform-descending *rank* cost (``0.0`` for the canonical candidate,
    ``1.0`` for the next, …). Lower cost = more likely. See
    :mod:`orthography2ipa.weights` and ``docs/engine/lattice.md``.
    """

    ipa: str
    """The IPA string for this option (a single grapheme's realisation)."""

    cost: float
    """Additive beam cost — ``-log P`` (weighted spec) or rank cost."""

    def __repr__(self) -> str:
        return f"Candidate({self.ipa!r}, cost={self.cost:.4f})"


@dataclass(frozen=True, slots=True)
class SegmentSlot:
    """One position in the structured pronunciation lattice.

    A slot is one GRAPHEME token of the input with the ranked IPA options that it may
    realise in its context. :meth:`orthography2ipa.G2P.ipa_lattice` returns the slots in
    surface order, and concatenating each slot's top (lowest-cost) candidate gives
    the default transcription of the word (whitespace has no slot in the lattice).
    A rescorer adjusts each ``cost`` before a path is chosen, and the confidence signal reads the top-1 to top-2 ``cost`` margin of a
    slot. Both leave the slot unchanged.
    """

    grapheme: str
    """The source grapheme (lower-cased, as tokenised)."""

    span: Tuple[int, int]
    """``(start, end)`` character offsets locating the grapheme, following
    the same NFC/casefold contract as :attr:`GraphemeContext.span`::

        import unicodedata
        unicodedata.normalize("NFC", text)[start:end].lower() == grapheme
    """

    candidates: Tuple[Candidate, ...]
    """Ranked IPA options, best (lowest ``cost``) first. Never empty for a
    GRAPHEME slot; ``candidates[0]`` is the canonical realisation."""

    @property
    def top(self) -> Candidate:
        """The best (lowest-cost) candidate for this slot."""
        return self.candidates[0]

    def __repr__(self) -> str:
        return (
            f"SegmentSlot({self.grapheme!r}, span={self.span}, "
            f"candidates={self.candidates!r})"
        )


# ═══════════════════════════════════════════════════════════════════════════
# Per-word confidence / OOV signal
# ═══════════════════════════════════════════════════════════════════════════
#
# A pure, deterministic read off the lattice slots — no global state, no
# randomness, thread-safe. The signal answers one question for a downstream
# specialized phonemizer: *where should it spend its expensive lexicon/rules?*
# High confidence ⇒ trust the base engine's fallback; low confidence ⇒ the
# base engine is unsure, so the specialized engine earns its keep there.
#
# It is built entirely from costs the lattice already carries
# (``Candidate.cost`` = −log P for a weighted spec, rank cost otherwise; see
# ``docs/engine/lattice.md``), combining three signals:
#
# 1. **Ambiguity** — the top-1 vs top-2 ``cost`` margin *within* a slot. A
#    large margin means one option dominates (confident); a margin of ``0``
#    means two options tie (maximally ambiguous). A slot with a single
#    candidate has no rival, so its margin is ``+inf`` (fully unambiguous).
#    Mapped to ``[0, 1]`` by ``1 − exp(−margin)``: ``margin=0 → 0``,
#    ``margin=+inf → 1``.
# 2. **Rarity** — the absolute cost of the *best* candidate. A slot whose
#    winner is itself high-cost (a rare mapping, large −log P) is less
#    trustworthy than one whose winner is the canonical ``cost=0`` option.
#    Mapped by ``exp(−cost1)``: ``cost1=0 → 1``, larger cost → smaller.
# 3. **Coverage / OOV** — folded in by the caller (see
#    :meth:`G2P.word_confidence`): any unmapped grapheme multiplies the
#    lattice confidence by ``coverage`` (< 1), sharply lowering it.
#
# Per slot the ambiguity and rarity factors multiply; across the word the
# **minimum** slot confidence wins ("weakest link"): a single ambiguous or
# rare position drags the whole word down, which is exactly the position a
# downstream engine should target.


def slot_confidence(slot: "SegmentSlot") -> float:
    """Confidence in ``slot.top`` being the right realisation, in ``[0, 1]``.

    Combines the intra-slot **ambiguity** margin (top-1 vs top-2 ``cost``)
    with the **rarity** of the winning candidate (its absolute ``cost``).
    Returns ``1.0`` for an unambiguous, canonical slot (single candidate, or
    a decisive margin over a zero-cost winner) and approaches ``0.0`` as the
    top two candidates tie and/or the winner is a rare (high-cost) mapping.
    A pure function of the slot — no state, deterministic.
    """
    cands = slot.candidates
    if not cands:
        return 0.0
    cost1 = cands[0].cost
    if len(cands) >= 2:
        margin = cands[1].cost - cost1
        ambiguity = 1.0 - math.exp(-margin)
    else:
        ambiguity = 1.0  # no rival candidate → unambiguous
    rarity = math.exp(-cost1) if cost1 > 0.0 else 1.0
    return ambiguity * rarity


def lattice_confidence(slots: Sequence["SegmentSlot"]) -> float:
    """Aggregate :func:`slot_confidence` across a word's lattice ``slots``.

    Uses the **minimum** ("weakest link") slot confidence: the least
    confident position bounds the word. An empty lattice (no grapheme slots)
    returns ``1.0`` — there is nothing the engine was unsure about. Does not
    fold OOV/coverage; the caller multiplies that in (see
    :meth:`G2P.word_confidence`).
    """
    if not slots:
        return 1.0
    return min(slot_confidence(s) for s in slots)


# ═══════════════════════════════════════════════════════════════════════════
# Context-aware grapheme view
# ═══════════════════════════════════════════════════════════════════════════

class GraphemeContext:
    """A context-aware view over one GRAPHEME :class:`Token`.

    It exposes the neighbouring grapheme tokens (``prev``/``next``, ``±N`` offsets and a
    ``neighbors`` window), the character span, and phonological-class predicates that
    delegate to :mod:`orthography2ipa.vowels` on the grapheme's first character. A
    consonant digraph (``ch``, ``qu``) reports as a consonant, and a vowel digraph by its
    leading vowel.

    Neighbours are word-local. They never cross a WHITESPACE, PUNCTUATION, DIGIT or
    UNKNOWN token. The first grapheme of a word has ``prev is None`` and the last has
    ``next is None``. An offset past a word edge returns ``None`` (from :meth:`at`) or is
    omitted (from :meth:`neighbors`). Instances are flyweights that
    :class:`TokenSequence` and :func:`flat_contexts` create.
    """

    __slots__ = ("token", "index", "_run", "_run_pos", "_vowel_graphemes")

    def __init__(
            self,
            token: Token,
            index: int,
            run: List["GraphemeContext"],
            run_pos: int,
            vowel_graphemes: FrozenSet[str] = frozenset(),
    ) -> None:
        self.token = token
        """The wrapped GRAPHEME :class:`Token`."""

        self.index = index
        """Zero-based position of this grapheme among *all* GRAPHEME tokens
        in the sequence (whitespace/punctuation excluded)."""

        self._run = run
        self._run_pos = run_pos
        self._vowel_graphemes = vowel_graphemes
        """The owning spec's ``vowel_graphemes`` override set (default empty
        — the previous closed-inventory-only behaviour)."""

    # ─── Convenience passthroughs ───────────────────────────────────────

    @property
    def grapheme(self) -> str:
        """The surface grapheme string (lower-cased, as tokenised)."""
        return self.token.grapheme

    @property
    def ipa(self) -> Tuple[str, ...]:
        """Possible IPA values for this grapheme (from the token)."""
        return self.token.ipa

    @property
    def span(self) -> Tuple[int, int]:
        """``(start, end)`` character offsets locating this grapheme.

        The offsets index the **NFC-normalised** form of the input that
        the engine works on, and :attr:`grapheme` is **case-folded**
        (lower-cased). The exact contract is therefore::

            import unicodedata
            unicodedata.normalize("NFC", text)[start:end].lower() == grapheme

        A raw ``text[start:end]`` round-trip against the caller's original
        string only holds when that string is already lower-case NFC — it
        breaks for upper-case input (offsets index the un-folded text) and
        for NFD input (offsets index the NFC-normalised text)."""
        start = self.token.position
        return (start, start + self.token.length)

    # ─── Word-local neighbour access ────────────────────────────────────

    def at(self, offset: int) -> Optional["GraphemeContext"]:
        """Return the grapheme *offset* positions away within the same word.

        ``at(0)`` is ``self``, ``at(1)`` the next grapheme, ``at(-2)`` two
        graphemes back. Returns ``None`` when the offset falls before the
        first or past the last grapheme of the current word (run).
        """
        j = self._run_pos + offset
        if 0 <= j < len(self._run):
            return self._run[j]
        return None

    @property
    def prev(self) -> Optional["GraphemeContext"]:
        """Nearest preceding grapheme within the same word, or ``None``."""
        return self.at(-1)

    @property
    def next(self) -> Optional["GraphemeContext"]:
        """Nearest following grapheme within the same word, or ``None``."""
        return self.at(1)

    def neighbors(self, n: int = 1) -> List["GraphemeContext"]:
        """Return up to ``2*n`` neighbouring graphemes within ``±n``.

        Ordered left-to-right (``-n … -1, +1 … +n``); ``self`` is excluded.
        Offsets past a word edge are clamped away (omitted), so a word-edge
        grapheme returns fewer than ``2*n`` neighbours.
        """
        if n < 1:
            return []
        out: List["GraphemeContext"] = []
        for k in range(-n, n + 1):
            if k == 0:
                continue
            ctx = self.at(k)
            if ctx is not None:
                out.append(ctx)
        return out

    # ─── Phonological-class predicates (delegate to vowels.py) ──────────

    @property
    def is_vowel(self) -> bool:
        """True if this grapheme is a written vowel — in **any** script
        (:func:`orthography2ipa.vowels.grapheme_is_vowel`).

        Latin and Greek are decided by the letter itself; every other script is
        decided by the spec's own data (the grapheme's flat-table IPA) and by
        Unicode. ``self.ipa`` is the *flat* ``spec.graphemes`` entry, not a
        positionally-resolved realisation, so the positional resolution that
        consults this predicate cannot loop back into itself."""
        return grapheme_is_vowel(self.grapheme, self.ipa, self._vowel_graphemes)

    @property
    def is_consonant(self) -> bool:
        """True if this grapheme is not a vowel (its complement among
        GRAPHEME tokens)."""
        return bool(self.grapheme) and not self.is_vowel

    @property
    def is_front(self) -> bool:
        """True if this grapheme is a *front* vowel, in any script
        (:func:`orthography2ipa.vowels.grapheme_vowel_axis`) — the letter for
        Latin/Greek, the spec's IPA elsewhere."""
        return grapheme_vowel_axis(self.grapheme, self.ipa, self._vowel_graphemes) == "front"

    @property
    def is_back(self) -> bool:
        """True if this grapheme is a *back* vowel, in any script
        (:func:`orthography2ipa.vowels.grapheme_vowel_axis`) — the letter for
        Latin/Greek, the spec's IPA elsewhere."""
        return grapheme_vowel_axis(self.grapheme, self.ipa, self._vowel_graphemes) == "back"

    @property
    def is_palatal(self) -> bool:
        """True if this grapheme's *primary IPA* is a palatal / palato-alveolar
        consonant (:func:`orthography2ipa.vowels.is_palatal_consonant`).

        Unlike the vowel-class predicates (which read the written letter), this
        reads the sound the grapheme maps to — ``ipa[0]`` — because palatality
        is a property of the phoneme: ⟨lh⟩→/ʎ/, ⟨nh⟩→/ɲ/, ⟨ch⟩→/ʃ/ all report
        palatal regardless of their spelling. Used by the ``BEFORE_PALATAL`` /
        ``AFTER_PALATAL`` positions and the ``"palatal"`` allophone-rule class."""
        return bool(self.ipa) and is_palatal_consonant(self.ipa[0])

    @property
    def is_emphatic(self) -> bool:
        """True if this grapheme's *primary IPA* is a pharyngealized
        ("emphatic") consonant (:func:`orthography2ipa.vowels.is_pharyngealized_consonant`).

        Like :attr:`is_palatal`, this reads the sound the grapheme maps to,
        not its spelling: any IPA carrying the ``ˤ`` diacritic qualifies,
        so it is a generic feature class — not Arabic-specific — even
        though Arabic's ``sˤ dˤ tˤ ðˤ`` are its best-known instance (Watson
        2002; Davis 1995). Used by the ``"emphatic"`` allophone-rule
        neighbour class (emphasis-spread / tafkhim vowel backing)."""
        return bool(self.ipa) and is_pharyngealized_consonant(self.ipa[0])

    def __repr__(self) -> str:
        return f"GraphemeContext({self.grapheme!r}, index={self.index})"


class TokenSequence:
    """An indexed, context-aware view over a tokenised string.

    Built once from a token list, it keeps
    the full token stream (``tokens``) and wraps every GRAPHEME token in a
    :class:`GraphemeContext` that can reach its word-local neighbours in
    O(1). Iterating a :class:`TokenSequence` yields the
    :class:`GraphemeContext` views in order; indexing and ``len`` operate
    on the grapheme contexts too.

    The underlying full token list (including whitespace/punctuation) stays
    available via :attr:`tokens` for callers that need it.
    """

    __slots__ = ("tokens", "_contexts")

    def __init__(
            self,
            tokens: List[Token],
            vowel_graphemes: FrozenSet[str] = frozenset(),
    ) -> None:
        self.tokens = tokens
        """The complete token list, as given."""

        contexts: List[GraphemeContext] = []
        run: List[GraphemeContext] = []
        for tok in tokens:
            if tok.kind == TokenKind.GRAPHEME:
                ctx = GraphemeContext(
                    tok, len(contexts), run, len(run), vowel_graphemes)
                run.append(ctx)
                contexts.append(ctx)
            else:
                # Any non-grapheme token ends the current word run.
                run = []
        self._contexts = contexts

    @property
    def graphemes(self) -> List[GraphemeContext]:
        """All :class:`GraphemeContext` views, in order."""
        return self._contexts

    def __iter__(self):
        return iter(self._contexts)

    def __len__(self) -> int:
        return len(self._contexts)

    def __getitem__(self, i):
        return self._contexts[i]

    def __repr__(self) -> str:
        return f"TokenSequence(graphemes={len(self._contexts)})"


def flat_contexts(
        g_tokens: List[Token],
        vowel_graphemes: FrozenSet[str] = frozenset(),
) -> List["GraphemeContext"]:
    """Wrap a flat list of GRAPHEME tokens as one contiguous run.

    Unlike :class:`TokenSequence` (which starts a new word-local run at
    every non-grapheme token), this treats *all* the given tokens as a
    single neighbour run. The engine calls it after word-splitting has
    already stripped whitespace/punctuation, so the per-word grapheme
    tokens (including any that flank an in-word UNKNOWN character) stay
    adjacent — preserving the engine's established neighbour semantics.
    """
    run: List["GraphemeContext"] = []
    for i, tok in enumerate(g_tokens):
        run.append(GraphemeContext(tok, i, run, i, vowel_graphemes))
    return run


# ═══════════════════════════════════════════════════════════════════════════
# Punctuation / digit detection
# ═══════════════════════════════════════════════════════════════════════════

#: Punctuation that writes a PAUSE — the mark of an intonational-phrase
#: boundary. Cross-word phonology (sandhi, liaison) applies inside a
#: phonological phrase and stops at this break: nothing joins the two words a
#: pause separates (Nespor & Vogel 1986, *Prosodic Phonology*, on the
#: intonational phrase). It is therefore a WRITING-SYSTEM fact, not a Latin
#: one, and every script's pause marks are named here rather than left to an
#: ASCII set that silently exempts every non-Latin orthography.
#:
#: Each entry is named because a set of bare code points cannot be reviewed.
#: Only marks that end an utterance or a clause are listed: quotation marks,
#: brackets, hyphens, apostrophes and word SEPARATORS (Ethiopic wordspace,
#: Tibetan tsheg) are not pauses and stay out.
PAUSE_PUNCTUATION: Dict[str, str] = {
    # ── Latin / common ──────────────────────────────────────────────────
    ".": "FULL STOP",
    ",": "COMMA",
    ";": "SEMICOLON",
    ":": "COLON",
    "!": "EXCLAMATION MARK",
    "?": "QUESTION MARK",
    "\u2026": "HORIZONTAL ELLIPSIS",
    "\u037E": "GREEK QUESTION MARK",
    "\u2E2E": "REVERSED QUESTION MARK",
    # ── Armenian / Hebrew ───────────────────────────────────────────────
    # Armenian ՛ ՜ ՞ sit INSIDE the word on the stressed vowel and are not
    # pauses; only the sentence-final ։ is.
    "\u0589": "ARMENIAN FULL STOP",
    "\u05C3": "HEBREW PUNCTUATION SOF PASUQ",
    # ── Arabic script (Arabic, Persian, Urdu) ───────────────────────────
    "\u060C": "ARABIC COMMA",
    "\u061B": "ARABIC SEMICOLON",
    "\u061E": "ARABIC TRIPLE DOT PUNCTUATION MARK",
    "\u061F": "ARABIC QUESTION MARK",
    "\u06D4": "ARABIC FULL STOP",
    # ── Syriac ──────────────────────────────────────────────────────────
    "\u0700": "SYRIAC END OF PARAGRAPH",
    "\u0701": "SYRIAC SUPRALINEAR FULL STOP",
    "\u0702": "SYRIAC SUBLINEAR FULL STOP",
    "\u0703": "SYRIAC SUPRALINEAR COLON",
    "\u0704": "SYRIAC SUBLINEAR COLON",
    # ── N'Ko ────────────────────────────────────────────────────────────
    "\u07F8": "NKO COMMA",
    "\u07F9": "NKO EXCLAMATION MARK",
    # ── Brahmic: danda and its descendants ──────────────────────────────
    "\u0964": "DEVANAGARI DANDA",
    "\u0965": "DEVANAGARI DOUBLE DANDA",
    "\u104A": "MYANMAR SIGN LITTLE SECTION",
    "\u104B": "MYANMAR SIGN SECTION",
    "\u17D4": "KHMER SIGN KHAN",
    "\u17D5": "KHMER SIGN BARIYOOSAN",
    "\u1944": "LIMBU EXCLAMATION MARK",
    "\u1945": "LIMBU QUESTION MARK",
    "\u1C7E": "OL CHIKI PUNCTUATION MUCAAD",
    "\u1C7F": "OL CHIKI PUNCTUATION DOUBLE MUCAAD",
    "\uA9C7": "JAVANESE PADA PANGKAT",
    "\uA9C8": "JAVANESE PADA LINGSA",
    "\uA9C9": "JAVANESE PADA LUNGSI",
    "\uAA5D": "CHAM PUNCTUATION DANDA",
    "\uAA5E": "CHAM PUNCTUATION DOUBLE DANDA",
    "\uAA5F": "CHAM PUNCTUATION TRIPLE DANDA",
    "\uABEB": "MEETEI MAYEK CHEIKHEI",
    # ── Ethiopic ────────────────────────────────────────────────────────
    # U+1361 ETHIOPIC WORDSPACE separates words, so it is not listed.
    "\u1362": "ETHIOPIC FULL STOP",
    "\u1363": "ETHIOPIC COMMA",
    "\u1364": "ETHIOPIC SEMICOLON",
    "\u1365": "ETHIOPIC COLON",
    "\u1367": "ETHIOPIC QUESTION MARK",
    # ── Other scripts ───────────────────────────────────────────────────
    "\u166E": "CANADIAN SYLLABICS FULL STOP",
    "\u1802": "MONGOLIAN COMMA",
    "\u1803": "MONGOLIAN FULL STOP",
    "\uA4FE": "LISU PUNCTUATION COMMA",
    "\uA4FF": "LISU PUNCTUATION FULL STOP",
    "\uA60D": "VAI COMMA",
    "\uA60E": "VAI FULL STOP",
    "\uA60F": "VAI QUESTION MARK",
    # ── CJK, fullwidth and halfwidth forms ──────────────────────────────
    "\u3001": "IDEOGRAPHIC COMMA",
    "\u3002": "IDEOGRAPHIC FULL STOP",
    "\uFF01": "FULLWIDTH EXCLAMATION MARK",
    "\uFF0C": "FULLWIDTH COMMA",
    "\uFF0E": "FULLWIDTH FULL STOP",
    "\uFF1A": "FULLWIDTH COLON",
    "\uFF1B": "FULLWIDTH SEMICOLON",
    "\uFF1F": "FULLWIDTH QUESTION MARK",
    "\uFF61": "HALFWIDTH IDEOGRAPHIC FULL STOP",
    "\uFF64": "HALFWIDTH IDEOGRAPHIC COMMA",
}

#: Character class of every pause mark, spliced into ``_PUNCT_RE`` below.
#: Generating it from :data:`PAUSE_PUNCTUATION` is what keeps the two in step:
#: a pause mark that is not classified as PUNCTUATION never reaches
#: the phrase-boundary check at all — it glues to the word instead (the
#: Arabic comma did exactly that, so ``فِي، البَيْتِ`` elided across its own
#: comma while the ASCII comma blocked).
_PAUSE_CLASS = "".join(re.escape(c) for c in sorted(PAUSE_PUNCTUATION))

# Broad punctuation set covering Latin, CJK, and typographic marks.
#: The apostrophe marks (U+0027, U+2019) that spell an elision or a
#: contraction inside a written word. In a spec with
#: ``apostrophe_elision`` they are not segments, so a lookahead that asks
#: which letter follows a grapheme steps over one.
_ELISION_APOSTROPHES = frozenset("'\u2019")

_PUNCT_RE = re.compile(
    r"["
    + _PAUSE_CLASS +
    r"\u0021-\u002F"  # ! " # $ % & ' ( ) * + , - . /
    r"\u003A-\u0040"  # : ; < = > ? @
    r"\u005B-\u0060"  # [ \ ] ^ _ `
    r"\u007B-\u007E"  # { | } ~
    r"\u00A1-\u00BF"  # ¡ ¢ … ¿
    r"\u2010-\u2027"  # ‐ – — ― … ‧
    r"\u2030-\u205E"  # ‰ ′ ″ …
    r"\u3001-\u3003"  # 、。〃 (CJK)
    r"\uFF01-\uFF0F"  # ！ … ／ (fullwidth)
    r"\uFF1A-\uFF20"  # ： … ＠
    r"\uFF3B-\uFF40"  # ［ … ｀
    r"\uFF5B-\uFF65"  # ｛ … ･
    r"\u00AB\u00BB"  # « »
    r"\u2018-\u201F"  # ' ' ‚ ‛ " " „ ‟
    r"\u2039\u203A"  # ‹ ›
    r"]+"
)

_DIGIT_RE = re.compile(r"[0-9\u0660-\u0669\u06F0-\u06F9\u0966-\u096F]+")

_WS_RE = re.compile(r"\s+")
