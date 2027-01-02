"""vowels — single shared owner of vowel-character classification.

:func:`is_orthographic_vowel` (a written vowel letter) and :func:`is_ipa_vowel`
(an IPA vocoid) answer different questions, so a character such as ``ø`` may
satisfy both. Callers match on the lowercased character.

:func:`is_front_vowel` and :func:`is_back_vowel` classify a letter by its base
after NFD decomposition (``e i y`` front, ``a o u`` back), when every
diacritic preserves the axis. A diaeresis fronts a back vowel, dotless ``ı``
and ``ø œ æ`` are front, and ``å`` is in neither class. Other scripts return
``False`` from both, and no character is both. See
``orthography2ipa/data/SCHEMA.md`` (positional graphemes).
"""
from __future__ import annotations

from typing import Optional
import unicodedata

from phonematcher import is_vowel_phone

__all__ = [
    "IPA_VOWEL_SYMBOLS",
    "LATIN_VOWEL_LETTERS",
    "SEMIVOWEL_LETTERS",
    "SEMIVOWEL_NUCLEUS",
    "SEMIVOWEL_MARGIN",
    "SEMIVOWEL_CONTEXTUAL",
    "is_basic_vowel_letter",
    "semivowel_role",
    "is_orthographic_vowel",
    "is_ipa_vowel",
    "is_front_vowel",
    "is_back_vowel",
    "is_palatal_consonant",
    "is_pharyngealized_consonant",
    "is_nucleus_only",
    "grapheme_is_vowel",
    "grapheme_vowel_axis",
    "base_vowel_letter",
    "sonority_class",
    "is_sibilant",
    "is_affricate",
    "is_voiced",
    "is_labial_approximant",
    "is_anterior",
    "is_palatal_glide",
    "is_lateral",
    "is_glottal",
    "place_class",
    "SYLLABIC_MARKS",
    "SONORITY_UNKNOWN",
    "SONORITY_STOP",
    "SONORITY_FRICATIVE",
    "SONORITY_NASAL",
    "SONORITY_LIQUID",
    "SONORITY_GLIDE",
    "SONORITY_VOWEL",
]

# ═══════════════════════════════════════════════════════════════════════════
# Orthographic vowels: Latin (incl. accented/diacritic forms) + Greek
# ═══════════════════════════════════════════════════════════════════════════

#: The five basic Latin vowel letters. Every Latin-script orthography writes
#: a vowel with each of them, which is what makes them the one Latin set that
#: needs no spec to interpret. ⟨y⟩ and ⟨w⟩ are not in it: see
#: :data:`SEMIVOWEL_LETTERS`.
LATIN_VOWEL_LETTERS = frozenset("aeiou")

_ORTHOGRAPHIC_VOWELS = LATIN_VOWEL_LETTERS | frozenset(
    # Latin accented forms
    "áéíóúàèìòùâêîôûãõäëïöüåæø"
    # Precomposed nasal vowels: ã and õ arrived with the accented forms
    # above; ẽ (U+1EBD), ĩ (U+0129) and ũ (U+0169) complete the set so the
    # written nasal vowels are recognised uniformly (Portuguese family and
    # downstream). Their front/back axis is handled by _vowel_axis, where
    # the combining tilde is axis-preserving (ẽ ĩ front; ũ back).
    "ẽĩũ"
    # Extended Latin diacritics
    "ąęėįųūīāēőűýěůŏŭıå"
    # Greek vowels: monotonic + accented + dialytika-tonos
    "αεηιουωάέήίόύώΐΰ"
    # Arabic short-vowel diacritics (harakat) and their nunation forms,
    # plus the superscript (dagger) alif. These combining marks ARE the
    # written vowels of fully-diacritized Arabic, so grapheme-context
    # reasoning (BEFORE_VOWEL / AFTER_VOWEL positional resolution) must
    # treat a consonant followed by a harakat as standing before a vowel.
    # sukūn (U+0652, vowel *absence*) is deliberately excluded.
    "ًٌٍَُِٰ"
    # Cyrillic vowel letters: East/South Slavic core (а е ё и о у ы э ю я),
    # Ukrainian і ї є, plus the grave-accented forms ѐ ѝ used to mark
    # stress in Bulgarian/Macedonian text. The glides ў (Belarusian /w/)
    # and й (/j/) are deliberately excluded, as are the vowel-less signs
    # ь and ъ.
    "аеёиоуыэюяіїєѐѝ"
    # Cyrillic vowel letters with no canonical decomposition. Unicode gives
    # each of them a name built on a vowel — SCHWA, BARRED O, STRAIGHT U,
    # STRAIGHT U WITH STROKE, LIGATURE A IE — and each is a vowel letter of a
    # living alphabet: ә ө ү ұ across Turkic and Mongolic (Kazakh writes all
    # four), ӕ in Ossetian. Because they decompose to nothing, no base-letter
    # rule can reach them; they have to be named here.
    #
    # The letters whose Unicode name is not built on a vowel are DEFERRED, not
    # handled: the Bulgarian yer ⟨ъ⟩ (⟨ɤ⟩ in bg.json), the yat ⟨ѣ⟩ and the
    # yuses ⟨ѫ ѧ⟩ in cu/orv, and ⟨ԑ⟩ in enf are all written vowels their specs
    # map to a single vowel, yet grapheme_is_vowel still calls them consonants
    # and no spec can override that — none of those specs declares
    # vowel_graphemes, and the closed-inventory rule ignores the grapheme table
    # for Cyrillic anyway. Naming them by Unicode name would be wrong (their
    # names are not built on a vowel) and naming them by hand would need a
    # criterion this set does not have, so they wait for a spec-level channel.
    "әөүұӕ"
)

#: Cyrillic letters that decompose to a vowel base but are glides, not vowels.
#: ⟨й⟩ is ⟨и⟩ under a breve and ⟨ў⟩ is ⟨у⟩ under a breve, yet both write a
#: glide, so the base-letter fallback in :func:`is_orthographic_vowel` must
#: refuse them by name. The breve is the shared cross-linguistic device: every
#: Cyrillic orthography that uses these letters uses them for the same two
#: glides, which is why this is one engine-level set and not a per-spec
#: declaration.
#:
#: ⟨й⟩ = /j/: "The phoneme /j/ corresponds to <й> only in syllable-final
#: position or before <o>" — Pompino-Marschall, Steriopolo & Żygis (2017),
#: "Ukrainian", Journal of the International Phonetic Association 47(3),
#: 349–357, p. 352. doi:10.1017/S0025100316000372
#:
#: ⟨ў⟩ = /w/: Bird & Litvin (2021), "Belarusian", Journal of the International
#: Phonetic Association 51(3), 450–467, doi:10.1017/S0025100319000288, places
#: /w/ after vowels in coda position only, and spells every example of it with
#: ⟨ў⟩ — браў, праўда, шоўк, поўны — with толк 'sense' vs. тоўк 'he ground' as
#: the contrast that makes it a phoneme.
_GLIDES_WITH_VOWEL_BASE = frozenset("йў")

#: Latin letters that write a vowel in some orthographies and a consonant in
#: others. ⟨y⟩ "mostly represents a vowel and seldom a consonant" in English,
#: "and in other orthographies it may represent a vowel or a consonant"; ⟨w⟩
#: is used "in Welsh and Cornish to represent the vowel /u/ as well as the
#: related approximant consonant /w/" (Wikipedia, "Y" and "W"). No closed
#: letter set can say which one a word holds, so a spec's own grapheme table
#: decides it: see :func:`semivowel_role`.
SEMIVOWEL_LETTERS = frozenset("yw")

#: The three answers :func:`semivowel_role` gives.
SEMIVOWEL_NUCLEUS = "nucleus"
SEMIVOWEL_MARGIN = "margin"
SEMIVOWEL_CONTEXTUAL = "contextual"


# ═══════════════════════════════════════════════════════════════════════════
# IPA vowels (vocoids)
# ═══════════════════════════════════════════════════════════════════════════

_IPA_VOWELS = frozenset(
    "aeiou"
    # Core IPA vowel symbols
    "ɛɔəɨʉɯæɐʌɒœøɪʏʊɤɵɞɑ"
    # Additional IPA vowel symbols
    "ɘɚɜɝɶy"
    # Precomposed nasal vowels used as IPA transcription output
    "ãẽĩõũ"
    # Combining diacritics stress._VOWELS treated as part of a vowel
    # nucleus: combining tilde (nasalization) and combining inverted
    # breve below (non-syllabic).
    "̯̃"
)


#: The IPA vowel symbols themselves, without the combining marks
#: :data:`_IPA_VOWELS` carries for nucleus runs. A caller that scans a
#: transcription one character at a time, such as the dialect transforms,
#: tests membership here.
IPA_VOWEL_SYMBOLS = frozenset(c for c in _IPA_VOWELS
                              if not unicodedata.combining(c))


# ═══════════════════════════════════════════════════════════════════════════
# Front / back orthographic vowel classes (for c/g-style softening rules)
# ═══════════════════════════════════════════════════════════════════════════

# A character not covered by an explicit rule below is NFD-decomposed to its
# base letter and classified by that base — but ONLY when every combining mark
# preserves the front/back axis. Marks that CHANGE the axis (diaeresis/umlaut
# U+0308 fronts a back vowel; ring U+030A) are never stripped; those forms are
# handled explicitly or left unclassified. This is why "e/i/y plus accents"
# holds for caron, macron, ogonek, breve and dotless variants too (ě ī ą ŭ ı)
# without hand-listing each one.

# Base vowel letters once axis-preserving diacritics are removed.
#: Base letters classified on the front/back axis. Greek is included —
#: Modern Greek ⟨ε η ι υ⟩ are all front (υ merged into /i/ by iotacism;
#: Holton, Mackridge & Philippaki-Warburton ch. 1.1) and ⟨α ο ω⟩ back —
#: because the class positions (BEFORE_FRONT_VOWEL …) must work for
#: Greek text: the velar palatalization κ→[c]/γ→[ʝ]/χ→[ç] is conditioned
#: on exactly this axis. Accented forms (ά έ ή ί ό ύ ώ) classify through
#: the axis-preserving acute below; dialytika (ϊ ϋ ΐ ΰ) is
#: axis-preserving for the already-front ι/υ, listed explicitly since
#: the Latin diaeresis rule (back → front) does not apply.
_FRONT_BASE = frozenset("eiy" "εηιυ")
_BACK_BASE = frozenset("aou" "αοω")

# Combining diacritics that keep the base vowel's front/back axis: acute,
# grave, circumflex, caron/háček, macron, breve, ogonek, dot-above, dot-below,
# tilde. (Written as \u escapes; these are zero-width combining codepoints.)
_AXIS_PRESERVING_MARKS = frozenset(
    "́"  # combining acute       (á é í ó ú ý …)
    "̀"  # combining grave       (à è ì ò ù …)
    "̂"  # combining circumflex  (â ê î ô û …)
    "̌"  # combining caron       (ě ǐ ǒ ǔ …)
    "̄"  # combining macron      (ā ē ī ō ū …)
    "̆"  # combining breve       (ă ĕ ĭ ŏ ŭ …)
    "̨"  # combining ogonek      (ą ę į ų …)
    "̇"  # combining dot above   (ė ; İ → i̇ under lowercasing)
    "̣"  # combining dot below
    "̃"  # combining tilde       (ã ẽ ĩ õ ũ)
    "͂"  # combining perispomeni (Greek ᾶ ῆ ῖ ῦ ῶ) — a pitch/length
            # mark, never a quality mark, so the base keeps its axis
)

# Characters whose class does NOT come from stripping an axis-preserving mark —
# the mark changes the axis (diaeresis → front rounded) or the letter does not
# decompose. These are the only hand-maintained members.
_FRONT_EXPLICIT = frozenset(
    # diaeresis / umlaut → front (rounded, or already-front base)
    "ä" "ö" "ü" "ë" "ï" "ÿ"
    # dotless i does not decompose to base ⟨i⟩; patterns with ⟨i⟩
    "ı"
    # non-decomposing front / front-rounded letters
    "ø" "œ" "æ"
    # Greek dialytika forms: ι/υ are already front, the mark only breaks
    # a digraph, never changes the axis. ῗ ῧ add a perispomeni on top of it.
    "ϊ" "ϋ" "ΐ" "ΰ" "ῗ" "ῧ"
)

# Ring vowels (å, ẙ) genuinely straddle the axis — Scandinavian ⟨å⟩ ≈ /ɔ o/ is
# back-leaning yet spelled from ⟨a⟩. Left out of BOTH classes rather than
# forced into one.
_AXIS_AMBIGUOUS = frozenset("å" "ẙ")


def base_vowel_letter(ch: str) -> str:
    """The bare base vowel letter for *ch* once axis-preserving diacritics are
    stripped, else *ch* lowercased unchanged.

    ``é ê`` → ``e``; ``í`` → ``i``; ``ó ô`` → ``o``; ``á â ã`` → ``a``. Marks
    that change the front/back axis (diaeresis ``ü``, ring ``å``) and
    non-decomposing letters (``ø œ æ``) are preserved, so callers that key on
    the plain letter (e.g. the ``before_e``/``before_i`` softening positions)
    treat an accented front vowel like its base without misclassifying a form
    whose diacritic shifted the axis. Purely orthographic and script-neutral —
    the same rule that lets ``é è ê`` share ⟨e⟩'s front/back axis above.
    """
    if not ch:
        return ch
    c = ch.lower()
    decomposed = unicodedata.normalize("NFD", c)
    base = decomposed[0]
    marks = decomposed[1:]
    if marks and all(m in _AXIS_PRESERVING_MARKS for m in marks):
        return base
    return c


def _vowel_axis(ch: str):
    """Return ``"front"``, ``"back"`` or ``None`` for a single character.

    Explicit sets win first (axis-changing diacritics and non-decomposing
    letters); otherwise the character is NFD-decomposed and, when every
    combining mark preserves the axis, classified by its base letter.
    Case-insensitive.
    """
    if not ch:
        return None
    c = ch.lower()
    if c in _AXIS_AMBIGUOUS:
        return None
    if c in _FRONT_EXPLICIT:
        return "front"
    decomposed = unicodedata.normalize("NFD", c)
    base = decomposed[0]
    marks = decomposed[1:]
    if marks and not all(m in _AXIS_PRESERVING_MARKS for m in marks):
        # An axis-changing or unrecognised mark is present — do not guess.
        return None
    if base in _FRONT_BASE:
        return "front"
    if base in _BACK_BASE:
        return "back"
    return None


def is_orthographic_vowel(ch: str) -> bool:
    """Return True if *ch* is a written (Latin or Greek) vowel letter, case-insensitively.

    A vowel letter with a diacritic is the same vowel letter (⟨ư⟩ is ⟨u⟩ with a horn,
    ⟨ế⟩ is ⟨e⟩ under a circumflex and a tone mark). The table cannot list every
    precomposed form (Vietnamese writes sixty-seven), so a character outside it is
    decomposed and its base retried, as :func:`is_ipa_vowel` does. The retry runs on
    any base that the table names, in any script (Cyrillic ⟨ӧ⟩, Greek ⟨ᾱ⟩). That matters
    for Cyrillic and Greek, whose letters :func:`grapheme_is_vowel` treats as a closed
    inventory, where a missed vowel letter is called a consonant.

    Two guards keep the retry honest. Every mark stripped must be a combining mark, and
    the glides ⟨й⟩ and ⟨ў⟩, which decompose to ⟨и⟩ and ⟨у⟩ but write /j/ and /w/, are
    refused.
    """
    if not ch:
        return False
    lowered = ch.lower()
    if lowered in _ORTHOGRAPHIC_VOWELS:
        return True
    if lowered in _GLIDES_WITH_VOWEL_BASE:
        return False
    decomposed = unicodedata.normalize("NFD", lowered)
    if decomposed == lowered:
        return False
    return decomposed[0] in _ORTHOGRAPHIC_VOWELS and all(
        unicodedata.combining(m) for m in decomposed[1:]
    )


def is_basic_vowel_letter(ch: str) -> bool:
    """Whether *ch* is one of :data:`LATIN_VOWEL_LETTERS` under any diacritic.

    ⟨à⟩, ⟨ò⟩ and ⟨ü⟩ qualify through their base letter; ⟨y⟩ never does,
    because whether it writes a vowel depends on the orthography.
    """
    base = unicodedata.normalize("NFD", ch.lower())[:1]
    return base in LATIN_VOWEL_LETTERS


def _first_segment(ipa: str) -> str:
    """The first character of *ipa* with the combining marks written on it."""
    end = 1
    while end < len(ipa) and unicodedata.combining(ipa[end]):
        end += 1
    return ipa[:end]


def semivowel_role(letter: str, graphemes,
                   conditioned: bool = False) -> Optional[str]:
    """How a :data:`SEMIVOWEL_LETTERS` letter takes part in syllables of a spec.

    *graphemes* is the flat grapheme table, and *conditioned* tells whether the positional
    rules choose among the letter's readings. From its entry:

    - only vowels: :data:`SEMIVOWEL_NUCLEUS` (Finnish ⟨y⟩ /y/);
    - only consonants or glides, or only inside multigraphs: :data:`SEMIVOWEL_MARGIN`
      (Indonesian ⟨y⟩ /j/, Catalan ⟨ny⟩ /ɲ/);
    - both, with a positional rule or a consonant first: :data:`SEMIVOWEL_CONTEXTUAL`
      (Spanish ⟨y⟩ in ⟨mayo⟩, ⟨rey⟩, ⟨rugby⟩);
    - both, a vowel first and no positional rule: :data:`SEMIVOWEL_NUCLEUS` (Portuguese ⟨y⟩);
    - not in the table: ``None``, and the caller keeps its letter-shape test.

    A reading writes a vowel when its first segment is [+syllabic] (/ʏ/, /əi/; not /i̯/, /wa/).
    """
    readings = graphemes.get(letter)
    if readings is None:
        if any(letter in key for key in graphemes):
            return SEMIVOWEL_MARGIN
        return None
    kinds = {bool(ipa) and is_vowel_phone(_first_segment(ipa))
             for ipa in readings}
    if kinds == {True}:
        return SEMIVOWEL_NUCLEUS
    if True not in kinds:
        return SEMIVOWEL_MARGIN
    if not conditioned and is_vowel_phone(_first_segment(readings[0])):
        return SEMIVOWEL_NUCLEUS
    return SEMIVOWEL_CONTEXTUAL


def is_ipa_vowel(ch: str) -> bool:
    """Return True if *ch* is an IPA vowel symbol (vocoid).

    Comparison is case-insensitive: *ch* is lowercased before the
    lookup, so callers do not need to lowercase it themselves.

    A vowel carrying a diacritic that Unicode also encodes precomposed is the
    same vowel: ⟨à⟩ (U+00E0) is /a/ with a tone mark, not a new vocoid. The
    membership table lists base symbols, so a precomposed character is
    canonically decomposed and retried on its base before the answer is "no".
    """
    if not ch:
        return False
    if ch.lower() in _IPA_VOWELS:
        return True
    base = unicodedata.normalize("NFD", ch)
    return base != ch and base[0].lower() in _IPA_VOWELS


# ═══════════════════════════════════════════════════════════════════════════
# Palatal / palato-alveolar consonants (for "before/after a palatal" rules)
# ═══════════════════════════════════════════════════════════════════════════
#
# The mirror of the front/back vowel classes on the *consonant* side: a class
# predicate that answers "does this IPA symbol denote a palatal or
# palato-alveolar consonant?" so a spec can condition a grapheme's realisation
# (or an allophone rule) on being adjacent to one — e.g. European Portuguese
# stressed /e/ → [ɐ] before ⟨lh⟩ (/ʎ/), or nasalisation before a palatal.
#
# Unlike the vowel classes (which read the written *letter*), the palatal test
# reads the *IPA* a grapheme maps to — palatality is a property of the sound,
# and the same letter maps to a palatal in one language and not another. The
# single-symbol members are the palatal and palato-alveolar / alveolo-palatal
# obstruents, nasal, lateral and glide; the two-symbol members are the
# palato-alveolar and alveolo-palatal affricates, whose leading segment (⟨t⟩ /
# ⟨d⟩) is *not* itself palatal, so they must be matched as a prefix. A tie-bar
# (U+0361, ``t͡ʃ``) is stripped before matching so both ``tʃ`` and ``t͡ʃ`` count.

# Single palatal / palato-alveolar / alveolo-palatal IPA symbols.
_PALATAL_SINGLE = frozenset(
    "ʎ"   # palatal lateral approximant   (pt/gl ⟨lh⟩)
    "ɲ"   # palatal nasal                 (pt/gl ⟨nh⟩, es ⟨ñ⟩)
    "ʃ"   # voiceless palato-alveolar fric (⟨ch⟩/⟨x⟩)
    "ʒ"   # voiced palato-alveolar fric    (⟨j⟩/⟨g⟩)
    "j"   # palatal approximant           (⟨y⟩/⟨i⟩ glide)
    "c"   # voiceless palatal stop
    "ɟ"   # voiced palatal stop
    "ç"   # voiceless palatal fricative
    "ʝ"   # voiced palatal fricative
    "ɕ"   # voiceless alveolo-palatal fric
    "ʑ"   # voiced alveolo-palatal fric
    "ɥ"   # labial-palatal approximant
)

# Affricates whose *first* segment is a coronal stop, not a palatal — matched
# as a prefix of the (tie-bar-stripped) IPA string.
_PALATAL_AFFRICATES = ("tʃ", "dʒ", "tɕ", "dʑ")

# Combining tie bar (U+0361) joining an affricate's two symbols.
_TIE_BAR = "͡"


def is_palatal_consonant(ipa: str) -> bool:
    """Return True if *ipa* denotes a palatal / palato-alveolar consonant.

    The consonant-side mirror of :func:`is_front_vowel` / :func:`is_back_vowel`:
    it classifies an *IPA* string (a grapheme's realisation), not a written
    letter. ``True`` for the palatal and palato-alveolar / alveolo-palatal
    obstruents, nasal, lateral and glide — ``ʎ ɲ ʃ ʒ j c ɟ ç ʝ ɕ ʑ ɥ`` — and
    the affricates ``tʃ dʒ tɕ dʑ`` (with or without a tie bar, ``t͡ʃ``).
    ``False`` for every non-palatal segment (``s t k`` …) and for vowels.

    Only the leading segment is inspected, so a phoneme string carrying a
    following length mark or diacritic (``ʃː``, ``ɲʲ``) still classifies by its
    palatal head. The argument is the IPA a grapheme maps to; membership
    delegates here so ``BEFORE_PALATAL`` / ``AFTER_PALATAL`` positions and the
    ``"palatal"`` allophone-rule class share one definition.
    """
    if not ipa:
        return False
    s = ipa.replace(_TIE_BAR, "")
    for aff in _PALATAL_AFFRICATES:
        if s.startswith(aff):
            return True
    return s[0] in _PALATAL_SINGLE


#: IPA pharyngealization diacritic (U+02E4, MODIFIER LETTER SMALL REVERSED
#: GLOTTAL STOP), the standard mark for a "emphatic" / secondarily
#: pharyngealized consonant (``sˤ dˤ tˤ ðˤ``, and dialectally ``ɮˤ``).
_PHARYNGEALIZATION = "ˤ"


def is_pharyngealized_consonant(ipa: str) -> bool:
    """Return True if *ipa* denotes a pharyngealized ("emphatic") consonant.

    A feature test: any IPA string with the diacritic ``ˤ`` (U+02E4) qualifies, for any
    base consonant and any language (Arabic ``sˤ dˤ tˤ ðˤ``, Watson 2002; Davis 1995). It
    mirrors :func:`is_palatal_consonant`, and both back the ``"palatal"`` and
    ``"emphatic"`` allophone-rule neighbour classes. Only the first segment with its
    diacritics matters, so a further length mark does not change the answer.
    """
    if not ipa:
        return False
    return _PHARYNGEALIZATION in ipa


def is_front_vowel(ch: str) -> bool:
    """Return True if *ch* is a **front** orthographic vowel letter.

    Front vowels are ``e i y`` and any letter that decomposes to them under
    an axis-preserving diacritic (``é ě ī į ý …``), plus the front rounded /
    diaeresis letters ``ä ë ï ö ü ÿ ø œ æ`` and dotless ``ı``. They trigger
    "soft" realisations in Romance c/g softening and comparable rules. See
    the module docstring for the borderline classifications.

    Comparison is case-insensitive: *ch* is lowercased before the lookup.
    """
    return _vowel_axis(ch) == "front"


def is_back_vowel(ch: str) -> bool:
    """Return True if *ch* is a **back** orthographic vowel letter.

    Back vowels are ``a o u`` and any letter that decomposes to them under an
    axis-preserving diacritic (``á â ã ā ą ō ú …``). They keep the "hard"
    realisation in Romance c/g softening. Ring ``å`` is deliberately excluded
    (see the module docstring). Comparison is case-insensitive.
    """
    return _vowel_axis(ch) == "back"


# ═══════════════════════════════════════════════════════════════════════════
# Script-agnostic vowel-hood: spec data first, Unicode second
# ═══════════════════════════════════════════════════════════════════════════
#
# The letter sets above enumerate written vowels for the scripts they cover.
# They cannot be extended per script — a list of "which letters are vowels" is
# language/script knowledge, and that belongs in DATA, not in the engine.
# Devanagari, Cyrillic, Arabic letters, Tamil, Hebrew, Thai and every script the
# library has never seen must still be able to answer "is this grapheme an
# orthographic vowel?", because that answer is what makes INTERVOCALIC /
# BEFORE_VOWEL / AFTER_FRONT_VOWEL and the vowel-conditioned allophone classes
# fire at all. When it silently answers "no" for a whole script, every such rule
# in that script's spec is inert.
#
# :func:`grapheme_is_vowel` answers it from three sources, in order:
#
# 1. The letter sets above — unchanged, and *authoritative* (see below).
# 2. **The spec's own data**: a grapheme whose flat-table IPA is a syllable
#    nucleus and nothing else (a vowel, or a syllabic consonant like /r̩/) IS an
#    orthographic vowel. This needs zero new tables and
#    generalises to any script: the spec already says what each grapheme sounds
#    like, and vowel-hood is derivable from that.
# 3. **Unicode**, where the spec is silent: a character whose Unicode NAME
#    marks it a vowel (``DEVANAGARI VOWEL SIGN AA``, ``TAMIL VOWEL SIGN I``,
#    ``… LETTER VOCALIC R``) is a vowel. This is a Unicode property, not a
#    per-script list.
#
# **Where the letter sets are authoritative (why Latin/Greek cannot change).**
# Sources 2 and 3 are only consulted for characters the letter sets have no
# jurisdiction over. Jurisdiction is derived from the sets themselves, not
# hardcoded: for each member we take its script (from its Unicode name) and
# whether it is a combining mark, and the resulting (script, is-mark) pairs are
# the closed inventories. The Latin and Greek members are *letters*, so the sets
# enumerate those scripts' vowel LETTERS exhaustively — a Latin letter absent
# from them (⟨y⟩, ⟨w⟩, ⟨r⟩) is a consonant letter by that closed inventory, and
# stays one no matter what IPA a spec gives it. The Arabic members are the
# harakat — *marks* — so the sets close Arabic COMBINING MARKS only; Arabic
# letters (⟨ا⟩ → /aː/, ⟨و⟩, ⟨ي⟩) fall through to the spec, as they must.
# Consequence: for Latin and Greek, :func:`grapheme_is_vowel` returns exactly
# what :func:`is_orthographic_vowel` returned before, by construction.

#: Combining marks that make the segment they attach to SYLLABIC — the IPA
#: syllabicity marks (U+0329 below, U+030D above). They are what makes /r̩/ a
#: nucleus rather than an onset. Shared with :mod:`orthography2ipa.phonetok`.
SYLLABIC_MARKS = "̩̍"


def is_nucleus_only(ipa: str) -> bool:
    """True if *ipa* is nothing but syllable nucleus.

    A nucleus is a vowel or a syllabic consonant (/r̩/, /l̩/), and every segment must be
    one. Length, nasality, tone and other diacritics ride with their base (``aː``, ``ẽ``).
    An abugida consonant with a vowel (⟨क⟩ /kə/) is not a vowel: inspecting only the
    leading segment would make every consonant of the script a vowel. A multigraph that
    is a whole syllable (Arabic ⟨ال⟩ /al/) is not a vowel either, because treating it as
    one makes the next grapheme wrongly ``AFTER_VOWEL``. The one exception is a leading
    on-glide: the iotated Cyrillic letters ⟨я е ё ю⟩ (/ja je jo ju/) are vowel letters. A
    bare glide (⟨й⟩, ⟨य⟩ /j/) is not.
    """
    if not ipa:
        return False
    found = False
    i = 0
    n = len(ipa)
    if n > 1 and ipa[0] in _ONGLIDES:
        # A leading glide does not make the grapheme a consonant: the iotated
        # Cyrillic vowel letters ⟨я е ё ю⟩ → /ja je jo ju/ are vowel letters
        # whose realisation carries an on-glide. Only a LEADING one is allowed,
        # and only with a nucleus behind it, so /j/ alone (⟨й⟩, ⟨य⟩) stays a
        # consonant.
        i = 1
    while i < n:
        ch = ipa[i]
        nxt = ipa[i + 1] if i + 1 < n else ""
        if nxt and nxt in SYLLABIC_MARKS:
            # A syllabic consonant (/r̩/): base + syllabicity mark = a nucleus.
            found = True
            i += 2
            continue
        if unicodedata.combining(ch) or unicodedata.category(ch) in ("Lm", "Sk"):
            # Length mark, tone letter, nasalisation, stress mark …: a modifier
            # on the preceding segment, never a segment of its own — and never a
            # nucleus by itself. A grapheme realised as a bare mark (the
            # Devanagari anusvāra ⟨ं⟩ → nasalisation) is NOT a vowel: counting
            # it as one makes a following consonant wrongly INTERVOCALIC
            # (⟨अंडा⟩ would flap its ⟨ड⟩).
            i += 1
            continue
        if is_ipa_vowel(ch):
            found = True
            i += 1
            continue
        return False  # a consonant: this grapheme is not a written vowel
    return found


# Tokens in a Unicode character NAME that mark the character a written vowel.
# "VOWEL" covers the Brahmic/Thai/Khmer vowel signs and letters ("DEVANAGARI
# VOWEL SIGN AA", "TAMIL VOWEL SIGN I"); "VOCALIC" covers the syllabic-liquid
# vowel letters ("DEVANAGARI LETTER VOCALIC R"), whose IPA is a consonant plus
# a vowel and so is not nucleus-initial.
_UNICODE_VOWEL_NAME_TOKENS = ("VOWEL", "VOCALIC")


def _script_key(ch: str):
    """A (script, is-combining-mark) key for *ch*, derived from Unicode.

    The script is the first word of the character's Unicode name (``LATIN``,
    ``GREEK``, ``ARABIC``, ``DEVANAGARI`` …) — the stdlib exposes no script
    property, and the name prefix IS the script for letters and marks. Returns
    ``None`` for unnamed characters.
    """
    try:
        name = unicodedata.name(ch)
    except ValueError:
        return None
    return name.split()[0], unicodedata.combining(ch) != 0


#: The (script, is-mark) inventories the letter sets above enumerate
#: exhaustively — derived from their own members, never hardcoded. For these,
#: absence from the sets means "not a vowel" and no other source is consulted.
_CLOSED_INVENTORIES = frozenset(
    key for key in (_script_key(c) for c in _ORTHOGRAPHIC_VOWELS)
    if key is not None
)


def _is_letter_or_mark(ch: str) -> bool:
    """True if *ch* is a Unicode letter or combining mark — the only two
    categories a written vowel can belong to."""
    return unicodedata.category(ch)[0] in ("L", "M")


def _closed(ch: str) -> bool:
    """True if *ch* falls inside an inventory the letter sets close."""
    key = _script_key(ch)
    return key is not None and key in _CLOSED_INVENTORIES


def _unicode_says_vowel(ch: str) -> bool:
    try:
        name = unicodedata.name(ch)
    except ValueError:
        return False
    return any(tok in name for tok in _UNICODE_VOWEL_NAME_TOKENS)


def grapheme_is_vowel(grapheme: str, ipa=(), vowel_overrides=frozenset()) -> bool:
    """True if *grapheme* is an orthographic vowel, in any script.

    *ipa* is the grapheme's flat-table candidate list (``spec.graphemes``), never its
    positionally resolved realisation, because positional resolution asks this question.
    *vowel_overrides* is the spec's ``vowel_graphemes``: whole grapheme strings that are
    vowel letters whatever the closed-inventory letter sets say (Hmong RPA ⟨w⟩ /ɨ/). It is
    checked first. Without an override the order is the Latin, Greek and harakat letter
    sets, then the spec's own IPA (nucleus-initial means vowel), then the Unicode name of
    the character.
    """
    if not grapheme:
        return False
    if grapheme in vowel_overrides:
        return True
    ch = grapheme[0]
    if is_orthographic_vowel(ch):
        return True
    if not _is_letter_or_mark(ch):
        # A written vowel is a letter or a mark. Symbols, digits and
        # punctuation never are — including the ASCII symbols a
        # transliteration scheme presses into service (Buckwalter ⟨>⟩, ⟨&⟩).
        return False
    if _closed(ch):
        return False
    primary = ipa[0] if ipa else ""
    if is_nucleus_only(primary):
        return True
    return _unicode_says_vowel(ch)


#: IPA vowel symbols by front/back axis, read off the IPA vowel chart (this is
#: IPA knowledge, not language knowledge). Central vowels (ɨ ʉ ə ɘ ɜ ɞ ɐ) belong
#: to neither axis and are deliberately omitted, exactly as ⟨å⟩ is omitted from
#: the orthographic classes.
#: IPA on-glides. A grapheme realised as glide + nucleus is still a vowel letter
#: (Cyrillic ⟨я⟩ → /ja/); a grapheme realised as a bare glide is not (⟨й⟩ → /j/).
_ONGLIDES = frozenset("jwɥ")

_IPA_FRONT = frozenset("iyɪʏeøɛœæaɶ")
_IPA_BACK = frozenset("uʊɯoɤɔɑɒʌ")


def _ipa_axis(ipa: str):
    if not ipa:
        return None
    for c in ipa:
        if c in _IPA_FRONT:
            return "front"
        if c in _IPA_BACK:
            return "back"
        if is_ipa_vowel(c):
            return None  # a central vowel: on neither axis
    return None


def grapheme_vowel_axis(grapheme: str, ipa=(), vowel_overrides=frozenset()):
    """``"front"`` / ``"back"`` / ``None`` for *grapheme*, in any script.

    Latin and Greek keep the orthographic letter classification exactly (the
    letter sets close those inventories, so ⟨å⟩ stays axis-less and ⟨y⟩ stays
    non-vowel). Everywhere else the axis is read off the IPA the spec maps the
    grapheme to — ⟨ि⟩ → /ɪ/ is front, ⟨ु⟩ → /ʊ/ is back — so
    ``before_front_vowel`` / ``before_back_vowel`` work outside Latin too.

    *vowel_overrides* mirrors :func:`grapheme_is_vowel`'s parameter of the same
    name: a grapheme the spec declares a vowel letter (e.g. Hmong RPA ⟨w⟩)
    skips the closed-inventory letter-axis lookup — which would otherwise
    return ``None`` for a consonant letter — and its axis is derived from the
    spec's IPA instead, exactly as it is for non-Latin scripts.
    """
    if not grapheme:
        return None
    ch = grapheme[0]
    if grapheme not in vowel_overrides:
        axis = _vowel_axis(ch)
        if axis is not None:
            return axis
        if _closed(ch):
            return None
    if not _is_letter_or_mark(ch):
        return None
    if not grapheme_is_vowel(grapheme, ipa, vowel_overrides):
        return None
    return _ipa_axis(ipa[0] if ipa else "")


# ═══════════════════════════════════════════════════════════════════════════
# Sonority — the scale syllable structure is built on
# ═══════════════════════════════════════════════════════════════════════════
#
# The Sonority Sequencing Principle (Selkirk 1984; Blevins, "The Syllable in
# Phonological Theory", in Goldsmith ed., *The Handbook of Phonological
# Theory*, Blackwell 1995, § 2): sonority rises from the edge of a syllable
# toward its nucleus and falls away from it.
#
# The scale below is the coarse universal one — stop < fricative < nasal <
# liquid < glide < vowel — read off the phonological FEATURES of the segment
# rather than a symbol list, so it works for any script the engine loads.
# Four classes cannot be read off the feature table correctly and are named
# instead; each is a phonological class, not a phonetic one, and each is
# cited where it is defined below: affricates, rhotics, glottals and
# prenasalized stops.

SONORITY_UNKNOWN = 0
SONORITY_STOP = 1
SONORITY_FRICATIVE = 2
SONORITY_NASAL = 3
SONORITY_LIQUID = 4
SONORITY_GLIDE = 5
SONORITY_VOWEL = 6

#: feature indices, mirroring ``orthography2ipa.distance._FEATURE_NAMES``
_F_SYLLABIC = 0
_F_SONORANT = 1
_F_CONSONANTAL = 2
_F_CONTINUANT = 3
_F_NASAL = 6
_F_STRIDENT = 7
_F_VOICE = 8
_F_CORONAL = 12
_F_LABIAL = 14
_F_HIGH = 15
_F_BACK = 17

#: The tie bars. ``t͡s`` and ``ts`` are the SAME affricate written two ways,
#: and a classifier whose verdict depends on whether U+0361 happens to be
#: present is not classifying anything.
_TIE_BARS = "͜͡"

#: The affricates, as bare sequences. An affricate is a stop with a fricative
#: release and it patterns as a STOP in syllable structure — /t͡s/ opens a
#: syllable exactly where /t/ does (Blevins 1995, § 2: affricates take the
#: obstruent/stop position on the sonority scale, their fricative release
#: notwithstanding). The feature table cannot be asked: it raises on a mark it
#: does not know (⟨tsʰ⟩), and its ``delayed_release`` is True for plain ⟨ɕ⟩, so
#: the class is named.
_AFFRICATE_SEQUENCES = frozenset((
    "ts", "dz", "tʃ", "dʒ", "tɕ", "dʑ", "ʈʂ", "ɖʐ", "tʂ", "dʐ", "pf", "bv",
    "tɬ", "dɮ", "kx", "ɡɣ", "qχ", "tθ", "dð", "cç", "ɟʝ",
))

#: The rhotics. Rhotic is a PHONOLOGICAL class, not a phonetic one: its
#: members range from taps to trills to uvular fricatives and share no single
#: articulatory property, yet they pattern alike — as liquids — in syllable
#: structure everywhere (Ladefoged & Maddieson, *The Sounds of the World's
#: Languages*, Blackwell 1996, § 7.1; Wiese 2001, "The phonology of /r/").
#: French ⟨r⟩ is /ʁ/, a voiced uvular *fricative* by its features, and ⟨br⟩ is
#: nonetheless a licit onset — so the class has to be named, or every French
#: obstruent+r onset would be judged ill-formed.
_RHOTICS = frozenset("rɾɹɻʀʁɽɺ")

#: The glottals. The feature table marks /h ɦ/ [+sonorant], which would put
#: them at the liquid tier and make /bh/ a rising onset — it is not one.
#: They are placeless obstruents and take the fricative tier; /ʔ/ is a stop
#: (Ladefoged & Maddieson 1996, § 3.6).
_GLOTTAL_FRICATIVES = frozenset("hɦɧ")
_GLOTTAL_STOPS = frozenset("ʔ")

#: Prenasalization diacritics. A prenasalized stop /ᵐb ⁿd ᵑɡ/ is ONE segment
#: and patterns as the stop it is built on, not as a nasal (Ladefoged &
#: Maddieson 1996, § 9.3). The feature table classified ``ⁿd`` as a stop and
#: ``ᵐb`` as unknown, which is the same segment type answered two ways.
_PRENASAL_MARKS = "ᵐⁿᶬᶯᶮᵑᶰ"

#: Latin letters that stand in for an IPA symbol the feature table keys under
#: a different codepoint. ⟨g⟩ (U+0067) is not IPA ⟨ɡ⟩ (U+0261), yet specs
#: write both.
_PHONE_ALIASES = {"g": "ɡ"}

#: Both memos are keyed by IPA SEGMENTS, which come from spec data and are
#: therefore a small closed set — but a caller may hand in arbitrary text, so
#: they are bounded rather than trusted.
_MEMO_MAX = 4096
_sonority_memo: dict = {}
_place_memo: dict = {}


def _memoize(memo: dict, key: str, value):
    if len(memo) >= _MEMO_MAX:
        memo.clear()
    memo[key] = value
    return value


def _phone_vector(ipa: str):
    """The 23-feature vector of *ipa*, or ``None``."""
    from orthography2ipa.feats import vectorize_phones
    try:
        return vectorize_phones(ipa)
    except (ValueError, KeyError, IndexError):
        return None


def _normalize_segment(ipa: str) -> str:
    """Strip the writing-only marks so equal segments compare equal.

    Tie bars and the prenasalization diacritic carry no tier of their own;
    a length or stress mark riding on a consonant carries none either.
    """
    out = "".join(ch for ch in ipa
                  if ch not in _TIE_BARS and ch not in _PRENASAL_MARKS)
    return _PHONE_ALIASES.get(out, out)


def is_affricate(ipa: str) -> bool:
    """Whether *ipa* is an affricate, tie bar or no tie bar."""
    return _normalize_segment(ipa)[:2] in _AFFRICATE_SEQUENCES


def sonority_class(ipa: str) -> int:
    """Sonority tier of the IPA segment *ipa* on the universal scale.

    Returns one of :data:`SONORITY_STOP` to :data:`SONORITY_VOWEL`, or
    :data:`SONORITY_UNKNOWN` for an empty realisation or a symbol outside the feature
    table. The tier is derived: a vocoid or a segment with a syllabicity mark is a vowel,
    a sonorant that is not consonantal is a glide, a nasal sonorant is a nasal, any other
    sonorant is a liquid, and an obstruent is a fricative if continuant and a stop
    otherwise (Blevins 1995, § 2; Vennemann 1988, ch. 1). The classes that the feature
    table gets wrong for this purpose (affricates, rhotics, glottals, prenasalized stops)
    are named above with their citations.
    """
    if not ipa:
        return SONORITY_UNKNOWN
    cached = _sonority_memo.get(ipa)
    if cached is not None:
        return cached
    return _memoize(_sonority_memo, ipa, _sonority(ipa))


def _sonority(ipa: str) -> int:
    if any(mark in ipa for mark in SYLLABIC_MARKS):
        return SONORITY_VOWEL          # /m̩ n̩ l̩/ ARE nuclei
    seg = _normalize_segment(ipa)
    if not seg:
        return SONORITY_UNKNOWN
    if "".join(c for c in seg if not unicodedata.combining(c))[:2] in _AFFRICATE_SEQUENCES:
        return SONORITY_STOP
    head = seg[0]
    if head in _RHOTICS:
        return SONORITY_LIQUID
    if head in _GLOTTAL_STOPS:
        return SONORITY_STOP
    if head in _GLOTTAL_FRICATIVES:
        return SONORITY_FRICATIVE
    vec = _phone_vector(seg)
    if vec is None:
        vec = _phone_vector(head)
    if vec is None:
        # No feature entry: fall back to the orthography-independent vowel
        # test, so an unknown vocoid is still a nucleus rather than nothing.
        return SONORITY_VOWEL if is_ipa_vowel(head) else SONORITY_UNKNOWN
    if vec[_F_SYLLABIC] is True:
        return SONORITY_VOWEL
    if vec[_F_SONORANT] is True:
        if vec[_F_CONSONANTAL] is False:
            return SONORITY_GLIDE
        if vec[_F_NASAL] is True:
            return SONORITY_NASAL
        return SONORITY_LIQUID
    return (SONORITY_FRICATIVE if vec[_F_CONTINUANT] is True
            else SONORITY_STOP)


def is_sibilant(ipa: str) -> bool:
    """Whether *ipa* is a sibilant — a strident coronal obstruent.

    Sibilants are singled out because they are the one segment class that
    routinely sits OUTSIDE the sonority-rising onset, as an appendix adjoined
    to the syllable (Vennemann 1988, ch. 1; Blevins 1995, § 3.2, on
    extrasyllabic /s/): ⟨st-⟩, ⟨sp-⟩, ⟨str-⟩ open words in language after
    language although /s/ is more sonorous than the stop that follows it.
    """
    seg = _normalize_segment(ipa)
    if not seg or seg[:2] in _AFFRICATE_SEQUENCES:
        return False        # an affricate is not the appendix, it is the core
    vec = _phone_vector(seg) or _phone_vector(seg[0])
    if vec is None:
        return False
    return (vec[_F_STRIDENT] is True and vec[_F_SONORANT] is not True
            and vec[_F_CORONAL] is True)


def is_voiced(ipa: str) -> Optional[bool]:
    """Whether *ipa* is voiced. ``None`` when the feature table has no entry."""
    seg = _normalize_segment(ipa)
    vec = _phone_vector(seg) or (_phone_vector(seg[0]) if seg else None)
    if vec is None:
        return None
    value = vec[_F_VOICE]
    return None if value is None else bool(value)


def place_class(ipa: str) -> str:
    """Coarse place of articulation: ``labial``/``coronal``/``dorsal``/``""``.

    Only coarse enough to answer "are these two segments homorganic?", which
    is what an onset well-formedness test needs — see
    :meth:`~orthography2ipa.stress._OnsetJudge._licit`.
    """
    cached = _place_memo.get(ipa)
    if cached is not None:
        return cached
    seg = _normalize_segment(ipa)
    vec = _phone_vector(seg) or (_phone_vector(seg[0]) if seg else None)
    if vec is None:
        place = ""
    elif vec[_F_CORONAL] is True:
        place = "coronal"
    elif vec[_F_LABIAL] is True:
        place = "labial"
    elif vec[_F_HIGH] is True or vec[_F_BACK] is True:
        place = "dorsal"
    else:
        place = ""
    return _memoize(_place_memo, ipa, place)


#: The labial approximants. ⟨v w ʋ⟩ after an obstruent form the Cw onsets of
#: Germanic and Slavic — Swedish *kvinna*, Russian *два*, Polish *kwiat*,
#: German *zwei*, *schwer* — and /v/ there is the reflex of an earlier glide,
#: patterning as one however the modern language pronounces it (Vennemann
#: 1988, ch. 1, on the Head Law; Wiese, *The Phonology of German*, OUP 1996,
#: ch. 2, on the German ⟨Cw⟩ onsets). Without this class every one of those
#: onsets is judged a falling obstruent cluster and split.
_LABIAL_APPROXIMANTS = frozenset("wʋʍ") | frozenset("v")


def is_anterior(ipa: str) -> Optional[bool]:
    """Whether *ipa* is [+anterior] (dental/alveolar). ``None`` when unknown.

    Separates /s/ from /ʃ ʂ/, which is the difference between the ⟨sw⟩ no
    Germanic language has and the ⟨schw⟩ German does.
    """
    seg = _normalize_segment(ipa)
    vec = _phone_vector(seg) or (_phone_vector(seg[0]) if seg else None)
    if vec is None:
        return None
    value = vec[11]     # _F_ANTERIOR
    return None if value is None else bool(value)


def is_lateral(ipa: str) -> bool:
    """Whether *ipa* is a lateral — /l ɫ ʎ ɬ/."""
    seg = _normalize_segment(ipa)
    vec = _phone_vector(seg) or (_phone_vector(seg[0]) if seg else None)
    return bool(vec) and vec[5] is True      # _F_LATERAL


def is_glottal(ipa: str) -> bool:
    """Whether *ipa* is a glottal — /h ɦ ɧ ʔ/ (see :data:`_GLOTTAL_FRICATIVES`)."""
    seg = _normalize_segment(ipa)
    return bool(seg) and (seg[0] in _GLOTTAL_FRICATIVES
                          or seg[0] in _GLOTTAL_STOPS)


#: The palatal glides. ⟨Cj⟩ is an onset over ANY head, sonorant heads
#: included — Icelandic *mjólk*, *ljós*, *njóta*, *rjúpa* (Árnason, *The
#: Phonology of Icelandic and Faroese*, OUP 2011, ch. 5).
_PALATAL_GLIDES = frozenset("jɥ")


def is_palatal_glide(ipa: str) -> bool:
    """Whether *ipa* is a palatal glide — see :data:`_PALATAL_GLIDES`."""
    seg = _normalize_segment(ipa)
    return bool(seg) and seg[0] in _PALATAL_GLIDES


def is_labial_approximant(ipa: str) -> bool:
    """Whether *ipa* may close a ``Cw`` onset — see :data:`_LABIAL_APPROXIMANTS`."""
    seg = _normalize_segment(ipa)
    return bool(seg) and seg[0] in _LABIAL_APPROXIMANTS
