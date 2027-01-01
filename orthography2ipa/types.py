"""Type definitions for orthography2ipa.

The core data model supports:
- Single-spec rule inheritance (simple dialect trees)
- Multi-ancestor relationships (contact languages, creoles, transitional dialects)
- Weighted ancestry for distance calculations
- Positional grapheme-to-IPA mappings for context-sensitive G2P
- Glottolog classification codes for interoperability
- Attestation time spans for diachronic distance metrics
"""
from __future__ import annotations

from dataclasses import dataclass, field, fields
from enum import Enum
from typing import (Any, Dict, FrozenSet, List, Mapping, Optional, Tuple,
                    Union)

# ═══════════════════════════════════════════════════════════════════════════
# Type aliases
# ═══════════════════════════════════════════════════════════════════════════

EndingValue = Union[str, List[Optional[str]]]
"""One :attr:`LanguageSpec.grammatical_endings` value.

A plain string is one realisation that rewrites the matched tail. A list
is an ORDERED candidate list: element 0 holds rank 1 (``None`` = defer
rank 1 to the grapheme tables), and later elements are lower-ranked licit
readings of the same ending, exposed in the lattice for a downstream
rescorer to choose. Normalised by
:func:`~orthography2ipa.positional.normalize_ending_value`.
"""

import copy as _copy
import warnings

from linguatag import catalog_ids

from orthography2ipa.version import VERSION_MAJOR


class FrozenDict(dict):
    """A ``dict`` that refuses in-place mutation.

    ``frozen`` does not reach inside a mutable field of ``LanguageSpec``, and the
    registry hands every caller the same cached spec, so ``spec.graphemes["aqui"] = [...]``
    would corrupt the transcriptions of every other caller. Freezing the containers
    closes that gap at no per-``get`` cost, and ``get(alias) is get(canonical)`` still
    holds. It is a real ``dict`` subclass, so reads, ``dataclasses.replace``,
    ``dataclasses.asdict`` and ``copy.deepcopy`` work. Only the mutating methods are
    blocked.
    """

    __slots__ = ()

    def _immutable(self, *args, **kwargs):
        raise TypeError(
            "this mapping belongs to a LanguageSpec and is immutable; "
            "registry.get() returns a shared cached instance, so mutating it "
            "would corrupt every other caller. Build a new dict "
            "(e.g. dict(spec.graphemes)) or dataclasses.replace() the spec."
        )

    __setitem__ = _immutable
    __delitem__ = _immutable
    pop = _immutable
    popitem = _immutable
    clear = _immutable
    update = _immutable
    setdefault = _immutable

    # Reconstruct without routing through the blocked __setitem__.
    def __reduce__(self):
        return (FrozenDict, (dict(self),))

    def __copy__(self):
        return FrozenDict(dict(self))

    def __deepcopy__(self, memo):
        return FrozenDict(
            {_copy.deepcopy(k, memo): _copy.deepcopy(v, memo)
             for k, v in self.items()}
        )


def _deep_freeze(value):
    """Recursively freeze the *dict* containers reachable from *value*.

    Every ``dict`` becomes a :class:`FrozenDict`; lists and tuples are walked so
    that dicts nested inside them are frozen too, but their own element type is
    preserved. Lists are deliberately kept as lists rather than turned into
    tuples: the spec's public contract types grapheme/allophone values as
    ``List[str]`` (e.g. :meth:`LanguageSpec.resolve_grapheme` returns a list and
    callers compare against list literals), and this fix targets the corruption
    that actually happened — reassigning, popping or updating a spec's mapping
    *keys* on the shared cached instance. Everything else (strings, enums, frozen
    sub-dataclasses) is already immutable and is returned unchanged.
    """
    if isinstance(value, dict):
        return FrozenDict({k: _deep_freeze(v) for k, v in value.items()})
    if isinstance(value, list):
        return [_deep_freeze(v) for v in value]
    if isinstance(value, tuple):
        return tuple(_deep_freeze(v) for v in value)
    return value


Grapheme2IPA = Dict[str, List[str]]
"""Orthographic grapheme → list of IPA phoneme candidates."""

GraphemeWeights = Dict[str, List[float]]
"""Orthographic grapheme → per-candidate weights (candidate frequencies),
aligned index-for-index with the grapheme's :data:`Grapheme2IPA` list.
Sparse: only graphemes whose spec used the weighted-object JSON form have
an entry. See :mod:`orthography2ipa.weights`."""

AllophoneMap = Dict[str, List[str]]
"""Underlying phoneme → list of surface realisations."""

PositionalGrapheme2IPA = Dict[str, Dict["GraphemePosition", List[str]]]
"""Grapheme → {position: IPA candidates} for context-sensitive mappings."""
class OrthographyKind(str, Enum):
    """What kind of writing a spec's ``graphemes`` actually encode.

    A consumer must be able to tell "this is how Mandarin is officially written"
    from "this is Arabic letters in ASCII". Those are not the same claim.
    """

    NATIVE = "native"
    """The language's own writing system — Han for Chinese, Arabic for Arabic."""

    ROMANIZATION = "romanization"
    """An official or standard alternative orthography that PEOPLE READ AND WRITE:
    Pinyin (ISO 7098), Jyutping, Hepburn, Revised Romanization. A romanization is
    a real orthography OF the language, not a re-encoding of another one, and it is
    usually a plain alphabet — which is why a romanization can be fully
    transcribable when the native script is not."""

    TRANSLITERATION = "transliteration"
    """A lossless re-encoding of ANOTHER SCRIPT, for machines: Buckwalter (Arabic
    letters in ASCII), ITRANS, Harvard-Kyoto. Nobody reads it as a language. It
    inherits every property of the script it re-encodes, including the limits —
    unvocalized Buckwalter is exactly as unreadable as unvocalized Arabic. The
    tell is that a transliteration has no standards body."""



# ═══════════════════════════════════════════════════════════════════════════
# OrthographyStandard — the official published spelling norm, when one exists
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class OrthographyStandard:
    """The official, publicly published orthography of a language.

    Where a public spelling norm exists, it is the primary authority for what a grapheme
    is, so it is recorded here and not among :attr:`LanguageSpec.urls`. The fields are
    documented in ``orthography2ipa/data/SCHEMA.md`` (Orthography Standard Schema).
    """

    name: str
    authority: Optional[str] = None
    year: Optional[int] = None
    url: Optional[str] = None
    notes: str = ""


# ═══════════════════════════════════════════════════════════════════════════
# ValidCeiling — the measured PER floor once an unwritten contrast is folded
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class ValidCeiling:
    """The best PER a row can reach once a contrast that the orthography does not write
    is folded out of both the prediction and the gold before rescoring.

    It separates a defective row from an input-limited one (tone or vowel length
    written nowhere). A fold depends on the notation of one gold, so a ``ValidCeiling``
    measures a (language, dataset) pair, and :attr:`LanguageSpec.valid_ceiling` keys it
    by dataset name. Record only a ceiling that was executed: an unmeasured ceiling
    invites treating a guess as proof. ``per`` is the PER after folding ``folded`` out of
    both sides. ``folded`` names the contrast (``"tone"``, ``"vowel length"``,
    ``"tone+length"``), and different folds give different numbers. ``citation`` says why
    the contrast is unwritten and where the measurement is published, in prose. See
    ``orthography2ipa/data/SCHEMA.md``.
    """

    per: float
    folded: str
    citation: str


# ═══════════════════════════════════════════════════════════════════════════
# AuditConclusion / AuditRecord — a closed, screenable audit verdict
# ═══════════════════════════════════════════════════════════════════════════

class AuditConclusion(str, Enum):
    """Closed set of verdicts a completed audit of a (language, dataset) row
    can reach. This is the load-bearing part of :class:`AuditRecord`: a
    keyword screen over free-text ``notes`` cannot enumerate every phrasing a
    wave will invent, but a closed enum can always be screened for exactly.

    Add a value only when a real audit reaches a verdict that none of these
    represent.
    """

    INPUT_LIMITED = "input_limited"
    """The orthography does not write a contrast the gold transcribes (tone,
    vowel length, ho nam, ...). Usually paired with a measured
    :class:`ValidCeiling` on the same dataset, but also covers cases where
    the right instrument was identified and folding was not run as a number
    (e.g. a consonant-only floor that was never executed)."""

    MISLABELED_GOLD = "mislabeled_gold"
    """The gold does not describe the variety it is filed under — it is
    mislabelled, or another lect re-symbolised (``pt-TL``'s gold is
    ``pt-PT-x-lisboa`` respelled)."""

    SAMPLE_TOO_SMALL = "sample_too_small"
    """The dataset has too few rows for a PER to mean anything (``arq-DZ``,
    n=1)."""

    AT_CEILING_DOCUMENTED = "at_ceiling_documented"
    """The spec already reflects the best-supported analysis and the
    residual PER is a documented gold transcription convention, not a defect
    (``th``: the gap is tone *placement*, not tone identity)."""

    CHANGE_REFUSED_UNCITED = "change_refused_uncited"
    """A specific change was measured and would improve the score, but was
    refused for lack of a citation (``nb``'s [a]/[ɑ] lead)."""

    LOGOGRAPHIC = "logographic"
    """The writing system does not encode pronunciation by rule at all
    (``zh``/``zh-Hani``): no grapheme-level rule set can close the gap
    because the script is not phonemic."""


@dataclass(frozen=True)
class AuditRecord:
    """The machine-readable trace of a completed audit of one (language, dataset) row.

    A later wave reads it to learn whether the row was audited and what was decided.
    Like :class:`ValidCeiling`, it measures a (language, dataset) pair and is keyed the
    same way in :attr:`LanguageSpec.audit`, because a conclusion for one gold does not
    transfer to another. Record only a conclusion that was reached by looking at the row.
    ``conclusion`` is the closed, screenable verdict, ``measured`` is what was computed,
    and ``reference`` is where the reasoning lives (spec ``notes``, a
    ``docs/languages/<code>.md`` page or a PR number), and it must be in the tree.
    """

    conclusion: AuditConclusion
    measured: str
    reference: str


# ═══════════════════════════════════════════════════════════════════════════
# Location — where a language is (or was) spoken
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class Location:
    """A representative point for where a language is spoken.

    A point is a crude proxy for what is really an AREA, and the crudeness is not
    uniform: it is a reasonable summary for a dialect anchored to a region, and
    close to meaningless for a widespread language (a single point for Spanish or
    English is arbitrary — they span hemispheres). Read geographic distance as
    meaningful WITHIN a dialect continuum and treat it sceptically across
    macrolanguages.
    """

    latitude: float
    longitude: float
    source: Optional[str] = None
    """Where the point came from (``"glottolog"``, ``"wikidata"``), so a consumer
    can judge it. A point with no provenance is a guess."""
    notes: str = ""
    """What the point represents — a homeland, a dialect area's centre, a
    family's computed centroid."""


# ═══════════════════════════════════════════════════════════════════════════
# TimeSpan — attestation period for a language
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class TimeSpan:
    """The attestation period during which a language was spoken.

    ``start_year`` is the year the variety is first attested or conventionally begins
    (negative for BCE). ``end_year`` is the year it ceased or merged into a successor,
    and ``None`` marks a living language. Old English: ``TimeSpan(450, 1150)``. Modern
    Spanish: ``TimeSpan(1500, None)``.
    """
    start_year: int
    end_year: Optional[int]  # None = living / ongoing


# ═══════════════════════════════════════════════════════════════════════════
# ToneRules — tone computed from the shape of the syllable
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class ToneRules:
    """How an orthography that does not spell tone directly encodes it.

    In a Tai-style system the tone follows from the class of the initial consonant,
    whether the rime is checked or live, the vowel length, and the tone mark on the
    initial. The tone is recoverable only once the syllable is assembled, so a grapheme
    table cannot hold it. :func:`orthography2ipa.tone.assign_computed_tones` reads this
    block and names no language. Fields: ``orthography2ipa/data/SCHEMA.md``.
    """

    classes: Mapping[str, str] = field(default_factory=dict)
    marks: Mapping[str, str] = field(default_factory=dict)
    tones: Mapping[str, str] = field(default_factory=dict)
    table: Mapping[str, Mapping[str, Mapping[str, str]]] = \
        field(default_factory=dict)
    dead_codas: Tuple[str, ...] = ()
    no_mark: str = "none"
    notes: Optional[str] = None


# ═══════════════════════════════════════════════════════════════════════════
# StressRules — declarative word-stress placement
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class ClosedHiatus:
    """Where a written diphthong is two nuclei because a consonant closes it.

    Portuguese writes no acute on a tonic ⟨i u⟩ that forms a syllable with the next
    consonant ("nh, l, m, n, r e z", Acordo Ortográfico 1990, Base X, 2.º): ra-i-nha,
    Ra-ul, ju-iz. The fields ``pairs``, ``onsets``, ``codas``, ``atonic_onsets`` and
    ``written_codas`` are documented in ``orthography2ipa/data/SCHEMA.md`` (Stress
    Schema, ``closed_hiatus``). A ``codas`` letter splits the pair only when no vowel
    letter follows it and it does not start a longer grapheme (⟨lh rr⟩ open the next
    syllable).

    Except after an ``atonic_onsets`` grapheme, the split holds only where the split-off
    vowel is stressed. Base X, 2.º concerns tonic vowels, and the spelling does not tell
    an atonic ⟨i u⟩ in hiatus from a diphthong (Base XIV, 1.º: arruinar, faiscar).
    """
    pairs: Tuple[str, ...] = ()
    onsets: Tuple[str, ...] = ()
    codas: Tuple[str, ...] = ()
    atonic_onsets: Tuple[str, ...] = ()
    written_codas: Tuple[str, ...] = ()


@dataclass(frozen=True)
class FinalDiphthongs:
    """Written diphthongs that end a word as one nucleus after a vowel.

    Portuguese writes no acute on a tonic ⟨iu ui⟩ after a vowel (Acordo Ortográfico
    1990, Base X, 6.º), so distraiu is dis-tra-iu: the ⟨a⟩ before the diphthong is a
    nucleus of its own. ``diphthongs`` are the written diphthongs, lowercase, and the
    diphthong is the last nucleus of the word. ``finals`` are the letters that may follow
    it (⟨s⟩: pauis). The split holds only where the diphthong is the stressed syllable.
    """
    diphthongs: Tuple[str, ...] = ()
    finals: Tuple[str, ...] = ()


@dataclass(frozen=True)
class StressRules:
    """Declarative rules for primary word-stress placement.

    Every field is documented in ``orthography2ipa/data/SCHEMA.md`` (Stress
    Schema). ``docs/specs/data_model.md`` states the detection order and how the
    fields combine. :func:`orthography2ipa.stress.detect_stress` reads the block.

    ``max_onset_declared`` is set by the loader, never by hand. ``source`` is
    ``"rules"`` for this block; ``"plugin"`` is deprecated.
    """
    default_position: int = -2
    final_stress_endings: Tuple[str, ...] = ()
    penult_stress_endings: Tuple[str, ...] = ()
    antepenult_stress_endings: Tuple[str, ...] = ()
    second_stress_beginnings: Tuple[str, ...] = ()
    unstressed_prefixes: Tuple[str, ...] = ()
    schwa_rimes: Tuple[str, ...] = ()
    marked_vowels: Tuple[str, ...] = ()
    stress_mark: str = "ˈ"
    diphthongs: Tuple[str, ...] = ()
    ipa_diphthongs: Optional[Tuple[str, ...]] = None
    marked_vowel_is_nucleus: bool = False
    closed_hiatus: Optional[ClosedHiatus] = None
    final_diphthongs: Optional[FinalDiphthongs] = None
    hiatus_endings: Tuple[str, ...] = ()
    tonic_after_diphthong: Tuple[str, ...] = ()
    vowel_letters: Tuple[str, ...] = ()
    quantity_sensitive: bool = False
    superheavy_final_attracts: bool = True
    max_onset: int = 1
    max_onset_declared: bool = False
    onset_clusters: Tuple[str, ...] = ()
    mark_onsets: Tuple[str, ...] = ()
    constrain_mark_onsets: bool = True
    cliticless_words: Tuple[str, ...] = ()
    stress_words: Tuple[Tuple[str, int], ...] = ()
    neutral_endings: Tuple[Tuple[str, Tuple[str, ...]], ...] = ()
    compound_parts: Tuple[str, ...] = ()
    compound_links: Tuple[str, ...] = ()
    compound_first_parts: Tuple[Tuple[str, int], ...] = ()
    derivation_endings: Tuple[str, ...] = ()
    coda_liquid_capture: bool = False
    mark_closed_vowels: Tuple[str, ...] = ()
    mark_closed_onsets: Tuple[str, ...] = ()
    mark_at_prefix_boundary: bool = False
    accent2_mark: str = ""
    accent2_final_letters: Tuple[str, ...] = ()
    secondary_stress: str = ""
    compound_stress: str = ""
    noncohering_suffixes: Tuple[str, ...] = ()
    noncohering_exceptions: Tuple[str, ...] = ()
    noncohering_bases: Tuple[Tuple[str, str], ...] = ()
    noncohering_base_final: Tuple[Tuple[str, str], ...] = ()
    iambic_length: bool = False
    written_split: Tuple[str, ...] = ()
    written_join: Tuple[str, ...] = ()
    syllable_tables: Mapping[str, Any] = field(default_factory=dict, hash=False)
    source: str = "rules"
    notes: str = ""


# ═══════════════════════════════════════════════════════════════════════════
# GraphemePosition — positional contexts for grapheme→IPA disambiguation
# ═══════════════════════════════════════════════════════════════════════════

class GraphemePosition(str, Enum):
    """Positional context in which a grapheme occurs.

    The positions are standard environments of phonological description: word
    boundaries, ``INTERVOCALIC`` and ``INTERVOCALIC_CROSS_WORD``, the syllable positions,
    the vowel-class, stress and aperture positions, and ``DEFAULT``, which equals the
    context-free ``graphemes`` mapping. ``docs/engine/positional_graphemes.md`` lists each
    position with its use and its references (Kenstowicz 1994; Hayes 2009; Zsiga 2013).
    """
    WORD_INITIAL = "word_initial"
    """Absolute word-initial position (#_).
    E.g., English ⟨k⟩ → [kʰ] word-initially (aspiration);
    German ⟨s⟩ → [z] word-initially before vowels."""

    WORD_FINAL = "word_final"
    """Absolute word-final position (_#).
    E.g., German ⟨d⟩ → [t] word-finally (Auslautverhärtung);
    Portuguese ⟨s⟩ → [ʃ] word-finally (Lisbon)."""

    INTERVOCALIC = "intervocalic"
    """Between two vowels within the same word (V_V).
    E.g., Spanish ⟨b⟩ → [β] intervocalically (lenition);
    Portuguese ⟨s⟩ → [z] between vowels; American English ⟨t⟩ → [ɾ]."""

    STEM_INITIAL = "stem_initial"
    """The first letter of the slot is the first letter of the second part of a
    compound or prefixed word, as the spec's ``composition`` table finds it. It
    ranks before ``INTERVOCALIC``. Only the IR route (``G2P``) emits it.
    E.g., Italian ⟨s⟩ → [s] in *girasole*, against [z] in *casa*."""

    NUCLEUS_STEM_OPEN = "nucleus_stem_open"
    """The first vowel of the second part of a compound or prefixed word, in an
    open syllable, as the spec's ``composition`` table finds the part. It ranks
    after ``INTERVOCALIC``. Only the IR route (``G2P``) emits it.
    E.g., Dutch ⟨e⟩ → [eː] in *uitkering*, against [ə] in *moeder*."""

    NUCLEUS_STEM_CLOSED = "nucleus_stem_closed"
    """``NUCLEUS_STEM_OPEN`` for a closed syllable.
    E.g., Dutch ⟨e⟩ → [ɛ] in *slotvers*."""

    INTERVOCALIC_CROSS_WORD = "intervocalic_cross_word"
    """Between vowels across a word boundary (V#_V or V_#V).
    E.g., French liaison ⟨s⟩ → [z] before vowel-initial word;
    Portuguese coda ⟨s⟩ → [z] before vowel-initial next word."""

    ONSET = "onset"
    """Syllable onset position (beginning of syllable).
    E.g., English ⟨l⟩ → [l] (clear l) in onset;
    Korean aspirated stops in onset."""

    NUCLEUS_STRESSED = "nucleus_stressed"
    """Syllable nucleus position (typically a vowel).
    This is the defining sound of the syllable."""

    NUCLEUS_UNSTRESSED = "nucleus_unstressed"
    """Syllable nucleus position (typically a vowel).
    E.g., reduced vowels in unstressed nuclei — Portuguese ⟨e⟩ → [ɨ]
    vs. [ɛ] in stressed nucleus; English ⟨a⟩ → [ə] in unstressed."""

    NUCLEUS_SECONDARY = "nucleus_secondary"
    """Nucleus of a syllable carrying SECONDARY stress — a foot head that is
    not the main word accent (Liberman & Prince 1977; Hayes 1995 ch. 3).
    Emitted only for a spec that declares
    :attr:`~orthography2ipa.types.StressRules.secondary_stress`, and emitted
    INSTEAD OF :attr:`NUCLEUS_UNSTRESSED` (and instead of the unstressed
    aperture pair), because such a syllable is not weak: English keeps its
    vowel full under secondary stress — ˌcombiˈnation, not *ˌkəmbiˈnation.
    A spec that declares nothing for it falls through to the grapheme's
    default mapping, which is the full-quality vowel."""

    CODA = "coda"
    """Syllable coda position (end of syllable).
    E.g., English ⟨l⟩ → [ɫ] (dark l) in coda;
    Korean obstruent neutralisation in coda;
    Portuguese ⟨l⟩ → [w] in coda (Brazilian)."""

    FIRST_PRETONIC = "first_pretonic"
    """The syllable immediately before the stressed one. Languages whose
    reduction distinguishes the immediate pretonic from further pretonic
    syllables (Russian akanje: first-pretonic [ɐ] vs. [ə] elsewhere,
    Timberlake 2004 §2.2.4) key on this; it is emitted BEFORE the generic
    PRETONIC, so a spec that defines both gets the specific one here and
    the generic one everywhere else before the stress."""

    PRETONIC = "pretonic"
    """default value when before the stressed/tonic syllable."""

    POSTTONIC = "posttonic"
    """default value when after the stressed/tonic syllable."""

    BEFORE_VOWEL = "before_vowel"

    BEFORE_FINAL_VOWEL = "before_final_vowel"
    """Before a vowel letter that is ITSELF the word-final grapheme (or is
    followed only by a single further grapheme the spec's own
    ``positional_graphemes`` already silences at ``word_final``, e.g. a
    silent inflectional ``-s``) — a hiatus with an apocopated/mute tail
    vowel, as opposed to one that survives as a syllable nucleus. Checked
    BEFORE the generic per-letter ``BEFORE_E``/``BEFORE_VOWEL`` positions,
    so a spec that defines it can block glide formation specifically when
    there is nothing left afterward to carry the syllable — e.g. French
    word-final unmarked ⟨ie⟩ stays [i] (vie [vi], envie [ɑ̃vi], vies [vi])
    while the SAME ⟨i⟩-before-⟨e⟩ context mid-word still glides when a
    real coda follows (pied [pje], fiacre [fjakʁ]), because there the
    following ⟨e⟩ is not the word's last (or last-but-silent) segment and
    must survive as the syllable's only nucleus (Tranel 1987 §5-6)."""

    BEFORE_MUTE_E = "before_mute_e"
    """Nucleus of the ⟨VCe⟩ pattern: this vowel grapheme is followed by
    exactly one consonant grapheme and then a word-final mute ⟨e⟩, where a
    single trailing inflectional ⟨-s⟩ or ⟨-d⟩ counts as transparent
    (``hope``/``hopes``/``hoped`` all state the same fact about ⟨o⟩). This
    is the discontinuous "split digraph" that no contiguous grapheme key
    can express, and in English it is the single most productive
    vowel-value correspondence there is: ⟨a⟩ eɪ (name), ⟨e⟩ iː (these),
    ⟨i⟩ aɪ (time), ⟨o⟩ əʊ (hope), ⟨u⟩ juː (use), against the checked
    values the same letters take in a closed syllable (Carney 1994 on the
    ⟨VCe⟩ correspondences; Wells 1982 vol. 1 for the RP lexical-set
    values). The single-consonant requirement is what keeps ⟨table⟩,
    ⟨waste⟩ and ⟨dense⟩ out: with two consonant graphemes between the
    nucleus and the ⟨e⟩ the pattern is no longer the split digraph.

    The mute ⟨e⟩ itself is NOT silenced by this position — that stays a
    spec's own business (a ``word_final`` entry, or the same
    inflection-aware allophone rules that already handle ⟨-ed⟩), because
    the ⟨e⟩ of ⟨hated⟩ is epenthetic rather than mute and only the spec
    knows which of its own rules owns that slot."""

    AFTER_VOWEL = "after_vowel"

    BEFORE_CONSONANT = "before_consonant"

    AFTER_CONSONANT = "after_consonant"

    BEFORE_A = "before_a"
    BEFORE_E = "before_e"
    BEFORE_I = "before_i"
    BEFORE_O = "before_o"
    BEFORE_U = "before_u"
    BEFORE_Y = "before_y"
    """Before the letter ⟨y⟩ — the third front-vowel spelling English
    softening keys on, alongside ⟨e⟩ and ⟨i⟩ (⟨cycle⟩, ⟨cynic⟩, ⟨gym⟩,
    ⟨gyrate⟩). ⟨y⟩ is a vowel letter in some scripts and a consonant in
    others, so the position is emitted on the letter, not on a vowel
    class, exactly like its four siblings."""

    BEFORE_FRONT_VOWEL = "before_front_vowel"
    """Before a *front* vowel letter (``e i y`` + accented/rounded variants,
    membership decided by :func:`orthography2ipa.vowels.is_front_vowel`).
    The class-level condition for Romance c/g softening: a single
    ``BEFORE_FRONT_VOWEL`` entry replaces enumerating ``BEFORE_E`` +
    ``BEFORE_I`` + every accented ⟨e⟩/⟨i⟩. An exact per-letter position
    (e.g. ``BEFORE_E``) declared for the same grapheme still wins over
    this class position."""

    BEFORE_BACK_VOWEL = "before_back_vowel"
    """Before a *back* vowel letter (``a o u`` + accented variants,
    membership decided by :func:`orthography2ipa.vowels.is_back_vowel`).
    The class-level condition for the "hard" realisation in Romance
    c/g softening. Exact per-letter positions win over it."""

    AFTER_FRONT_VOWEL = "after_front_vowel"
    """After a *front* vowel letter (mirrors :attr:`BEFORE_FRONT_VOWEL`).
    E.g. German ⟨ch⟩ → [ç] (Ich-Laut) after front vowels. Exact per-letter
    positions (``AFTER_E`` …) win over it."""

    AFTER_BACK_VOWEL = "after_back_vowel"
    """After a *back* vowel letter (mirrors :attr:`BEFORE_BACK_VOWEL`).
    E.g. German ⟨ch⟩ → [x] (Ach-Laut) after back vowels. Exact per-letter
    positions (``AFTER_A`` …) win over it."""

    BEFORE_PALATAL = "before_palatal"
    """Before a *palatal / palato-alveolar consonant* — the consonant-side
    mirror of :attr:`BEFORE_FRONT_VOWEL`. Membership is decided by the IPA the
    following grapheme maps to (:func:`orthography2ipa.vowels.is_palatal_consonant`
    — ``ʎ ɲ ʃ ʒ j`` and the affricates ``tʃ``/``dʒ`` …), not by its written
    letter, so a single ``BEFORE_PALATAL`` entry covers every digraph that
    produces a palatal (⟨lh⟩→ʎ, ⟨nh⟩→ɲ, ⟨ch⟩→ʃ, ⟨x⟩, ⟨j⟩). The class-level
    condition for e.g. European Portuguese stressed ⟨e⟩ → [ɐ] before ⟨lh⟩. An
    exact per-letter position declared for the same grapheme still wins over
    this class position."""

    AFTER_PALATAL = "after_palatal"
    """After a *palatal / palato-alveolar consonant* (mirrors
    :attr:`BEFORE_PALATAL`; membership via
    :func:`orthography2ipa.vowels.is_palatal_consonant` on the preceding
    grapheme's IPA). Exact per-letter positions win over it."""

    AFTER_A = "after_a"
    """Preceding token's grapheme starts with ``a`` (mirrors BEFORE_A).
    E.g., German ⟨ch⟩ after back vowels ``a/o/u`` → [x] (Ach-Laut)."""

    AFTER_E = "after_e"
    """Preceding token's grapheme starts with ``e`` (mirrors BEFORE_E).
    E.g., German ⟨ch⟩ after front vowels ``e/i`` → [ç] (Ich-Laut)."""

    AFTER_I = "after_i"
    """Preceding token's grapheme starts with ``i`` (mirrors BEFORE_I)."""

    AFTER_O = "after_o"
    """Preceding token's grapheme starts with ``o`` (mirrors BEFORE_O)."""

    AFTER_U = "after_u"
    """Preceding token's grapheme starts with ``u`` (mirrors BEFORE_U)."""

    CONSONANTAL = "consonantal"
    VOCALIC = "vocalic"

    DEFAULT = "default"
    """Fallback when no specific positional context applies."""

    NUCLEUS = "nucleus"
    """Generic syllable nucleus (when stress is not distinguished)."""

    OPEN_SYLLABLE = "open_syllable"
    """Nucleus of a syllable with no coda (CV): the *libre* environment of
    the Romance *loi de position* and of the Germanic open/closed vowel
    alternation. E.g. French ⟨eu⟩ → [ø] in *heu·reux* but [œ] in *fleur*;
    Dutch ⟨e⟩ → [eː] in *le·zen* but [ɛ] in *lek*. Aperture is decided on
    the spec's own syllabification of the ORTHOGRAPHIC word (a syllable is
    open when its last character is a vowel letter, after the trailing
    graphemes the spec itself emits nothing for have been stripped), so
    it is available only where a syllabification is; a spec that declares
    none of these keys is never syllabified for their sake and these
    positions are simply not emitted.

    References: Fougeron & Smith (1993) *Illustrations of the IPA:
    French* (``fougeron_smith1993``, cited in ``fr-FR``'s ``sources``),
    which states the loi de position as close-mid e/ø/o in open
    syllables against open-mid ɛ/œ/ɔ in closed ones; Tranel (1987) *The
    Sounds of French* ch. 4 (``tranel1987``, same ``sources`` array).
    The environment is not French-specific — it is where the Germanic
    open-syllable length alternations are stated too — but those are the
    two sources this repository actually carries for it."""

    CLOSED_SYLLABLE = "closed_syllable"
    """Nucleus of a syllable that has a coda (CVC): the *entravé*
    counterpart of :attr:`OPEN_SYLLABLE`."""

    NUCLEUS_STRESSED_OPEN = "nucleus_stressed_open"
    """Stressed nucleus in an open syllable — the two conditions the
    mid-vowel alternations actually key on, jointly. Emitted BEFORE the
    aperture-only and stress-only positions, so a spec that declares it
    wins over both."""

    NUCLEUS_STRESSED_CLOSED = "nucleus_stressed_closed"
    """Stressed nucleus in a closed syllable."""

    NUCLEUS_UNSTRESSED_OPEN = "nucleus_unstressed_open"
    """Unstressed nucleus in an open syllable."""

    NUCLEUS_UNSTRESSED_CLOSED = "nucleus_unstressed_closed"
    """Unstressed nucleus in a closed syllable."""


# ═══════════════════════════════════════════════════════════════════════════
# AncestorRole
# ═══════════════════════════════════════════════════════════════════════════

class AncestorRole(str, Enum):
    """How an ancestor language relates to its descendant."""

    PARENT = "parent"
    """Primary genetic descent.  The main lineage: Latin -> Spanish.
    Every language has at most one PARENT.  Weight typically 0.7-1.0."""

    PARENT_DIALECT = "parent_dialect"
    """Direct dialectal ancestor within the same language.
    E.g. a regional variety descending from a broader standard."""

    PROTO_LANGUAGE = "proto_language"
    """Reconstructed common ancestor at the top of a lineage.
    E.g. Proto-Indo-European, Proto-Germanic, Proto-Semitic."""

    ANCESTOR = "ancestor"
    """Earlier historical stage of the same lineage that is not the
    immediate parent.  E.g. Old Spanish in the ancestry of modern Spanish."""

    SUBSTRATE = "substrate"
    """Language of population BEFORE adopting current language.
    E.g. Basque substrate in Castilian (f->h), Gaulish in French."""

    SUPERSTRATE = "superstrate"
    """Language of dominant group eventually ABSORBED into local language.
    E.g. Frankish in French, Norse in English, Arabic in Mozarabic."""

    ADSTRATE = "adstrate"
    """Ongoing contact influence from neighboring language at equal status.
    E.g. Arabic adstrate on Ibero-Romance (4000+ loanwords)."""

    LEXIFIER = "lexifier"
    """Language providing most vocabulary in a creole/pidgin.
    E.g. Portuguese lexifier of Papiamento, English of Tok Pisin."""

    CREOLE_BASE = "creole_base"
    """Substrate language contributing to creole formation.
    E.g. West African languages as base for Atlantic creoles."""

    RELATED = "related"
    """Sister language with shared features but no direct descent.
    Used for typological comparison rather than inheritance."""


# ═══════════════════════════════════════════════════════════════════════════
# QualityTier — data maturity classification
# ═══════════════════════════════════════════════════════════════════════════

class QualityTier(str, Enum):
    """Classification of data quality and completeness for a language spec."""

    STUB = "stub"
    """Code + name + family + script only."""

    SKELETON = "skeleton"
    """Graphemes + allophones from auto-generation (unvalidated)."""

    RESEARCH = "research"
    """Validated against published phonology; positional rules present."""

    PRODUCTION = "production"
    """Full coverage, regression-tested, cited sources."""


# ═══════════════════════════════════════════════════════════════════════════
# ScriptType — typological classification of writing systems
# ═══════════════════════════════════════════════════════════════════════════

class ScriptType(str, Enum):
    """Typological classification of a writing system."""

    ALPHABET = "alphabet"
    """Latin, Cyrillic, Greek, Armenian, Georgian."""

    ABJAD = "abjad"
    """Arabic, Hebrew — consonants primary, vowels optional."""

    ABUGIDA = "abugida"
    """Devanagari, Bengali, Tamil, Thai — inherent vowel."""

    SYLLABARY = "syllabary"
    """Kana, Cherokee."""

    LOGOGRAPHIC = "logographic"
    """Hanzi / CJK ideographs."""

    FEATURAL = "featural"
    """Hangul."""

    MIXED = "mixed"
    """Japanese (logographic + syllabary)."""

    RECONSTRUCTION = "reconstruction"
    """IPA-based phonological reconstruction for unwritten/extinct languages
    (PIE, Proto-Germanic, Proto-Semitic, etc.). Grapheme keys ARE the IPA
    transcription convention. Enables phonetic distance calculations without
    implying any historical script existed."""


# ═══════════════════════════════════════════════════════════════════════════
# WeightedDistance — result of a weighted inter-language distance calculation
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class WeightedDistance:
    """Result of ``weighted_full_distance()`` with all component scores visible.

    ``inventory`` is the feature-mean inventory distance and ``grapheme`` the mean IPA
    distance for shared graphemes, both in [0, 1]. ``allophone`` is the Jaccard
    allophone similarity and ``ancestry`` the ancestry similarity (higher means more
    overlap or kinship). ``combined`` is the weighted distance in [0, 1].
    ``weights`` is ``(w_inventory, w_grapheme, w_allophone, w_ancestry)``.
    """

    inventory: float
    grapheme: float
    allophone: float
    ancestry: float
    temporal: Optional[float]
    """Temporal distance in [0, 1], or ``None`` if timespan data is unavailable."""
    combined: float
    weights: Tuple[float, float, float, float, float]
    """Component weights: ``(w_inventory, w_grapheme, w_allophone, w_ancestry, w_temporal)``."""


@dataclass(frozen=True)
class LinguisticSource:
    """A bibliographic reference for a phonological decision.

    The fields are documented in ``orthography2ipa/data/SCHEMA.md`` (Sources Schema) and
    ``docs/specs/bibliography.md``. ``doi`` is the preferred stable identifier, and
    ``wikipedia_url`` is a human reference and not a citable source.
    """

    id: str
    author: str
    year: int
    title: str
    publisher: Optional[str] = None
    url: Optional[str] = None
    doi: Optional[str] = None
    wikipedia_url: Optional[str] = None
    pages: Optional[str] = None
    notes: Optional[str] = None


# ═══════════════════════════════════════════════════════════════════════════
# SandhiRule — cross-word-boundary phonological rule
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class SandhiRule:
    """A single sandhi / liaison rule applied across word boundaries.

    Every field is documented in ``orthography2ipa/data/SCHEMA.md`` (Sandhi Rule
    Schema) and in ``docs/specs/data_model.md``. ``transform`` rewrites the left
    word and ``right_transform`` the right word, and the two sides resolve
    independently (:meth:`~orthography2ipa.sandhi.SandhiEngine.apply`). A rule
    declares at least one of the two.
    """
    id: str
    name: str
    left_context: str
    right_context: str
    transform: Optional[str] = None
    right_transform: Optional[str] = None
    obligatory: bool = True
    notes: str = ""
    # The spelling conditions come after ``notes``, so a positional call that
    # predates them keeps its meaning.
    left_spelling: Optional[str] = None
    right_spelling: Optional[str] = None
    left_joined_spelling: Optional[str] = None
    right_joined_spelling: Optional[str] = None


# ═══════════════════════════════════════════════════════════════════════════
# AllophoneRule — post-lexical, context-conditioned phoneme→surface rewrite
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class AllophoneRule:
    """One declarative, context-conditioned ``phoneme → surface`` rewrite.

    A rule is pure data. It compiles into
    :class:`orthography2ipa.allophony.AllophoneRescorer`, which runs after
    phoneme selection and before the stress mark and sandhi. It fires for a slot
    when the chosen phoneme is in :attr:`phonemes` and every declared condition
    holds. An unset condition matches anything. The slot's candidate becomes
    :attr:`surface` at the same beam cost.

    Every field is documented in ``orthography2ipa/data/SCHEMA.md`` (Allophone
    Rule Schema) and in ``docs/engine/allophony.md``. ``id`` keys the inheritance
    overlay, and an empty ``phonemes`` disables an inherited rule. A bare string
    for ``phonemes`` becomes a 1-tuple. ``append`` and ``surface`` exclude each
    other. ``mutates_neighbor`` needs ``mutates_neighbor_side``.

    ``followed_by_grapheme_2`` lists the source graphemes that may stand two
    slots ahead. It is the twin of ``followed_by_grapheme`` one slot further,
    for a trigger that ``followed_by_phoneme_2`` cannot name because the first
    reading of the letter is shared with another letter (Arabic alif and hamza).
    """
    id: str
    phonemes: Tuple[str, ...]
    surface: str = ""
    append: str = ""
    word_initial: Optional[bool] = None
    word_final: Optional[bool] = None
    stress: Optional[str] = None
    syllable_position: Optional[str] = None
    preceded_by: Optional[str] = None
    followed_by: Optional[str] = None
    preceded_by_2: Optional[str] = None
    followed_by_2: Optional[str] = None
    preceded_by_3: Optional[str] = None
    followed_by_3: Optional[str] = None
    preceded_by_phoneme_2: Tuple[str, ...] = ()
    followed_by_phoneme_2: Tuple[str, ...] = ()
    preceded_by_surface_phoneme_2: Tuple[str, ...] = ()
    requires_other_nucleus: Optional[bool] = None
    followed_by_nucleus: Optional[bool] = None
    preceded_by_phoneme: Tuple[str, ...] = ()
    followed_by_phoneme: Tuple[str, ...] = ()
    preceded_by_grapheme: Tuple[str, ...] = ()
    followed_by_grapheme: Tuple[str, ...] = ()
    followed_by_grapheme_not: Tuple[str, ...] = ()
    word_contains_grapheme: Tuple[str, ...] = ()
    word_contains_grapheme_not: Tuple[str, ...] = ()
    grapheme: Optional[Tuple[str, ...]] = None
    word: Optional[Tuple[str, ...]] = None
    notes: str = ""
    mutates_neighbor: Optional[str] = None
    mutates_neighbor_side: Optional[str] = None
    # last, so that a positional argument keeps the field it had before
    followed_by_phoneme_3: Tuple[str, ...] = ()
    stem_initial: Optional[bool] = None
    stem_final: Optional[bool] = None
    followed_by_grapheme_2: Tuple[str, ...] = ()
    stem_follows: Optional[int] = None

    def __post_init__(self) -> None:
        if isinstance(self.phonemes, str):
            object.__setattr__(self, "phonemes", (self.phonemes,))
        else:
            object.__setattr__(self, "phonemes", tuple(self.phonemes))
        object.__setattr__(
            self, "preceded_by_phoneme", tuple(self.preceded_by_phoneme))
        object.__setattr__(
            self, "followed_by_phoneme", tuple(self.followed_by_phoneme))
        object.__setattr__(
            self, "preceded_by_phoneme_2", tuple(self.preceded_by_phoneme_2))
        object.__setattr__(
            self, "followed_by_phoneme_2", tuple(self.followed_by_phoneme_2))
        object.__setattr__(
            self, "followed_by_phoneme_3", tuple(self.followed_by_phoneme_3))
        object.__setattr__(
            self, "preceded_by_surface_phoneme_2",
            tuple(self.preceded_by_surface_phoneme_2))
        object.__setattr__(
            self, "preceded_by_grapheme",
            tuple(g.lower() for g in self.preceded_by_grapheme))
        object.__setattr__(
            self, "followed_by_grapheme",
            tuple(g.lower() for g in self.followed_by_grapheme))
        object.__setattr__(
            self, "followed_by_grapheme_2",
            tuple(g.lower() for g in self.followed_by_grapheme_2))
        object.__setattr__(
            self, "followed_by_grapheme_not",
            tuple(g.lower() for g in self.followed_by_grapheme_not))
        object.__setattr__(
            self, "word_contains_grapheme",
            tuple(g.lower() for g in self.word_contains_grapheme))
        object.__setattr__(
            self, "word_contains_grapheme_not",
            tuple(g.lower() for g in self.word_contains_grapheme_not))
        if self.grapheme is not None:
            object.__setattr__(
                self, "grapheme",
                tuple(g.lower() for g in self.grapheme))
        if self.word is not None:
            object.__setattr__(
                self, "word",
                tuple(w.lower() for w in self.word))
        if self.surface and self.append:
            raise ValueError(
                f"AllophoneRule {self.id!r}: surface and append are "
                f"mutually exclusive — a rule either rewrites the phoneme "
                f"or inserts material next to it")
        if self.stress is not None and self.stress not in (
                "stressed", "unstressed", "pretonic", "posttonic", "secondary"):
            raise ValueError(
                f"AllophoneRule {self.id!r}: stress must be 'stressed', "
                f"'unstressed', 'pretonic', 'posttonic', 'secondary' or None, "
                f"got {self.stress!r}")
        if self.syllable_position is not None and self.syllable_position not in (
                "onset", "coda", "nucleus"):
            raise ValueError(
                f"AllophoneRule {self.id!r}: syllable_position must be "
                f"'onset', 'coda', 'nucleus' or None, "
                f"got {self.syllable_position!r}")
        _classes = ("vowel", "consonant", "consonant_cluster", "coda",
                    "coda_nasal", "front_vowel", "back_vowel", "palatal",
                    "emphatic", "word_boundary", "any")
        for attr in ("preceded_by", "followed_by",
                     "preceded_by_2", "followed_by_2", "preceded_by_3",
                     "followed_by_3"):
            val = getattr(self, attr)
            if val is not None and val not in _classes:
                raise ValueError(
                    f"AllophoneRule {self.id!r}: {attr} must be one of "
                    f"{_classes} or None, got {val!r}")
        if self.mutates_neighbor_side is not None and \
                self.mutates_neighbor_side not in ("preceding", "following"):
            raise ValueError(
                f"AllophoneRule {self.id!r}: mutates_neighbor_side must be "
                f"'preceding', 'following' or None, "
                f"got {self.mutates_neighbor_side!r}")
        if (self.mutates_neighbor is None) != (self.mutates_neighbor_side is None):
            raise ValueError(
                f"AllophoneRule {self.id!r}: mutates_neighbor and "
                f"mutates_neighbor_side must be set together (both or "
                f"neither)")


# ═══════════════════════════════════════════════════════════════════════════
# Ancestor
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class Ancestor:
    """A single ancestry link from a language to one of its ancestors.

    ``code`` is the ancestor's registered code, ``role`` the :class:`AncestorRole`, and
    ``weight`` the approximate contribution to the descendant's phonology in [0.0, 1.0].
    The weight range of each role is in ``docs/specs/data_model.md``.
    """
    code: str
    role: AncestorRole
    weight: float = 0.5
    notes: str = ""

    def __post_init__(self):

        # Normalise str to AncestorRole
        if not isinstance(self.role, AncestorRole):
            object.__setattr__(self, "role", AncestorRole(self.role))

        # Normalise list to str
        if isinstance(self.notes, list):
            object.__setattr__(self, "notes", "\n".join(self.notes))

    def __repr__(self) -> str:
        return f"Ancestor({self.code!r}, {self.role.value}, w={self.weight:.2f})"


# ═══════════════════════════════════════════════════════════════════════════
# InheritanceMode — explicit, enforced manifest of how each LanguageSpec
# field participates (or doesn't) in the ``*_base`` / ancestry inheritance
# chain resolved by :mod:`orthography2ipa.json_loader`.
# ═══════════════════════════════════════════════════════════════════════════

class InheritanceMode(str, Enum):
    """How a ``LanguageSpec`` field is resolved when a spec declares a base
    (``graphemes_base`` / ``allophones_base`` / ``positional_graphemes_base``)
    or an ``inherits`` spec.
    """

    BASE_MERGE = "base_merge"
    """Dict-valued field. Own values overlay the resolved base's values key
    by key (``{**base, **own}``). Used by ``graphemes``, ``allophones`` and
    ``positional_graphemes``."""

    OVERLAY_BY_ID = "overlay_by_id"
    """Sequence of id-keyed rule objects. The base's rules are inherited in
    order; own rules with a matching ``id`` replace the inherited rule
    in-place, own rules with a new ``id`` are appended. Used by
    ``sandhi_rules`` and ``allophone_rules`` — a blind dict-splat is wrong
    here because rules are identified by ``id``, not by a single dict key.

    ``allophone_rules`` inherits this way because a post-lexical process is
    typically a property of a whole language: Catalan final-obstruent
    devoicing and nasal place assimilation hold in every Catalan variety, so
    a dialect that sets ``graphemes_base`` to the standard should inherit the
    realisation rules for free while still being able to override a single
    rule by ``id`` (e.g. a dialect that resists a specific devoicing) or
    append its own — exactly the id-keyed overlay ``sandhi_rules`` needs."""

    NOT_INHERITED = "not_inherited"
    """Own-file-only by design. The field never propagates through
    inheritance even though a base/parent is set — this is a deliberate
    modeling choice (documented per-field), not an oversight. Used by
    ``allophone_passes`` and ``grapheme_weights``.

    ``word_exceptions`` is BASE_MERGE: a dialect child that pulls its
    graphemes from the standard sees the standard's word-level exception
    overrides too. Like every BASE_MERGE field it is opt-in via the ``word_exceptions_base`` JSON key, and the child's own
    entries win per word.

    ``grapheme_weights`` is own-only for two reasons. First, candidate
    weights are *corpus-frequency* data specific to one variety — the
    relative frequency of ⟨ou⟩ → /aʊ/ vs /uː/ in en-GB is not the same
    statistic as in en-US, so a child variety must cite its own weights
    rather than silently inherit its parent's. Second, keeping weights
    off the inheritance edge means a child that pulls its ``graphemes``
    from a weighted parent via ``graphemes_base`` still gets the plain
    IPA lists and *rank* ordering — its transcription is byte-identical
    to before weights existed. Within one spec the weights ride inside
    the grapheme's own weighted-object JSON value, so a grapheme's IPA
    list and its weights are always authored (and overridden) together;
    the ``graphemes``/``grapheme_weights`` split is purely an internal
    representation that keeps ``spec.graphemes`` a plain ``list[str]``
    map for every existing consumer."""

    BASE_SCALAR = "base_scalar"
    """Scalar field that follows the ``graphemes_base`` edge. A spec that does
    not state the field takes the value of the spec it pulls its grapheme table
    from; stating it (either way) wins.

    Used by ``constrain_onsets``. Whether a grapheme table's onsets are
    constrained is a property OF that table, so a variety that inherits the
    table inherits the judgement with it — otherwise ``de-AT`` and ``de-CH``
    read ``de-DE``'s graphemes while silently syllabifying them by a different
    rule than ``de-DE`` does, and that split is a language-feature parity gap,
    which this project treats as a bug."""

    BASE_BLOCK = "base_block"
    """A whole block that a spec either states or takes from one base. A spec
    that states the field keeps its own block whole; nothing is merged key by
    key. A spec that does not state it takes the resolved block of its
    ``graphemes_base``. Without a ``graphemes_base``, it takes the block of
    the nearest data ancestor on ``inherits``, but only when that ancestor is
    the same language: the spec's ``iso639_3`` is unset or equal to the
    ancestor's.

    Used by ``stress``. Stress placement is a property of a language, and the
    accent marks that override it (``marked_vowels``) are graphemes of its
    orthography. A regional variety with no ISO 639-3 code of its own
    (``el-CY`` under ``el``, ``it-IT-x-toscana`` under ``it-IT``) shares both
    with the language it belongs to. A language with its own code that sets
    ``inherits`` (Angolar ``aoa`` under ``pt-PT``, A Fala
    ``fax`` under ``gl-ES``) has its own stress system and its own
    orthography, so it declares its own block or has none.

    A spec that states ``"stress": false`` takes no block. It is for a child
    whose accent a cited source says differs from its base's, where no block
    can be written yet."""

    OWN_ONLY = "own_only"
    """Identity / bibliographic / classification field that never
    participates in inheritance resolution at all (e.g. ``code``, ``name``,
    ``family``, ``sources``, ``timespan``)."""


FIELD_INHERITANCE: Dict[str, InheritanceMode] = {
    "code": InheritanceMode.OWN_ONLY,
    "name": InheritanceMode.OWN_ONLY,
    "family": InheritanceMode.OWN_ONLY,
    "script": InheritanceMode.OWN_ONLY,
    "graphemes": InheritanceMode.BASE_MERGE,
    "allophones": InheritanceMode.BASE_MERGE,
    "inherits": InheritanceMode.OWN_ONLY,
    "ancestors": InheritanceMode.OWN_ONLY,
    "positional_graphemes": InheritanceMode.BASE_MERGE,
    "notes": InheritanceMode.OWN_ONLY,
    "quality": InheritanceMode.OWN_ONLY,
    "script_type": InheritanceMode.OWN_ONLY,
    "inherent_vowel": InheritanceMode.OWN_ONLY,
    # Which marks the orthography omits is a property of the writing system, and
    # a spec that inherits a grapheme table does not thereby inherit a script —
    # so each spec declares its own, exactly as it declares script_type.
    # A dialect inherits its parent's engine choices unless it says otherwise:
    # Najdi wants the same diacritizer as MSA. OVERLAY_BY_ID would need ids; a
    # plain dict merge is what "same, plus my overrides" means here.
    "plugins": InheritanceMode.OWN_ONLY,
    "optional_marks": InheritanceMode.OWN_ONLY,
    "fold_diacritics": InheritanceMode.OWN_ONLY,
    "vowel_graphemes": InheritanceMode.OWN_ONLY,
    "dependent_vowels": InheritanceMode.OWN_ONLY,
    "preposed_vowels": InheritanceMode.OWN_ONLY,
    "coda_no_inherent_vowel": InheritanceMode.OWN_ONLY,
    "consonant_nuclei": InheritanceMode.OWN_ONLY,
    "codas": InheritanceMode.OWN_ONLY,
    "inherent_vowel_final": InheritanceMode.OWN_ONLY,
    "virama_final_vowel": InheritanceMode.OWN_ONLY,
    "consonant_marks": InheritanceMode.OWN_ONLY,
    "collapse_geminates": InheritanceMode.OWN_ONLY,
    "doubled_letters_geminate": InheritanceMode.OWN_ONLY,
    "constrain_onsets": InheritanceMode.BASE_SCALAR,
    "word_internal_apostrophe": InheritanceMode.BASE_SCALAR,
    "apostrophe_elision": InheritanceMode.BASE_SCALAR,
    "apostrophe_suffixes": InheritanceMode.BASE_SCALAR,
    "phonemes": InheritanceMode.OWN_ONLY,
    "orthography_kind": InheritanceMode.OWN_ONLY,
    "iso639_3": InheritanceMode.OWN_ONLY,
    "phoible_id": InheritanceMode.OWN_ONLY,
    "wals_code": InheritanceMode.OWN_ONLY,
    "trailing_vowel_axis_digraphs": InheritanceMode.OWN_ONLY,
    "prevocalic_glide_backoff": InheritanceMode.OWN_ONLY,
    "sandhi_rules": InheritanceMode.OVERLAY_BY_ID,
    "allophone_rules": InheritanceMode.OVERLAY_BY_ID,
    "allophone_passes": InheritanceMode.NOT_INHERITED,
    "tone_rules": InheritanceMode.OWN_ONLY,
    "tone_inventory": InheritanceMode.OWN_ONLY,
    "tone_marks_syllable_final": InheritanceMode.OWN_ONLY,
    "sources": InheritanceMode.OWN_ONLY,
    "wikipedia": InheritanceMode.OWN_ONLY,
    "urls": InheritanceMode.OWN_ONLY,
    "orthography_standard": InheritanceMode.OWN_ONLY,
    "location": InheritanceMode.OWN_ONLY,
    "timespan": InheritanceMode.OWN_ONLY,
    # A ceiling is a measurement executed against THIS code's own gold rows;
    # a dialect child scores its own row against its own gold, so its parent's
    # number would assert a measurement that was never run for the child.
    "valid_ceiling": InheritanceMode.OWN_ONLY,
    # An audit is executed by looking at THIS code's own gold rows and spec
    # state, exactly like valid_ceiling — a dialect child inheriting a
    # parent's graphemes has not thereby had its own rows looked at, so it
    # must earn its own audit record rather than inherit the parent's verdict.
    "audit": InheritanceMode.OWN_ONLY,
    # A dialect shares the stress system of its language: a spec with no
    # block of its own takes its graphemes_base's block, else its parent's
    # when the parent is the same language (same or no iso639_3).
    "stress": InheritanceMode.BASE_BLOCK,
    "composition": InheritanceMode.BASE_BLOCK,
    "lexicon_base": InheritanceMode.OWN_ONLY,
    "word_exceptions": InheritanceMode.BASE_MERGE,
    # Suffix morphology is shared by a dialect that shares its graphemes —
    # en-US palatalizes ⟨-tion⟩ exactly as en-GB does — so a child opts in
    # with grammatical_endings_base and overrides per ending, the same
    # overlay shape word_exceptions uses.
    "grammatical_endings": InheritanceMode.BASE_MERGE,
    "grapheme_weights": InheritanceMode.NOT_INHERITED,
    "clade": InheritanceMode.OWN_ONLY,
    "family_path": InheritanceMode.OWN_ONLY,
}
"""Explicit, enforced registry of every ``LanguageSpec`` field's inheritance
behavior. ``tests/test_types.py`` asserts this covers every field returned by
``dataclasses.fields(LanguageSpec)`` — a field added to the dataclass without
a registered decision here fails that test, which is the forcing function:
no field can silently skip inheritance resolution again the way
``sandhi_rules`` and ``word_exceptions`` did before this registry existed.
"""


def fields_missing_inheritance_decision() -> FrozenSet[str]:
    """Return the set of ``LanguageSpec`` field names absent from
    :data:`FIELD_INHERITANCE`. Empty when the manifest is complete."""
    declared = {f.name for f in fields(LanguageSpec)}
    return frozenset(declared - set(FIELD_INHERITANCE.keys()))


# ═══════════════════════════════════════════════════════════════════════════
# LanguageSpec
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class LanguageSpec:
    """Complete phonological specification for one language / variety.

    The ``positional_graphemes`` field provides optional context-sensitive
    IPA mappings that override the base ``graphemes`` for specific
    phonological positions.  When absent or empty, the base ``graphemes``
    mapping is used for all positions (backward-compatible).

    The Glottolog and Wikidata ids of a spec come from
    ``linguatag.catalog_ids``, not from the spec file.
    """

    code: str
    """BCP-47 or ISO 639 code."""

    name: str
    """Human-readable name."""

    family: str
    """Language family, as a classification path (``"Indo-European > Italic >
    Romance > Ibero-Romance"``).

    Derived, not hand-maintained: the loader joins :attr:`family_path`, which
    it reads off the clade nodes on the ancestry chain. A JSON spec may still
    carry an explicit ``family`` string, which then wins — that escape hatch
    is for groupings that are not genetic clades (creoles, constructed
    languages, isolates, unclassified languages)."""

    script: str
    """Primary script."""

    graphemes: Grapheme2IPA
    """Orthographic grapheme -> canonical IPA phoneme(s).
    This is the context-free DEFAULT mapping, used when no positional
    override is available."""

    allophones: AllophoneMap
    """Phoneme -> contextual surface realisations."""

    phonemes: Tuple[str, ...] = ()
    """The language's phoneme inventory — the sounds it HAS, stated directly.

    Deliberately independent of :attr:`graphemes`. A language's sounds are not a
    property of its writing system: most of the world's languages have a
    documented phonology and NO orthography at all (PHOIBLE catalogues inventories
    for thousands of them), and a logographic script encodes no sound, so reading
    the inventory out of the spelling cannot work for either.

    When empty, the inventory is DERIVED from ``graphemes`` — which is what every
    spec did before this field existed, and what leaves them unchanged. That
    derivation is a fallback, not the definition: it reads the sounds out of the
    spelling, which is backwards, and it is why a reconstructed language had to
    fake an identity orthography (Proto-Indo-European declaring ``p`` -> [p])
    merely to have an inventory at all.
    """

    orthography_kind: OrthographyKind = OrthographyKind.NATIVE
    """Whether ``graphemes`` encodes the language's own script, a romanization
    people actually use, or a machine transliteration of another script."""

    inherits: Optional[str] = None
    """The code of the spec whose rules this spec starts from.
    If ancestors is also set, should match the PARENT-role ancestor."""

    ancestors: Tuple[Ancestor, ...] = ()
    """Full ancestry specification.  Encodes multiple parents,
    substrates, superstrates, contact languages, creole origins.
    If empty but inherits is set, a default PARENT ancestor is inferred."""

    positional_graphemes: Optional[PositionalGrapheme2IPA] = None
    """Optional positional grapheme→IPA overrides.

    Maps grapheme keys to dicts of ``{GraphemePosition: [IPA candidates]}``.
    Only graphemes whose IPA mapping changes by position need entries here.
    For any grapheme+position combination not present, the base ``graphemes``
    mapping is used as fallback.

    Example::

        positional_graphemes = {
            "s": {
                GraphemePosition.WORD_INITIAL: ["s"],
                GraphemePosition.INTERVOCALIC: ["z"],
                GraphemePosition.WORD_FINAL: ["ʃ"],
            },
            "l": {
                GraphemePosition.ONSET: ["l"],
                GraphemePosition.CODA: ["w"],
            },
        }
    """

    notes: str = ""
    """Free-form notes."""

    quality: QualityTier = QualityTier.RESEARCH
    """Data maturity tier.  Existing production specs default to RESEARCH."""

    script_type: ScriptType = ScriptType.ALPHABET
    """Typological classification of the primary writing system."""

    inherent_vowel: Optional[str] = None
    """For abugidas — the vowel assumed when no vowel mark is present
    (e.g. ``"ə"`` for Hindi, ``"a"`` for Sanskrit)."""

    inherent_vowel_final: Optional[str] = None
    """What :attr:`inherent_vowel` becomes on a word-final consonant letter.

    Several Indo-Aryan orthographies write the inherent vowel on every
    consonant letter but do not pronounce it at the end of a word: Assamese
    ⟨বছৰ⟩ is /bɔsɔɹ/, not */bɔsɔɹɔ/ (Roy & Mahanta 2018).
    Declaring ``""`` deletes it there; any other string substitutes that
    vowel instead. Unset (the default) leaves the inherent vowel standing.

    The substitution is skipped unless the syllable being closed already has
    a nucleus, which puts two floors under it at once. A prosodic word keeps
    a syllable (Hayes 2009; Blevins 1995) — Assamese ⟨ক⟩ stays /kɔ/ rather
    than becoming a bare */k/ — and a deletion never manufactures a complex
    coda the language does not allow, so ⟨অংক⟩ keeps its final vowel as
    /ɔŋkɔ/ instead of closing on */ŋk/. This is the floor
    :attr:`AllophoneRule.requires_other_nucleus` puts under a vowel-deleting
    allophone rule, applied where the vowel is unwritten and so has no slot
    of its own for a rule to target."""

    virama_final_vowel: Optional[str] = None
    """What an absolute word-final virama-marked consonant is realised with.

    A virama (halant/chandrakkala) ordinarily suppresses a consonant
    letter's inherent vowel outright — the mark exists to spell a bare
    consonant cluster (C+virama+C is a conjunct). But when the mark sits at
    the very end of the word, some abugida orthographies still give that
    "silenced" consonant a non-phonemic epenthetic vowel rather than true
    zero: Malayalam's word-final consonant+chandrakkala is not mute but
    carries the "enunciative" close central vowel [ɨ] — the samvrutokaram
    — e.g. ⟨അത്⟩ /ɐd̪ɨ/ 'that', not */ɐd̪/ (Valentine 1976; Mohanan 1986;
    Asher & Kumari 1997; reported in Namboodiripad & Garellek 2017: 115,
    Journal of the IPA 47(1)).

    Unset (the default) leaves virama-final deletion in place — the
    behaviour every other abugida spec already has. Declaring a vowel here
    substitutes it ONLY when the virama is the word's last character; a
    virama anywhere else keeps deleting the vowel to form its conjunct."""

    consonant_marks: Tuple[str, ...] = ()
    """Combining marks that stay part of the consonant letter before them.

    In an abugida, a grapheme key that ends in a combining mark ordinarily
    reads as that mark and takes no inherent vowel, which is right for an
    anusvara or a visarga. A mark listed here instead modifies the letter it
    follows: the nukta turns ⟨क⟩ /k/ into ⟨क़⟩ /q/ and supplies no vowel. A
    key made of a letter followed only by listed marks is a consonant letter,
    and it takes the inherent vowel exactly as the plain letter does: ⟨क़लम⟩
    is /qələm/, as ⟨कलम⟩ is /kələm/. Each entry is one codepoint. Empty (the
    default) lists no mark."""

    plugins: Dict[str, Tuple[str, ...]] = field(default_factory=dict)
    """Deprecated: which plugin this language wants, per stage — keyed by entry-point name.

    ``G2P`` raises a ``DeprecationWarning`` when it builds an engine on a spec
    that sets this field, once per engine. No shipped spec sets it. A caller
    passes each step to one engine in a :class:`~orthography2ipa.pipeline.Pipeline`.

    A plugin that CHANGES THE TRANSCRIPTION must be named here. That is what keeps
    the output a function of the spec and the input rather than of whatever
    happens to be installed::

        "plugins": {"normalize": "text2tashkeel", "sandhi": "arbtok"}

    A named plugin that is not installed is an ERROR, not a quiet fallback — a
    quiet fallback is how you get two transcriptions for one word and no way to
    know which one you got.

    ``syllabify`` is deliberately NOT declared here: a syllabifier is a
    refinement, not a decision. It must reach the same answer by better means. See
    :mod:`orthography2ipa.plugins`."""

    constrain_onsets: bool = False
    """Opt in to phonotactically constrained syllabification. Off by default,
    and deliberately so.

    The bundled splitter maximises the onset. With this set it maximises it
    only as far as the language licenses — the shapes documented on
    ``orthography2ipa.stress._OnsetJudge``, which are calibrated on the
    Germanic and Romance onset inventories: an obstruent head with a
    liquid, glide or labial approximant after it, a voiceless sibilant
    appendix, ⟨kn gn pn⟩, ⟨Cj⟩.

    A language whose onsets exceed that core must NOT set it until it can
    declare its own inventory. Modern Greek is the clear case: ⟨σμ κτ πτ
    φτ χτ φθ γν μν βγ βδ⟩ all begin Greek words and are therefore
    tautosyllabic (a cluster that can begin a word does not split —
    Malikouti-Drachman, "Greek Phonology", in *Journal of Greek
    Linguistics* 2001; Holton, Mackridge & Philippaki-Warburton, *Greek: A
    Comprehensive Grammar*, Routledge 2012, § 1.4), and none of them is
    reachable from the shapes above. Turning this on for Greek would split
    every one of them. The same holds for the Slavic and Uralic
    inventories, which have not been checked.

    Its purpose is the aperture positions: open/closed syllable is only as
    good as the boundary, so the languages that read aperture need the
    boundary to be right. Those are the languages that set it.

    It is inherited along the ``graphemes_base`` edge
    (:attr:`InheritanceMode.BASE_SCALAR`): whether a grapheme table's onsets
    are constrained is a property of that table, so a variety that pulls the
    table in gets the judgement with it — ``nl-BE`` from ``nl-NL``, ``de-AT``
    and ``de-CH`` from ``de-DE``, ``bar-AT`` from ``de-AT`` in turn. A
    variety that must NOT inherit says so with an explicit ``false``.
    """

    word_internal_apostrophe: bool = False
    """Whether an apostrophe (U+0027 or U+2019) between two letters is part of
    the written word. The orthography spells contractions and possessives with
    it inside one word (``doesn't``, ``that's``), so the whole token is the
    unit a ``word_exceptions`` entry or a registered lexicon is keyed on, and
    the unit that is transcribed. An elided clitic is the same case: French
    ``l'homme`` is [lɔm], one phonological word, and the clitic's consonant is
    not word-final. Off by default: in an orthography where the mark is a
    boundary that the spec does not model as part of one word (German
    ``geht's``) it separates two words. An apostrophe at
    the end of a token is unaffected. An apostrophe at the start of a token
    stays on the word only when ``word_exceptions`` or the lexicon lists the
    word with it (the detached English clitics ``'re`` and ``'ve``), so a
    word in single quotes is read as the bare word.

    It is inherited along the ``graphemes_base`` edge
    (:attr:`InheritanceMode.BASE_SCALAR`), like :attr:`constrain_onsets`.
    """

    apostrophe_suffixes: Optional[Dict[str, str]] = None
    """Suffixes that follow an apostrophe, each with its IPA: Dutch
    ``{"s": "s"}`` for ``baby's``.

    The word before the apostrophe is read as a word of its own, with its
    lexicon entry, and the IPA of the suffix follows it. An entry for the
    whole word wins. Needs :attr:`word_internal_apostrophe`, and is inherited
    like it.
    """

    apostrophe_elision: bool = False
    """Whether an apostrophe inside a word ends an elided clitic.

    Elision deletes the final vowel of a clitic before a vowel-initial word,
    and the orthography writes an apostrophe in its place: French ``l'hiver``,
    Italian ``dell'uomo``, Portuguese ``d'Os``. When it is on, a word with no
    whole-word entry of its own takes its host's ``word_exceptions`` or
    lexicon entry with the clitic's reading in front, and it is a prosodic
    clitic when its host is one (``d'Os`` reads as ``dos``). An apostrophe
    counts only with a consonant grapheme before it and a vowel letter or
    ⟨h⟩ after it. Off by default: English keeps the apostrophe inside a word
    for contractions and possessives, and ``Chang'an`` or ``Lord's`` holds no
    elided clitic. It needs :attr:`word_internal_apostrophe`, which keeps the
    clitic and its host in one word. When it is on, a grapheme that the vowel
    gate reads (a consonant plus ⟨u⟩ or ⟨i⟩) sees the letter after the
    apostrophe as the one that follows it (``qu'il`` is ⟨qu⟩ before ⟨i⟩),
    unless the spec spells a sound with that apostrophe.

    It is inherited along the ``graphemes_base`` edge
    (:attr:`InheritanceMode.BASE_SCALAR`), like :attr:`constrain_onsets`.
    """

    doubled_letters_geminate: bool = True
    """Whether two adjacent identical consonant letters spell ONE long segment.

    The allophony pass protects a geminate from being split: a rule fired by
    material outside it may not rewrite a single half. That protection assumes
    the orthography writes gemination by doubling, which most do. A
    consonantal-skeleton transliteration does not: Egyptological ⟨bbr⟩ is a
    three-radical root b-b-r whose two ⟨b⟩ are separate consonant slots, and the
    reading convention puts a vowel between them. Declaring ``false`` says the
    doubling is two segments, so a rule may act on either.

    Distinct from :attr:`collapse_geminates`, which is about English-style
    doubling that spells a single SHORT consonant and merges the two phonemes
    after transcription."""

    collapse_geminates: bool = False
    """Collapse a doubled consonant letter's phonemes to one.

    English orthographic doubling is not gemination: ⟨tt⟩ in *butter*, ⟨nn⟩ in
    *running*, ⟨pp⟩ in *happy* each spell a SINGLE consonant (the doubling marks
    the preceding vowel, historically). Without this the engine reads two, and
    *summer* comes out /sʌmmə/ for /sʌmə/. A language that CONTRASTS gemination —
    Italian, Finnish, Arabic — must leave this off. The field is ``OWN_ONLY``
    in ``FIELD_INHERITANCE``, so every spec that needs it states it, including
    a spec that takes its tables through ``graphemes_base``. Cruttenden (2014);
    Carney, *A Survey of English Spelling* (1994)."""

    fold_diacritics: Tuple[str, ...] = ()
    """Combining marks stripped from the input before it is read — a broad
    transcription that does not encode them.

    Some scripts write a diacritic that a broad transcription leaves out: the
    Ancient Greek pitch accents (acute, grave, perispomeni) and the length
    marks (macron, breve) ride on a vowel letter and are not segments. Without
    this the accented letter ⟨ό⟩ is a character the grapheme table has never
    seen — an ``UNKNOWN`` token — and the vowel under it is dropped, so ⟨λόγος⟩
    reads ``lɡos``.

    Each entry is a single combining codepoint. The input is decomposed, the
    listed marks removed, and recomposed, before tokenising — so ⟨ό⟩ becomes
    ⟨ο⟩ and reads as the vowel it is. This is for a mark that carries no segment
    of its own; a mark that *is* a segment (the Hebrew niqqud, a tone letter the
    language contrasts) belongs in the grapheme table, not here."""

    optional_marks: Tuple[str, ...] = ()
    """The diacritics this orthography habitually **omits** — the Arabic
    ḥarakāt, the Hebrew niqqud.

    :attr:`script_type` records that an orthography is an abjad; this records
    what that costs. Standard Arabic writes no short vowels outside the Qurʾān,
    children's books and pedagogy, so a letter carrying none of these marks is
    **underdetermined**: the engine cannot know which vowel follows it, and any
    reading it produces is a guess dressed as an answer.

    Declaring the marks makes that measurable rather than invisible — see
    :mod:`orthography2ipa.underspecification`, which reports where a reading is
    underdetermined instead of letting a spec silently default. It changes no
    transcription: it is the *honesty* layer over one, and the substrate a
    downstream diacritizer needs to act as a scorer over licensed candidates
    rather than a free generator.

    Empty for every orthography that writes its vowels (the default), which is
    most of them."""

    vowel_graphemes: Tuple[str, ...] = ()
    """Explicit orthographic vowel-letter declarations that OVERRIDE the
    closed-inventory answer for Latin/Greek/harakat (see
    :mod:`orthography2ipa.vowels`).

    The Latin, Greek and Arabic-harakat letter sets are closed inventories:
    a Latin letter absent from them (⟨w⟩, ⟨y⟩, ⟨r⟩) is a consonant letter by
    construction, and that is deliberate — Czech syllabic ⟨r⟩ and English
    ⟨y⟩ must not flip into vowels just because some *other* language's IPA
    for the same letter happens to be a vowel. But some orthographies really
    do use a closed-inventory consonant LETTER to spell a vowel — Hmong RPA
    ⟨w⟩ = /ɨ/, Welsh ⟨w⟩ = /ʊ, w/ — and no per-script hand-list can capture
    that without breaking the guarantee above.

    ``vowel_graphemes`` is the escape hatch: each entry is a whole grapheme
    string (matched in full, not by its first character) that this spec
    declares a vowel letter regardless of what the closed inventory says.
    Declaring it here is a per-language fact, exactly like ``script_type``
    or ``optional_marks`` — it changes nothing for any other spec. Empty
    (the default) is the previous behaviour exactly."""

    dependent_vowels: Tuple[str, ...] = ()
    """Escape hatch for :meth:`PhonetokTokenizer._supplies_vowel` — dependent
    (matra) vowel signs the inherent-vowel test must recognise even though
    Unicode does not mark them as combining.

    The inherent-vowel cancellation test that makes ⟨क⟩ read /kə/ but ⟨कि⟩
    read /ki/ decides "does a dependent vowel sign follow?" from the
    following character's Unicode general category (``Mn``/``Mc``,
    combining marks). That works for Devanagari and most Brahmic scripts,
    where a matra genuinely is a combining mark. It fails for the Tai
    scripts (Thai, Lao): their spacing dependent vowel signs — Thai ⟨า ะ⟩,
    Lao ⟨າ ະ⟩ and kin — are Unicode general category ``Lo`` (spacing
    letter), identical to a base consonant, because Thai/Lao script
    encoding never gave them combining-mark status. Unicode category is
    therefore not a reliable script-agnostic signal for "dependent vowel"
    in every abugida; it is a good default, not a law of nature.

    ``dependent_vowels`` is the same kind of escape hatch as
    ``vowel_graphemes``: each entry is a whole grapheme string that this
    spec declares supplies a syllable nucleus for the purpose of inherent-
    vowel cancellation, regardless of its Unicode category. It changes
    nothing for a spec that leaves it empty (the default) — Devanagari and
    every other Mn/Mc-based abugida are unaffected byte-for-byte.

    An entry may be longer than one character, which is what the Myanmar
    script needs: a Burmese RHYME is written as a unit (an optional vowel
    sign, an optional final consonant letter carrying the asat ⟨်⟩, and an
    optional tone mark) and it is the whole unit that supplies the nucleus —
    ⟨ကန်⟩ is [kàɴ], while its first character alone is the ordinary letter
    ⟨န⟩ /n/. The longest entry matching at the position decides."""

    preposed_vowels: Tuple[str, ...] = ()
    """Dependent vowel signs written BEFORE the consonant they attach to but
    pronounced AFTER it — Thai ⟨เ แ โ ใ ไ⟩, Lao ⟨ເ ແ ໂ ໃ ໄ⟩ (Enfield 2007;
    Iwasaki & Ingkaphirom, *A Reference Grammar of Thai*, 2005).

    Every other mechanism in this engine (inherent-vowel cancellation,
    positional graphemes, the beam) assumes a grapheme's reading position
    in the IPA output matches its position in the text. Preposed vowels
    break that assumption by construction: ⟨เก⟩ orders the vowel letter
    first but reads /keː/, consonant first. ``preposed_vowels`` names the
    graphemes for which :class:`~orthography2ipa.phonetok.PhonetokTokenizer`
    swaps emission order — it still consumes the vowel grapheme from its
    written (pre-consonant) position, but appends the consonant's IPA
    before the vowel's. Empty (the default) leaves every other script
    untouched."""

    coda_no_inherent_vowel: bool = False
    codas: Tuple[str, ...] = ()
    """The third Tai abugida mechanism (Iwasaki & Ingkaphirom 2005; Enfield
    2007), separate from ``dependent_vowels``/``preposed_vowels``: a bare consonant that CLOSES a syllable already given its
    nucleus by a preceding dependent vowel sign takes no inherent vowel of
    its own. Thai/Lao write no vowel sign for a syllable coda — ⟨ลาว⟩ (Lao,
    the country) is ⟨ล⟩+⟨า⟩+⟨ว⟩ = /l/ + /aː/ + /w/-as-coda = /laːw/, not
    */laːwo/. Without this flag the engine's generic inherent-vowel rule
    (a bare consonant with nothing supplying a vowel after it gets
    ``inherent_vowel`` appended) cannot tell that ⟨ว⟩ is a coda rather than
    a fresh syllable onset, and appends the Lao/Thai inherent vowel to it.

    What makes this decidable without a real syllabifier: when the
    consonant immediately preceding the current one was itself a dependent
    vowel sign (``dependent_vowels``, or a preposed vowel's merged nucleus),
    the current syllable already HAS a nucleus, so a following bare
    consonant with nothing supplying a vowel of its own cannot be a new
    onset needing its own inherent vowel — it can only be closing the
    syllable that already has one. That is exactly the case this flag
    covers, no more. A written coda may be more than one letter, so the
    search looks back across bare consonants: the Tibetan post-suffix
    ⟨ས⟩ stands after the suffix ⟨ག ང བ མ⟩, and in ⟨ཁམས⟩ the nucleus is
    two letters behind it.

    What it deliberately does NOT cover: a bare-consonant sequence with NO
    vowel sign anywhere before it (e.g. Thai ⟨คน⟩ /kʰon/, two consonant
    letters and no written vowel at all). Telling "coda of an implicit-o
    dead syllable" from "onset of a fresh syllable" there needs real
    syllable-boundary knowledge — a dictionary or a statistical
    syllabifier — that this engine does not have. Such sequences keep the
    inherent vowel on the first consonant.

    Word-final unreleased stops (Thai/Lao dead syllables surfacing [k̚ t̚
    p̚]) are a separate, orthogonal fact handled by ``allophone_rules``
    (``word_final=True`` rewrites) — this flag only suppresses the spurious
    VOWEL; it emits no allophone of its own. Default ``False`` — every
    other spec is byte-for-byte unaffected."""

    consonant_nuclei: Optional[Dict[str, str]] = None
    """Consonant letters that spell a syllable's nucleus when they stand
    between a consonant with no vowel of its own and a consonant that closes
    the syllable, mapped to the nucleus they spell. Thai writes ⟨กรวด⟩
    /kruːat̚/ and ⟨ขวด⟩ /kʰuːat̚/ with a bare ⟨ว⟩ where ⟨ัว⟩ would stand in
    an open syllable, so ``{"ว": "uːa"}``.

    The engine reads the letter as the nucleus only when all three hold: the
    syllable it would join has no nucleus yet, so the consonant before it
    is an onset with nothing written on it; the letter after it is a
    consonant; and nothing after that consonant supplies a vowel, so it
    closes this syllable instead of opening the next. Anywhere else the
    letter keeps its ordinary reading, so Thai ⟨วน⟩ /won/, ⟨กังวล⟩
    /kaŋwon/ and ⟨สวรรค์⟩ are unchanged. Because the reading is decided
    while the word is tokenised, the onset before the letter also loses its
    inherent vowel. ``None`` (the default) leaves every other spec
    untouched."""

    iso639_3: Optional[str] = None
    """ISO 639-3 three-letter code for PHOIBLE/Glottolog cross-referencing."""

    phoible_id: Optional[str] = None
    """Optional PHOIBLE identifier for the language's attested phoneme
    inventories. PHOIBLE catalogues cross-linguistic phoneme inventories and is
    the reference against which a spec's emitted phoneme set can be validated.
    See https://phoible.org."""

    wals_code: Optional[str] = None
    """Optional WALS (World Atlas of Language Structures) code, for typological
    cross-referencing. See https://wals.info."""

    sandhi_rules: Tuple[SandhiRule, ...] = ()
    """Cross-word-boundary phonological rules (liaison, sandhi)."""

    trailing_vowel_axis_digraphs: Tuple[str, ...] = ()
    """Multi-letter vowel graphemes (matched case-insensitively) for which the
    AFTER_FRONT_VOWEL/AFTER_BACK_VOWEL axis is read off the digraph's TRAILING
    letter rather than its opening one, for a grapheme immediately following.

    The engine's default assumption is that a following consonant abuts the
    grapheme's opening letter — true for the common case where a digraph is a
    single sound written two ways. Old Irish ⟨ía úa⟩ are the opposite: they
    spell a long vowel plus an offglide, and *caol le caol* / *leathan le
    leathan* reads the quality that reaches the next consonant off the
    digraph's CLOSING letter, so ⟨n⟩ in ⟨cían⟩ is broad (the digraph ends in
    ⟨a⟩), not slender off the opening ⟨í⟩ (Thurneysen 1946; McCone 2005).

    This is an opt-in per spec, not a global engine behaviour: naming a
    digraph here changes only that grapheme, only in this language. Every
    other spec's multi-letter vowel graphemes keep the opening-letter
    (``grapheme[0]``) reading — German ⟨eu äu⟩ before ⟨ch⟩ still take the
    ach-Laut off the back vowel ⟨u⟩, and Modern Irish ⟨ae⟩ still leaves the
    following consonant broad, both flanked by their opening letter's axis.
    Default empty leaves every spec byte-for-byte unaffected."""

    prevocalic_glide_backoff: Tuple[str, ...] = ()
    """Multigraphs whose last letter is a glide that opens the next syllable
    when a vowel letter follows (matched case-insensitively).

    Maximal munch takes a vowel + glide sign such as Limburgish ⟨ew⟩ whole.
    Before a vowel letter the glide belongs to the next syllable instead:
    ⟨geweun⟩ is ⟨g·e·w·eu·n⟩, not ⟨g·ew·eu·n⟩. For a listed multigraph the
    tokenizer then backs off to the multigraph without its last letter, when
    both that shorter key and the last letter are in the grapheme table.
    Before a consonant or at the end of a word the multigraph is kept.

    This is an opt-in per spec: a multigraph that is not listed is never cut.
    Default empty leaves every spec byte-for-byte unaffected."""

    allophone_rules: Tuple["AllophoneRule", ...] = ()
    """Post-lexical, context-conditioned ``phoneme → surface`` rewrites.

    The POST-lexical half of the "two maps": where ``positional_graphemes``
    conditions orthography→phoneme, these condition phoneme→surface allophone
    on syllable position, stress, word position and neighbouring segments.
    They compile into a
    :class:`~orthography2ipa.rescorer.LatticeRescorer`
    (:class:`orthography2ipa.allophony.AllophoneRescorer`) applied by
    :class:`~orthography2ipa.g2p.G2P` after phoneme selection and before
    stress/sandhi. Empty (the default) for every spec that has not opted in,
    so the field is a no-op — the engine behaves byte-identically. Inherited
    by id-keyed overlay (:class:`InheritanceMode.OVERLAY_BY_ID`), like
    ``sandhi_rules``. See :mod:`orthography2ipa.allophony` and
    ``docs/allophony.md``."""

    allophone_passes: int = 1
    """How many times the compiled ``allophone_rules`` pass is applied,
    bounded to feed one rule's output into another's context.

    A single pass reads every rule's neighbouring segments from the state
    *before* the pass, so two rules cannot feed each other in one word: a
    Brazilian-Portuguese final ⟨-es⟩ that only becomes [i] by a raising rule
    cannot then trigger /t/→[t͡ʃ] affrication on its left neighbour, because
    the affrication rule saw the pre-raise vowel. Setting this to ``2`` (or
    more) re-runs the whole allophone pass, and each extra pass rebuilds the
    segment context from the previous pass's output, so the raise now feeds
    the affrication (estes → [ˈest͡ʃis]).

    Default ``1`` — the engine is byte-identical for every spec that does not
    opt in. It is opt-in per spec on purpose (``NOT_INHERITED``):
    re-running the pass can re-fire a non-idempotent rule, so each
    spec must restate the count and confirm — against its own gold — that the
    extra pass changes only the intended feeding cases. A palatalising
    Brazilian dialect that shares pt-BR's affrication restates ``2``; a
    conservative-dental dialect that disables the affrication leaves the
    default ``1`` (its raising needs no second pass). Bounded (no unbounded
    fixpoint) so a pathological rule set cannot loop."""

    tone_rules: Optional[ToneRules] = None
    """Optional computed-tone system: see :class:`ToneRules`.

    Declared by an orthography that spells tone with the shape of the
    syllable rather than with a tone letter, so that no grapheme carries
    it. Absent for every orthography whose graphemes already do."""

    tone_inventory: Optional[Dict[str, str]] = None
    """Optional tone inventory: IPA tone mark → label
    (e.g. ``{"˥": "high", "˧˥": "rising"}``)."""

    tone_marks_syllable_final: bool = False
    """Whether tone marks dock at the end of their syllable.

    Set it when the orthography writes tone as a diacritic on the nucleus
    letter: the grapheme table then yields the mark inside the rime
    (⟨ōng⟩ → ``o³³ŋ``) where IPA writes it after the rime (``oŋ³³``).
    See :func:`~orthography2ipa.tone.dock_tone_marks`. Orthographies that
    spell tone in the slot it is transcribed in leave it off."""

    sources: Tuple["LinguisticSource", ...] = field(default_factory=tuple)
    """Bibliographic references supporting the phonological decisions in this spec."""

    wikipedia: Tuple[str, ...] = ()
    """Wikipedia article URLs for this language or dialect.

    Multiple URLs are encouraged — link articles in different languages or
    covering distinct aspects (phonology, history, dialectology) to give a
    complete cross-reference picture.  Order: English article first, then
    by relevance."""

    urls: Tuple[str, ...] = ()
    """Other reference URLs — Glottolog, Ethnologue, dialect articles.
    Wikipedia articles belong in :attr:`wikipedia`; the official spelling norm
    belongs in :attr:`orthography_standard`."""

    orthography_standard: Optional["OrthographyStandard"] = None
    """The official published orthography, where the language has one.

    ``None`` means either that no official norm exists (many varieties and all
    reconstructions) or that this spec follows its parent's — a dialect that
    spells by its standard language's norm simply omits the field, since a
    standard is a property of the language, not of every dialect of it."""

    location: Optional["Location"] = None
    """Where the language is (or was) spoken — a representative point.

    ``None`` when unknown, or when a point would be actively misleading."""

    timespan: Optional["TimeSpan"] = None
    """Attestation period.  ``None`` if unknown.

    For living languages, set ``end_year=None``.  For historical/extinct
    languages, set both ``start_year`` and ``end_year``."""

    valid_ceiling: Optional[Dict[str, "ValidCeiling"]] = None
    """Measured PER floors, keyed by the gold **dataset** each was folded
    against — ``{"wikipron": ValidCeiling(...)}``.  A fold is defined
    relative to one gold's notation conventions (how it marks tone, length,
    etc.), so the measurement is scoped to a (language, dataset) pair, never
    to the language alone: a ceiling measured on one gold does not carry
    over to another gold of the same language, which may use different
    conventions and has not been folded.  A language may
    legitimately carry several entries, one per gold it has been measured
    against.  ``None``, or a dataset absent from the mapping, means no such
    measurement has been executed for that row yet — the honest default: an
    absent ceiling is a "not measured", never a "measured as zero"."""

    audit: Optional[Dict[str, "AuditRecord"]] = None
    """Machine-readable audit conclusions, keyed by the gold **dataset** each
    was reached against — ``{"wikipron": AuditRecord(...)}``, mirroring how
    :attr:`valid_ceiling` is keyed.  It lets a machine find a row that was fully audited
    with a firm "nothing to fix" conclusion, so a later audit does not repeat
    it.  A ``valid_ceiling`` entry proves a NUMBER; an
    ``audit`` entry records a VERDICT — the two commonly travel together (an
    ``input_limited`` conclusion usually cites the ``ValidCeiling`` that
    measured it) but an audit can conclude without ever producing a ceiling
    (``mislabeled_gold``, ``sample_too_small``, ``logographic``, ...).
    ``None``, or a dataset absent from the mapping, means this row has not
    been through a recorded audit — never assume an absent entry means
    "known-good"."""

    stress: Optional["StressRules"] = None
    """Declarative primary-stress placement rules.  ``None`` when the
    language has no (encoded) predictable stress system.

    A spec with no block of its own takes its ``graphemes_base``'s block,
    else the block of the ``inherits`` spec when that is the same language,
    unless it states ``"stress": false`` (see :attr:`InheritanceMode.BASE_BLOCK`);
    consumed by
    :func:`orthography2ipa.stress.detect_stress`."""

    composition: Optional[Mapping[str, Any]] = None
    """The morpheme-boundary table: ``first`` rows (``element``, optional
    ``stems``, ``onset`` and citation fields), ``second`` stems and ``notes``.
    The IR route reads it: it lets the position ``stem_initial`` and the rule
    conditions ``stem_initial``, ``stem_final`` and ``stem_follows`` see a compound or prefix
    boundary. A spec with no block of its own takes the block of its
    ``graphemes_base``, else of the same-language ``inherits`` spec
    (:attr:`InheritanceMode.BASE_BLOCK`)."""

    lexicon_base: Optional[str] = None
    """The spec whose packaged lexicon this spec inherits, or ``None`` for no inheritance.
    A spec that does not state it takes its ``graphemes_base`` when that is the same
    language, and a JSON value of ``false`` turns the inheritance off. Only
    :func:`orthography2ipa.packaged_lexicon` reads it: a spec holds no lexicon."""

    grapheme_weights: Optional[GraphemeWeights] = None
    """Optional per-candidate weights for :attr:`graphemes`.

    Sparse map: an entry exists only for graphemes whose spec JSON used
    the weighted-object form ``{"ipa": [...], "weights": [...]}``. Each
    value is aligned index-for-index with that grapheme's IPA list and
    represents candidate frequency (from cited corpora). When a grapheme
    has no entry here the beam uses uniform-descending *rank* cost, which
    is byte-identical to the behaviour that predates weights.

    Not inherited through ancestry — see :data:`FIELD_INHERITANCE` /
    :class:`InheritanceMode.NOT_INHERITED`. The beam turns a weight into
    a ``-log(p)`` cost via :func:`orthography2ipa.weights.candidate_base_costs`."""

    clade: bool = False
    """True for a classification-only node (``Romance``, ``West Germanic``).

    A clade carries no phonology — empty ``graphemes`` / ``allophones`` — and
    is never a data-inheritance source: the loader walks *through* clade nodes
    when it looks for the nearest data-bearing ancestor. Clades exist purely
    as steps in the ancestry chain, which is where :attr:`family_path` (and
    therefore :attr:`family`) is read from.

    A reconstructed PROTO-LANGUAGE (Proto-Indo-European, Hispanic Vulgar Latin) is
    *not* a clade: it is a language, it carries graphemes, and it legitimately
    acts as a data ancestor."""

    family_path: Tuple[str, ...] = ()
    """Derived classification path — the names of the clade nodes on this
    spec's ancestry chain, broadest first (``("Indo-European", "Italic",
    "Romance", "Ibero-Romance")``). Computed by the loader by walking
    ``inherits``; never hand-written in JSON."""

    word_exceptions: Optional[Dict[str, str]] = None
    """Whole-word IPA overrides for a closed set of irregular words that
    the rule system (flat graphemes / positional_graphemes) cannot
    express cleanly — e.g. monosyllabic function words whose sole vowel
    is a positionally-conditioned e caduc (French ``le`` → ``lə``) that
    would otherwise be silenced by a ``word_final`` rule tuned for
    polysyllables. Keys are lowercase orthographic word forms; matched
    case-insensitively before positional-beam search. Not inherited
    through ancestry — each spec declares its own block."""

    grammatical_endings: Optional[Dict[str, EndingValue]] = None
    """Word-ending → IPA, for **suffix morphology**: an orthographic
    ending whose realisation belongs to the grammatical ending rather
    than to the letter sequence that spells it.

    Three phenomena this exists for:

    * **French mute ⟨-er⟩/⟨-ez⟩.** The infinitive and agent-noun ⟨-er⟩ is
      [e] (``parler``, ``boulanger``) and the 2pl ⟨-ez⟩ is [e]
      (``mangez``, ``nez``, ``chez``) — final-consonant elision in the
      grammatical ending (Fouché 1959; Tranel 1987 §3). The same letters
      inside a word (``personne``, ``version``, ``terre``) are ordinary
      graphemes and are untouched; the closed set of nouns that keep
      /ɛʁ/ (``mer``, ``hiver``) lives in :attr:`word_exceptions`.
    * **English suffix palatalization.** ⟨-tion⟩ → /ʃən/, ⟨-cious⟩ →
      /ʃəs/, ⟨-tial⟩ → /ʃəl/ — palatalization of the stem-final coronal
      before the ``-ion`` suffix (Chomsky & Halle 1968 §4 *The Sound
      Pattern of English*; surface values per Wells 2008 LPD).
    * **Morphologically ambiguous ending realisations, exposed for
      downstream rescoring.** The reference case is French verbal
      ⟨-ent⟩: the 3PL inflection is mute (*ils parlent* [paʁl]) while
      the noun/adjective ⟨-ent⟩ is [ɑ̃] (*vent*, *cent*, *moment*)
      (Fouché 1959, *Traité de prononciation française*; Tranel 1987 §3;
      Divay & Vitale 1997 for the same ending as the standard worked
      example of a G2P rule that needs part of speech). The two readings
      are told apart by part of speech and by nothing orthographic.

      **o2i does not resolve it, and does not accept a POS tag as an
      input** (owner ruling; ``AGENTS.md`` §4 and §6). Part of speech
      belongs to the downstream rescorer. What this layer owes instead
      is that the unchosen reading still EXISTS in the lattice, because
      a ranking error is downstream-fixable and a coverage hole is not.
      Before this field accepted candidate lists, [paʁl] was absent from
      ``word_candidates("parlent")`` at every *k* and every beam width —
      no rescorer, however good, could recover it.

      An ambiguous ending is declared as an **ordered candidate list** —
      the discipline :attr:`graphemes` and :attr:`positional_graphemes`
      already follow, and of which a single-valued ending was the
      outlier::

          "grammatical_endings": {"ent": [null, ""], "ment": [null]}

      Element 0 is the rank-1 realisation; ``null`` there means "rank 1
      is whatever the grapheme tables already produce". That is the
      shape French uses, because ⟨-ent⟩'s nasal reading is ALREADY what
      nasal ⟨en⟩ + silent ⟨t⟩ yields, so deferring keeps every current
      1-best AND every current candidate ordering byte-identical while
      the ending contributes only the missing mute reading. Elements
      1..n are lower-ranked licit readings, costed by rank exactly as an
      ordered grapheme list is (:mod:`orthography2ipa.weights`), and
      they reach :meth:`~orthography2ipa.g2p.G2P.word_candidates`,
      oracle@k and any ``RescorerPlugin``. A one-element list of a
      string is exactly equivalent to that string, and ``[null]``
      declares an ending that is NOT ambiguous — its only effect is
      longest-match shielding, which is how French ⟨-ment⟩ keeps the
      adverb class off ⟨-ent⟩.

      Ordering the list is itself a claim. For ⟨-ent⟩ the
      frequency-honest order (nasal first) is the type-count-dishonest
      one — 3873 gold-mute types against 287 nasal — and the nasal
      reading keeps rank 1 because this library feeds TTS, where type
      counts do not price a mispronounced *vent*. Oracle@k rises; 1-best
      does not move, by construction. That asymmetry is the intended
      shape and must not be read as a win on a 1-best number.

    Keys are lowercase orthographic endings, matched only at the word's
    *effective* end — the last grapheme tokens, or the last tokens before
    a transparent grammatical suffix the spec silences (French plural
    ⟨-s⟩/⟨-x⟩), which is
    :func:`~orthography2ipa.positional.effective_word_end`'s question.
    Longest match wins, so ⟨-stion⟩ overrides ⟨-tion⟩. A match replaces
    the emitted IPA of those trailing tokens only; tokenization of the
    word's interior is unchanged, which is what separates this from
    spelling a morpheme as a grapheme key (forbidden — see AGENTS.md).

    An ending is declared in its unstressed reading. A declared vowel that
    the spec lists for its letter in an unstressed position gives way to
    the vowel the positional tables chose for the word's stress, so Russian
    ⟨-ого⟩ [əvə] reads [ˈovə] in большо́го (see
    :meth:`~orthography2ipa.ir.interpreter.Interpreter._ending_vowels_follow_stress`).

    Precedence: :attr:`word_exceptions` **>** ``grammatical_endings``
    **>** :attr:`graphemes` / :attr:`positional_graphemes`."""

    def __post_init__(self) -> None:
        # Normalise None to empty dict
        if self.positional_graphemes is None:
            object.__setattr__(self, "positional_graphemes", {})
        if self.graphemes is None:
            object.__setattr__(self, "graphemes", {})
        if self.allophones is None:
            object.__setattr__(self, "allophones", {})
        if self.grapheme_weights is None:
            object.__setattr__(self, "grapheme_weights", {})

        # filter values explicitly nulled during inheritance
        for graph in set(self.graphemes.keys()):
            if self.graphemes[graph] is None:
                self.graphemes.pop(graph)
        for graph in set(self.positional_graphemes.keys()):
            if self.positional_graphemes[graph] is None:
                self.positional_graphemes.pop(graph)
        for graph in set(self.allophones.keys()):
            if self.allophones[graph] is None:
                self.allophones.pop(graph)

        # Derive a baseline identity allophone map when none is provided.
        # Every phoneme a grapheme can produce is, at minimum, its own
        # surface realisation; this keeps the allophone map well-defined
        # for specs that only declare graphemes.
        if not self.allophones and self.graphemes:
            derived: AllophoneMap = {}
            for ipa_candidates in self.graphemes.values():
                if not ipa_candidates:
                    continue
                for phoneme in ipa_candidates:
                    if phoneme and phoneme not in derived:
                        derived[phoneme] = [phoneme]
            object.__setattr__(self, "allophones", derived)

        # Normalise list to str
        if isinstance(self.notes, list):
            object.__setattr__(self, "notes", "\n".join(self.notes))

        # Normalise str to enums for new fields
        if isinstance(self.quality, str):
            object.__setattr__(self, "quality", QualityTier(self.quality))
        if isinstance(self.script_type, str):
            object.__setattr__(self, "script_type", ScriptType(self.script_type))

        # Normalize positional_graphemes to use Enum
        for grapheme, pos_map in self.positional_graphemes.items():
            for pos in set(pos_map.keys()):
                if not isinstance(pos, GraphemePosition):
                    new_pos = GraphemePosition(pos)
                    self.positional_graphemes[grapheme][new_pos] = self.positional_graphemes[grapheme].pop(pos)

        # ensure main parent is set
        if not self.ancestors and self.inherits:
            object.__setattr__(self, "ancestors", [Ancestor(code=self.inherits, role=AncestorRole.PARENT, weight=1.0,
                                                            notes="primary parent")])
        # if "inherits" is not set, check if it is defined in "ancestors"
        #  this is technically incomplete json, but handle it
        elif not self.inherits and self.ancestors:
            for a in self.ancestors:
                if a.role == AncestorRole.PARENT:
                    object.__setattr__(self, "inherits", a.code)
                    break

        # Deep-freeze every field. All construction-time mutation above is
        # done; from here the spec is genuinely immutable, so registry.get()
        # can safely hand out the shared cached instance (see FrozenDict).
        for _f in fields(self):
            object.__setattr__(self, _f.name, _deep_freeze(getattr(self, _f.name)))

    # ─── Positional grapheme resolution ─────────────────────────────
    def resolve_grapheme(
            self,
            grapheme: str,
            position: Optional[GraphemePosition] = None,
    ) -> List[str]:
        """Resolve a grapheme to its IPA candidates for a given position.

        Lookup order: ``positional_graphemes[grapheme][position]``, then
        ``positional_graphemes[grapheme][DEFAULT]``, then ``graphemes[grapheme]``. Returns
        the candidates from most to least common. Raises ``KeyError`` when no mapping holds
        the grapheme.
        """
        # Check positional overrides first
        if position is not None:
            if self.positional_graphemes and grapheme in self.positional_graphemes:
                pos_map = self.positional_graphemes[grapheme]
                if position in pos_map:
                    return pos_map[position]

        # Fallback to base graphemes
        if grapheme in self.graphemes:
            return self.graphemes[grapheme]

        raise KeyError(
            f"Grapheme {grapheme!r} not found in {self.code} mappings"
        )

    def has_positional_data(self) -> bool:
        """Return True if this spec has any positional grapheme overrides."""
        return bool(self.positional_graphemes)

    def positional_grapheme_keys(self) -> FrozenSet[str]:
        """Return the set of graphemes that have positional overrides."""
        if not self.positional_graphemes:
            return frozenset()
        return frozenset(self.positional_graphemes.keys())

    def positions_for_grapheme(self, grapheme: str) -> Tuple[GraphemePosition, ...]:
        """Return the positions defined for a grapheme in positional data.

        Returns empty tuple if the grapheme has no positional overrides.
        """
        if not self.positional_graphemes or grapheme not in self.positional_graphemes:
            return ()
        return tuple(self.positional_graphemes[grapheme].keys())

    # ─── Ancestry accessors ─────────────────────────────────────────

    def get_ancestors(self, role: Optional[AncestorRole] = None) -> Tuple[Ancestor, ...]:
        """Return ancestors, optionally filtered by role.
        Synthesises from parent field if ancestors tuple is empty."""
        anc = self.ancestors
        if not anc and self.inherits:
            anc = (Ancestor(self.inherits, AncestorRole.PARENT, 1.0),)
        if role is not None:
            anc = tuple(a for a in anc if a.role == role)
        return anc

    @property
    def parent(self) -> Optional[str]:
        """Deprecated alias of :attr:`inherits`."""
        warnings.warn(
            f"LanguageSpec.parent is deprecated and will be removed in "
            f"{VERSION_MAJOR + 1}.0.0; use LanguageSpec.inherits.",
            DeprecationWarning,
            stacklevel=2,
        )
        return self.inherits

    @property
    def glottolog_code(self) -> Optional[str]:
        """Deprecated: read ``linguatag.catalog_ids(spec.code)``."""
        warnings.warn("LanguageSpec.glottolog_code is deprecated; use "
                      "linguatag.catalog_ids(spec.code)", DeprecationWarning, stacklevel=2)
        return catalog_ids(self.code).get("glottolog_code")

    @property
    def wikidata_qid(self) -> Optional[str]:
        """Deprecated: read ``linguatag.catalog_ids(spec.code)``."""
        warnings.warn("LanguageSpec.wikidata_qid is deprecated; use "
                      "linguatag.catalog_ids(spec.code)", DeprecationWarning, stacklevel=2)
        return catalog_ids(self.code).get("wikidata_qid")

    @property
    def primary_parent(self) -> Optional[str]:
        """The primary parent code."""
        if self.inherits:
            return self.inherits
        parents = self.get_ancestors(AncestorRole.PARENT)
        return parents[0].code if parents else None

    @property
    def substrate_codes(self) -> Tuple[str, ...]:
        return tuple(a.code for a in self.get_ancestors(AncestorRole.SUBSTRATE))

    @property
    def superstrate_codes(self) -> Tuple[str, ...]:
        return tuple(a.code for a in self.get_ancestors(AncestorRole.SUPERSTRATE))

    @property
    def contact_codes(self) -> Tuple[str, ...]:
        """All non-parent ancestor codes."""
        return tuple(
            a.code for a in self.get_ancestors()
            if a.role != AncestorRole.PARENT
        )
