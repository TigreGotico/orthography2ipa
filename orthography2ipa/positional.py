"""positional — positional grapheme→IPA overrides and word-end rules.

:func:`grapheme_positions` returns the positions to try, most specific first:
exact letter (``BEFORE_E``), then vowel class (``BEFORE_FRONT_VOWEL``), then
generic (``BEFORE_VOWEL``), then ``DEFAULT``. :func:`positional_candidates`
returns the first matching override of ``spec.positional_graphemes``, or ``None``
so the flat table with its weights applies.

The stress-conditioned positions need ``syll_idx`` and ``stressed_syll_idx``.
When ``stressed_syll_idx`` is ``None``, they are omitted. See
``docs/engine/positional_graphemes.md``.
"""
from __future__ import annotations

import unicodedata

from typing import (Dict, FrozenSet, List, NamedTuple, Optional,
                    Sequence, Tuple)

from orthography2ipa.types import GraphemePosition, LanguageSpec
from orthography2ipa.vowels import (
    base_vowel_letter,
    is_back_vowel,
    is_front_vowel,
    is_ipa_vowel,
    is_orthographic_vowel,
)

__all__ = [
    "WordEnd",
    "effective_word_end",
    "normalize_ending_value",
    "grapheme_positions",
    "positional_candidates",
]


def _carries_nucleus(ctx) -> bool:
    """True when a non-vowel grapheme's primary IPA candidate contains a
    vowel — a CV unit (Cyrillic ⟨дя⟩ → dʲa, soft-consonant + nucleus)
    whose realisation is stress-conditioned like a plain vowel letter's.
    Reads the flat-table candidates (``ctx.ipa``), never a positional
    result, so the answer cannot be circular."""
    primary = next(iter(ctx.ipa), "")
    return any(is_ipa_vowel(ch) for ch in primary)

# Map an exact next/prev vowel letter to its BEFORE_*/AFTER_* position.
_BEFORE_EXACT: Dict[str, GraphemePosition] = {
    "a": GraphemePosition.BEFORE_A,
    "e": GraphemePosition.BEFORE_E,
    "i": GraphemePosition.BEFORE_I,
    "o": GraphemePosition.BEFORE_O,
    "u": GraphemePosition.BEFORE_U,
    "y": GraphemePosition.BEFORE_Y,
    # Cyrillic plain vowel letters map onto the same exact-letter axes so
    # positional keys like before_o work for Cyrillic-script specs
    # (Ukrainian ⟨в⟩ → [w] before rounded vowels). The iotated letters
    # (е ё ю я) are deliberately absent: they open with a glide, which is
    # the neighbour that matters.
    "а": GraphemePosition.BEFORE_A,
    "э": GraphemePosition.BEFORE_E,
    "и": GraphemePosition.BEFORE_I,
    "і": GraphemePosition.BEFORE_I,
    "о": GraphemePosition.BEFORE_O,
    "у": GraphemePosition.BEFORE_U,
}
_AFTER_EXACT: Dict[str, GraphemePosition] = {
    "a": GraphemePosition.AFTER_A,
    "e": GraphemePosition.AFTER_E,
    "i": GraphemePosition.AFTER_I,
    "o": GraphemePosition.AFTER_O,
    "u": GraphemePosition.AFTER_U,
}


#: Graphemes that, when word-final and independently silenced by the
#: spec, are TRANSPARENT grammatical markers rather than a root-final
#: consonant: adding them never changes how the preceding syllable is
#: built (French plural/verbal-agreement ``-s``, and its ``-x`` allomorph
#: — choux, genoux — Tranel 1987 §3, standard French orthography). A
#: root-final silenced consonant (pied's ``-d``, chat's ``-t``…) is NOT
#: transparent in this sense: the syllable's nucleus was fixed by the
#: root before that consonant ever dropped out, so a preceding glide is
#: still licensed and a following vowel is still needed as the nucleus.
#: This set is deliberately narrow rather than "any silenced consonant"
#: to avoid conflating the two (see positional_graphemes rule review for
#: the ``pied``/``vies`` minimal pair that motivated the distinction).
_TRANSPARENT_SUFFIX_GRAPHEMES = frozenset({"s", "x"})


#: Graphemes that may follow a word-final mute ⟨e⟩ without ending the
#: ⟨VCe⟩ pattern: the English inflectional ⟨-s⟩ (plural, 3sg) and ⟨-d⟩
#: (past/participle). ⟨hope⟩, ⟨hopes⟩ and ⟨hoped⟩ state one and the same
#: fact about the ⟨o⟩ — the suffix attaches outside the stem and cannot
#: reach back into its nucleus.
_MUTE_E_INFLECTIONS = frozenset({"s", "d"})


#: Multi-letter consonant graphemes that may still stand in the ⟨C⟩ slot of
#: ⟨VCe⟩. Almost none can: a digraph in that slot is normally the mark of a
#: CHECKED vowel, not a free one (⟨ck⟩ is the doubling allograph — ⟨wicked⟩,
#: ⟨packed⟩; ⟨sh⟩, ⟨ch⟩, ⟨tch⟩, ⟨ss⟩ take the epenthetic ⟨-es⟩ rather than a
#: mute ⟨e⟩ — ⟨wishes⟩, ⟨watches⟩). ⟨th⟩ is the exception that really does
#: carry the pattern, and does so consistently: bathe, breathe, soothe,
#: lathe, loathe, clothe, seethe, scythe, tithe, writhe. ⟨ng⟩ is deliberately
#: NOT here — ⟨-nge⟩ is free only after ⟨a⟩ (change, range, strange) and
#: checked everywhere else (hinge, cringe, sponge, plunge), so it states no
#: length fact at all.
_MUTE_E_CONSONANT_DIGRAPHS = frozenset({"th"})


def _is_mute_e_slot(ctx) -> bool:
    """True when *ctx* holds the word-final mute ⟨e⟩ of a ⟨VCe⟩ pattern.

    Word-final counts a single inflectional suffix as transparent (see
    :data:`_MUTE_E_INFLECTIONS`). The slot before the ⟨e⟩ must be exactly
    one consonant grapheme — a single letter, or one of the digraphs that
    genuinely carry the pattern (:data:`_MUTE_E_CONSONANT_DIGRAPHS`) — and a
    vowel grapheme must precede that. That is the ⟨VCe⟩ shape itself.
    """
    if ctx is None or ctx.grapheme != "e":
        return False
    tail = ctx.next
    if tail is not None and (
            tail.next is not None
            or tail.grapheme not in _MUTE_E_INFLECTIONS):
        return False
    cons = ctx.prev
    if cons is None or cons.is_vowel:
        return False
    if len(cons.grapheme) > 1 and cons.grapheme not in _MUTE_E_CONSONANT_DIGRAPHS:
        return False
    nucleus = cons.prev
    return nucleus is not None and nucleus.is_vowel


class WordEnd(NamedTuple):
    """Where the word effectively ends, as seen from one grapheme slot.

    The three flags are the named cases of the single question "is this
    slot effectively word-final?", and they form a small lattice rather
    than three independent booleans: ``final_slot`` and
    ``last_audible_slot`` are mutually exclusive by construction (the
    first means nothing follows, the second means exactly one transparent
    suffix follows), and ``silent_final_vowel`` implies one of them (it is
    the e-caduc reading OF an effectively-final vowel slot, so
    ``(False, False, True)`` is unreachable). A caller reads the case it
    needs instead of composing predicates.
    """

    #: Nothing at all follows: the slot holds the word's last grapheme.
    final_slot: bool
    #: The only thing that follows is a transparent grammatical suffix the
    #: spec already silences (see
    #: :data:`_TRANSPARENT_SUFFIX_GRAPHEMES`) — French plural ⟨vies⟩,
    #: ⟨mots⟩. The syllable is built as if the word ended at this slot, and
    #: the slot answers ``word_final`` whether it holds a vowel or a
    #: consonant: French final-consonant deletion reaches the root-final
    #: consonant through the silent plural exactly as it reaches a vowel
    #: (⟨petit⟩/⟨petits⟩ both [pəti], Tranel 1987 §3).
    last_audible_slot: bool
    #: The slot itself is a vowel the spec silences word-finally — the
    #: e-caduc class — sitting in the word's last audible slot. Only such
    #: a vowel can cause nucleus loss under glide formation (French ⟨vie⟩:
    #: gliding the ⟨i⟩ would leave the silent e-caduc as the only
    #: nucleus). A *pronounced* terminal vowel (⟨alicia⟩'s ⟨a⟩) carries
    #: the nucleus itself, so this case must NOT fire for it.
    silent_final_vowel: bool


_NO_WORD_END = WordEnd(final_slot=False, last_audible_slot=False,
                       silent_final_vowel=False)


def effective_word_end(ctx, spec: Optional[LanguageSpec]) -> WordEnd:
    """Classify how the word ends at the slot *ctx*, under *spec*.

    The one place that answers "is this slot effectively word-final?":

    * a transparent grammatical suffix (⟨s⟩/⟨x⟩, Tranel 1987 §3) that the spec
      silences word-finally leaves the preceding slot audibly final
      (``last_audible_slot``). A root-final silenced consonant (⟨pied⟩'s ⟨d⟩) is not
      transparent: the root fixed the nucleus before the consonant dropped.
    * a spec-silenced final vowel (e-caduc) is ``silent_final_vowel``.

    Only the declared ``word_final`` overrides of *spec* are read, never a resolved
    positional result, so there is no recursion and no ordering dependency.
    """
    if ctx is None:
        return _NO_WORD_END

    positional = spec.positional_graphemes if spec else None

    def silenced_word_finally(grapheme: str) -> bool:
        """Spec declares an empty candidate for *grapheme* at word_final."""
        if not positional:
            return False
        entry = positional.get(grapheme)
        if not entry:
            return False
        final_candidates = entry.get(GraphemePosition.WORD_FINAL)
        return bool(final_candidates) and "" in final_candidates

    tail = ctx.next
    final_slot = tail is None
    last_audible_slot = (
        tail is not None
        and tail.next is None
        and tail.grapheme in _TRANSPARENT_SUFFIX_GRAPHEMES
        and silenced_word_finally(tail.grapheme)
    )
    silent_final_vowel = (
        (final_slot or last_audible_slot)
        and ctx.is_vowel
        and silenced_word_finally(ctx.grapheme)
    )
    return WordEnd(final_slot=final_slot,
                   last_audible_slot=last_audible_slot,
                   silent_final_vowel=silent_final_vowel)


def normalize_ending_value(
    value: object,
) -> Tuple[Optional[str], Tuple[str, ...]]:
    """Normalise one ``grammatical_endings`` value to ``(rank1, alts)``.

    Three JSON shapes are accepted:

    * ``"tion": "ʃən"``: one realisation that rewrites the matched tail.
    * ``"tion": ["ʃən"]``: a one-element list, equal to the string.
    * ``"ent": [null, ""]``: a list whose first element is ``null``. The ending
      defers rank 1 to the grapheme tables and adds the rest as lower-ranked
      candidates.

    ``rank1`` is ``None`` only for the deferring shape. ``alts`` is everything after
    element 0. Only element 0 may be ``null``: "this ending may also be silent" is
    spelled ``""``.
    """
    if isinstance(value, str):
        return value, ()
    if isinstance(value, (list, tuple)):
        if not value:
            raise ValueError("grammatical_endings value must not be an empty list")
        head = value[0]
        if head is not None and not isinstance(head, str):
            raise ValueError(
                f"grammatical_endings rank-1 value must be a string or null, "
                f"got {head!r}")
        for alt in value[1:]:
            if not isinstance(alt, str):
                raise ValueError(
                    f"grammatical_endings alternative must be a string "
                    f"(use \"\" for a mute reading), got {alt!r}")
        return head, tuple(value[1:])
    raise ValueError(
        f"grammatical_endings value must be a string or a list, got {value!r}")


def _silent_word_finally(spec: Optional[LanguageSpec], letters: str) -> bool:
    """Does *spec* emit nothing for the grapheme *letters* at a word end?

    The engine honours two ways to say "mute here", so this does too:

    * a ``positional_graphemes`` ``word_final`` entry whose first candidate is the
      empty string (French ⟨s⟩, ⟨t⟩, ⟨x⟩);
    * a flat ``graphemes`` entry whose first candidate is empty, so the letter is
      mute unconditionally (French ⟨h⟩). Reading only the positional table made
      ``beuh`` look closed ([bœ] for [bø]).

    A word-final reading that is only optionally silent (``""`` ranked second,
    French ⟨r⟩) is pronounced by the engine, so it is not silent here.
    """
    if not spec:
        return False
    entry = (spec.positional_graphemes or {}).get(letters)
    if entry:
        candidates = entry.get(GraphemePosition.WORD_FINAL)
        if candidates:
            return candidates[0] == ""
        default = entry.get(GraphemePosition.DEFAULT)
        if default:
            return default[0] == ""
    flat = (spec.graphemes or {}).get(letters)
    return bool(flat) and flat[0] == ""


#: Longest silent-tail grapheme :func:`_strip_silent_tail` will consider.
#: Mute word-final graphemes are one or two letters in every spec that has
#: any (⟨h⟩, ⟨s⟩, ⟨x⟩, ⟨gh⟩); the bound keeps the strip loop O(1) per
#: syllable instead of scanning the whole grapheme table.
_MAX_SILENT_TAIL = 3


def _strip_silent_tail(syllable: str, spec: Optional[LanguageSpec]) -> str:
    """Remove the trailing graphemes *spec* emits nothing for.

    Longest grapheme first, so a two-letter mute digraph is not mistaken
    for its last letter, and repeated so a stack of mute finals (French
    plural ⟨-s⟩ over a mute ⟨-h⟩) is fully removed.
    """
    changed = True
    while changed and syllable:
        changed = False
        for size in range(min(_MAX_SILENT_TAIL, len(syllable)), 0, -1):
            if _silent_word_finally(spec, syllable[-size:].lower()):
                syllable = syllable[:-size]
                changed = True
                break
    return syllable


def _is_open_syllable(
    syllable: Optional[str],
    *,
    spec: Optional[LanguageSpec] = None,
    word_final: bool = False,
) -> Optional[bool]:
    """Is *syllable* open (no coda)? ``None`` when it cannot be decided.

    Decided orthographically, on the syllable of the spec's own syllabifier: open
    when its last character is a vowel letter, closed when it is not. A syllable
    with no vowel letter is undecidable and returns ``None``, so no aperture position
    is emitted.

    Aperture concerns a pronounced coda, so in the word's last syllable the
    trailing graphemes that the spec emits nothing for are stripped first
    (:func:`_strip_silent_tail`). It approximates the coda. French *heureux* is heu·reux with a
    mute ⟨x⟩ and an open final syllable ([øʁø]); *chanteurs* has a mute ⟨s⟩ over a
    pronounced ⟨r⟩ and stays closed. Only the last syllable gets this treatment,
    because only there does a ``word_final`` entry apply.
    """
    if not syllable:
        return None
    while syllable and not (syllable[-1].isalpha()
                            or unicodedata.combining(syllable[-1])):
        # A hyphen, an apostrophe or a space is NOT a segment, so it is no
        # coda: it cannot make an open syllable closed. It is also an
        # orthographic word boundary, so what stands before it is word-final
        # and its silent tail comes off with the same rule a true word-final
        # syllable gets — French *peut-être* is peu(t-)·ê·tre, an OPEN first
        # syllable, /pø/ and not *[pœ]. Weight never sees the punctuation.
        syllable = syllable[:-1]
        word_final = True
    if word_final:
        syllable = _strip_silent_tail(syllable, spec)
    if not syllable or not any(is_orthographic_vowel(ch) for ch in syllable):
        return None
    return is_orthographic_vowel(syllable[-1])


def _took_a_preposed_vowel(ctx, spec: Optional[LanguageSpec]) -> bool:
    """True when this grapheme absorbed a preposed vowel written before it.

    The Tai preposed vowels ⟨เ แ โ ใ ไ⟩ are written before their consonant
    and pronounced after it, and the tokenizer merges the vowel onto the
    consonant token, leaving the vowel token silent. The consonant is then
    a syllable ONSET however late it stands in the spelling — the last
    LETTER of Thai ⟨เก⟩ /keː/ is the syllable's initial, not its coda — so
    a spec's ``word_final`` entry, which states a coda fact, must not
    reach it.
    """
    prev_ctx = ctx.prev
    if prev_ctx is None or spec is None or not spec.preposed_vowels:
        return False
    if prev_ctx.grapheme.lower() not in {v.lower() for v in spec.preposed_vowels}:
        return False
    return not (prev_ctx.token and prev_ctx.token.ipa)


def grapheme_positions(
    ctx,
    *,
    spec: Optional[LanguageSpec] = None,
    syll_idx: Optional[int] = None,
    stressed_syll_idx: Optional[int] = None,
    secondary_syll_idxs: FrozenSet[int] = frozenset(),
    syllable: Optional[str] = None,
    syllable_final: Optional[bool] = None,
) -> List[GraphemePosition]:
    """Ordered positions to try for the grapheme wrapped by *ctx*, most specific first.

    A caller that consults ``positional_graphemes`` in this order gets the exact>class>default
    precedence. *ctx* is a :class:`~orthography2ipa.phonetok.GraphemeContext`: ``prev is None``
    marks the word-initial grapheme and ``next is None`` the word-final one. ``syll_idx`` and
    ``stressed_syll_idx`` add the stress-conditioned nucleus positions, omitted when
    ``stressed_syll_idx is None``. ``secondary_syll_idxs`` get ``nucleus_secondary``, not
    ``nucleus_unstressed``.

    ``syllable`` is the string that this grapheme's syllable contributes a nucleus to, and
    ``syllable_final`` says whether it ends the word. The caller owns both, because a caller
    that merges syllables must report finality in the merged list. ``syllable=None`` emits no
    aperture position (``OPEN_SYLLABLE``, ``CLOSED_SYLLABLE`` and their stress variants).
    """
    pos: List[GraphemePosition] = []
    grapheme = ctx.grapheme
    is_vowel = ctx.is_vowel
    prev_ctx = ctx.prev
    next_ctx = ctx.next
    prev_is_v = prev_ctx is not None and prev_ctx.is_vowel
    next_is_v = next_ctx is not None and next_ctx.is_vowel

    # 0. before a vowel that is itself the word's last audible slot and is
    # silenced there (the e-caduc case of effective_word_end) — most
    # specific, checked before the exact per-letter/class positions below so
    # a spec that declares it can block e.g. glide formation only when there
    # is nothing left to carry the syllable's nucleus.
    word_end = effective_word_end(ctx, spec)
    next_word_end = effective_word_end(next_ctx, spec)
    if next_word_end.silent_final_vowel:
        pos.append(GraphemePosition.BEFORE_FINAL_VOWEL)

    # 1. before_X (exact letter) then the front/back vowel *class*.
    if next_ctx is not None:
        nc = base_vowel_letter(next_ctx.grapheme[0])
        exact = _BEFORE_EXACT.get(nc)
        if exact is not None:
            pos.append(exact)
        if next_ctx.is_front:
            pos.append(GraphemePosition.BEFORE_FRONT_VOWEL)
        elif next_ctx.is_back:
            pos.append(GraphemePosition.BEFORE_BACK_VOWEL)
        # Palatal is a consonant class (decided by the neighbour's IPA), so it
        # never collides with the front/back vowel classes above; it sits at
        # the same class tier — after any exact-letter position, before the
        # generic BEFORE_CONSONANT and DEFAULT.
        if next_ctx.is_palatal:
            pos.append(GraphemePosition.BEFORE_PALATAL)

    # 2. word boundary
    if prev_ctx is None:
        pos.append(GraphemePosition.WORD_INITIAL)
    if word_end.final_slot and not _took_a_preposed_vowel(ctx, spec):
        pos.append(GraphemePosition.WORD_FINAL)
    # The word must keep a segment. A spec's word_final entry is usually a
    # SILENCING one, so promoting the slot in front of a transparent suffix
    # can delete the last thing the word had left: ⟨DS⟩, ⟨ts⟩ and ⟨ps⟩ are
    # a silenced consonant plus a silenced suffix and nothing else, and
    # they came out as the empty string. The floor is the word's first
    # slot: with nothing audible before it, the promotion has no root left
    # to be final to, which is not the ⟨petit⟩/⟨petits⟩ fact this position
    # states (Tranel 1987 §3 is about a ROOT-final consonant). Same shape
    # as the BEFORE_FINAL_VOWEL exclusion in section 0 — a named guard on
    # a heuristic position, not a new kind of condition.
    effectively_word_final = word_end.last_audible_slot and prev_ctx is not None
    # NOTE: the WORD_FINAL entry for this "effectively final" case (a
    # grapheme followed only by a transparent suffix grapheme the spec
    # already silences — French plural -s/-x: "vies", "mots") is appended
    # in section 4
    # below, AFTER nucleus_stressed/nucleus_unstressed, not here. A TRUE
    # word-final vowel outranks stress (section 2 fires unconditionally
    # before section 4), but this is a heuristic proxy for finality, not
    # the real thing — giving it the same priority caused a cross-language
    # regression (Barranquenho Portuguese clitic "les" [lɛ], stressed, lost
    # its stress-conditioned vowel quality to the language's word_final
    # reduction rule). Ranking it below NUCLEUS_STRESSED means a spec's
    # stress-aware rule wins whenever one is defined, and this only
    # supplies an answer when nothing more specific does.

    # 3. intervocalic (consonants between two vowels)
    if prev_is_v and next_is_v:
        pos.append(GraphemePosition.INTERVOCALIC)

    # 4. nucleus_stressed / nucleus_unstressed for graphemes carrying a
    # nucleus. Besides plain vowel letters this covers CV units whose IPA
    # contains a vowel — e.g. the Cyrillic iotated-vowel digraphs (⟨дя⟩ →
    # dʲa) — whose reduction is conditioned on the same stress geometry.
    # Emitting the extra positions is inert unless the spec defines them
    # for that grapheme, so vowel-less digraphs are unaffected.
    # 4a. syllable aperture (open/closed), on its own and crossed with
    # stress. The mid-vowel alternations of Romance (loi de position) and
    # the Germanic open-syllable length alternation key on APERTURE, not on
    # stress alone, so the crossed positions are emitted first (most
    # specific), then the aperture-only pair, and only then the
    # stress-only positions kept below. Aperture is unknown without a
    # syllabification, so nothing is emitted when *syllable* is None.
    open_syllable = _is_open_syllable(
        syllable, spec=spec, word_final=bool(syllable_final))
    if open_syllable is not None and (is_vowel or _carries_nucleus(ctx)):
        if stressed_syll_idx is not None and syll_idx is not None:
            if syll_idx == stressed_syll_idx:
                pos.append(GraphemePosition.NUCLEUS_STRESSED_OPEN
                           if open_syllable
                           else GraphemePosition.NUCLEUS_STRESSED_CLOSED)
            # A secondary foot head takes NEITHER crossed pair: it is not
            # the main stress, and it is not weak either, so the UNSTRESSED
            # pair (the reduction entry) must not reach it. No crossed
            # secondary×aperture position exists — the level itself (below)
            # is the condition, and a spec that needs aperture under
            # secondary stress states it on the aperture-only positions.
            elif syll_idx not in secondary_syll_idxs:
                pos.append(GraphemePosition.NUCLEUS_UNSTRESSED_OPEN
                           if open_syllable
                           else GraphemePosition.NUCLEUS_UNSTRESSED_CLOSED)
        pos.append(GraphemePosition.OPEN_SYLLABLE if open_syllable
                   else GraphemePosition.CLOSED_SYLLABLE)

    if stressed_syll_idx is not None and syll_idx is not None and (
            is_vowel or _carries_nucleus(ctx)):
        if syll_idx == stressed_syll_idx:
            pos.append(GraphemePosition.NUCLEUS_STRESSED)
        else:
            # Prominence LEVEL: a secondary foot head is stressed, just not
            # the main accent, so it gets its own position and never
            # nucleus_unstressed (Liberman & Prince 1977; Hayes 1995 ch. 3).
            # PRETONIC/POSTTONIC below are about POSITION relative to the
            # main stress, a different fact, and are emitted either way.
            if syll_idx in secondary_syll_idxs:
                pos.append(GraphemePosition.NUCLEUS_SECONDARY)
            else:
                pos.append(GraphemePosition.NUCLEUS_UNSTRESSED)
            if syll_idx < stressed_syll_idx:
                if syll_idx == stressed_syll_idx - 1:
                    pos.append(GraphemePosition.FIRST_PRETONIC)
                pos.append(GraphemePosition.PRETONIC)
            else:
                pos.append(GraphemePosition.POSTTONIC)

    # 4b. nucleus of the ⟨VCe⟩ split digraph. Ranked BELOW the
    # stress-conditioned nucleus positions on purpose: the long ⟨VCe⟩
    # value is a fact about a stressed nucleus, and an unstressed final
    # syllable reduces whatever its spelling (⟨climate⟩, ⟨palace⟩,
    # ⟨private⟩, ⟨purpose⟩ against ⟨climb⟩, ⟨place⟩, ⟨prime⟩). A spec's
    # reduction entry must therefore keep reaching those syllables. It
    # still outranks every per-letter and default position below, which
    # is what makes ⟨time⟩ aɪ rather than the ɪ they would give.
    if is_vowel and next_ctx is not None and _is_mute_e_slot(next_ctx.next):
        pos.append(GraphemePosition.BEFORE_MUTE_E)

    if effectively_word_final:
        pos.append(GraphemePosition.WORD_FINAL)

    # 5. after/before vowel / consonant context
    if prev_is_v:
        # DEFAULT: a multi-letter vowel grapheme is read off its FIRST
        # letter here — the sound a following consonant abuts is normally
        # the digraph's opening letter (that is the whole-grapheme axis
        # below). A spec may opt a specific digraph INTO reading its
        # TRAILING letter instead via ``trailing_vowel_axis_digraphs``:
        # Old Irish ⟨ía úa⟩ spell a long-vowel-plus-offglide where the
        # *trailing* ⟨a⟩ sets quality under leathan le leathan, so ⟨n⟩ in
        # ⟨cían⟩ is broad, not slender off the digraph's opening ⟨í⟩
        # (Thurneysen 1946; McCone 2005). This is per-spec, per-grapheme
        # opt-in: every other spec's multi-letter vowel graphemes — German
        # ⟨eu äu⟩ before ⟨ch⟩, Modern Irish ⟨ae⟩ — keep the opening-letter
        # reading unchanged. BEFORE_* (line ~681) already reads the opening
        # letter of the FOLLOWING grapheme unconditionally, which is
        # correct: the sound a PRECEDING consonant abuts is always that
        # digraph's opening letter, regardless of this flag.
        trailing_axis = (
            spec is not None
            and len(prev_ctx.grapheme) > 1
            and prev_ctx.grapheme.lower() in {
                d.lower() for d in spec.trailing_vowel_axis_digraphs})
        prev_trailing = prev_ctx.grapheme[-1] if trailing_axis else prev_ctx.grapheme[0]
        pc = base_vowel_letter(prev_trailing)
        exact = _AFTER_EXACT.get(pc)
        if exact is not None:
            pos.append(exact)
        if trailing_axis and is_front_vowel(prev_trailing):
            pos.append(GraphemePosition.AFTER_FRONT_VOWEL)
        elif trailing_axis and is_back_vowel(prev_trailing):
            pos.append(GraphemePosition.AFTER_BACK_VOWEL)
        elif prev_ctx.is_front:
            pos.append(GraphemePosition.AFTER_FRONT_VOWEL)
        elif prev_ctx.is_back:
            pos.append(GraphemePosition.AFTER_BACK_VOWEL)
        # Palatal is decided by the neighbour's IPA, so a vowel *letter*
        # realised as a palatal glide (⟨i⟩/⟨y⟩ → /j/) is palatal too — mirror
        # the unconditional BEFORE_PALATAL emission so the two sides agree.
        if prev_ctx.is_palatal:
            pos.append(GraphemePosition.AFTER_PALATAL)
        pos.append(GraphemePosition.AFTER_VOWEL)
    elif (prev_ctx is not None and spec is not None and spec.inherent_vowel
            and _carries_nucleus(prev_ctx)):
        # The previous grapheme is a consonant LETTER of an abugida whose
        # inherent vowel was not suppressed. There is a vowel between it
        # and this grapheme even though none was written, so this slot is
        # after a vowel in every sense a rule can mean: Tibetan ⟨ལག⟩ is
        # [lak], the ⟨ག⟩ closing the syllable ⟨ལ⟩ opened rather than
        # opening one of its own. A letter whose inherent vowel IS
        # suppressed — a subjoined stack, a silenced prefix — does not
        # carry a nucleus and does not match. Restricted to abugidas
        # because only there does an unwritten vowel follow a consonant
        # letter by default; elsewhere a vowel inside a grapheme's IPA is
        # a mater lectionis or a CV unit, whose neighbour position the
        # specs already state for themselves.
        #
        # BOTH positions are emitted, most specific first. The neighbour is
        # a consonant letter that happens to carry a vowel, so it is after
        # a consonant as much as after a vowel, and a spec that keys
        # after_consonant on such a letter must keep reaching its entry —
        # emitting only AFTER_VOWEL here would silently take that entry
        # away from it.
        pos.append(GraphemePosition.AFTER_VOWEL)
        if prev_ctx.is_palatal:
            pos.append(GraphemePosition.AFTER_PALATAL)
        pos.append(GraphemePosition.AFTER_CONSONANT)
    elif prev_ctx is not None:
        # Preceding grapheme is a consonant: the palatal class (decided by
        # its IPA) is more specific than the generic AFTER_CONSONANT.
        if prev_ctx.is_palatal:
            pos.append(GraphemePosition.AFTER_PALATAL)
        pos.append(GraphemePosition.AFTER_CONSONANT)
    if next_is_v:
        pos.append(GraphemePosition.BEFORE_VOWEL)
    elif next_ctx is not None:
        pos.append(GraphemePosition.BEFORE_CONSONANT)

    # 6. nucleus fallback for vowels
    if is_vowel:
        pos.append(GraphemePosition.NUCLEUS)

    pos.append(GraphemePosition.DEFAULT)
    return pos


def positional_candidates(
    spec: LanguageSpec,
    grapheme: str,
    positions: Sequence[GraphemePosition],
) -> Optional[List[str]]:
    """First positional override matching *grapheme* over *positions*.

    Returns ``None`` when the grapheme has no ``positional_graphemes``
    entry at all (caller falls back to the flat table), or when it has an
    entry but none of *positions* is declared for it.
    """
    pg = spec.positional_graphemes.get(grapheme)
    if not pg:
        return None
    for position in positions:
        if position in pg:
            return pg[position]
    return None
