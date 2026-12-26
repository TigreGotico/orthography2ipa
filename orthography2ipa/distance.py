"""distance — phonological distance metrics between languages.

Segment distance is the normalised Hamming distance on distinctive-feature
vectors. Inventory distance combines the Jaccard index on phoneme sets with a
feature-weighted matching. Grapheme divergence compares how languages that share
a script map the same graphemes to IPA. :func:`phonological_distance` combines
the sound axes (inventory and allophony) only: script is not phonology, and
mixing it in would put Hindi and Urdu far apart. Use ``weighted_full_distance``
to weigh sound and spelling together. Guide: ``docs/guide/distance.md``.
"""
from __future__ import annotations

import functools

import linguatag
from dataclasses import dataclass
from typing import Dict, List, Set, Tuple

from orthography2ipa.feats import NUM_FEATURES, _profile, phonetic_distance, vectorize_phones
from orthography2ipa.types import LanguageSpec, WeightedDistance

__all__ = [
    "Feature",
    "FeatureVector",
    #  "SegmentDistance",
    "InventoryDistance",
    "GraphemeDivergence",
    "PhonologicalDistance",
    "segment_distance",
    "inventory_distance",
    "grapheme_divergence",
    "allophone_overlap",
    "phonological_distance",
    "pairwise_distances",
    "full_distance",
    "tone_distance",
    "orthographic_distance",
    "phoneme_coverage",
    "weighted_full_distance",
    "positional_divergence",
    "WeightedDistance",
]

# ═══════════════════════════════════════════════════════════════════════════
# Distinctive feature system
# ═══════════════════════════════════════════════════════════════════════════
#
# We use 21-feature SPE/IPA system as the canonical source for phonetic feature vectors and segment distances.
#
#   - 21 distinctive features:
#       syllabic, sonorant, consonantal, continuant, delayed_release,
#       lateral, nasal, strident, voice, spread_glottis, constricted_glottis,
#       anterior, coronal, distributed, labial, high, low, back, round,
#       tense, long
#
#   - Linguistically weighted distance (major class features 7× heavier)
#   - Native diacritic/modifier handling (ː, ˤ, ˞, ̻)
#   - Vowel/consonant-aware scoring
#

Feature = str
FeatureVector = Tuple[float, ...]

_FEATURE_NAMES: Tuple[Feature, ...] = (
    "syllabic",  # 0
    "sonorant",  # 1
    "consonantal",  # 2
    "continuant",  # 3
    "delayed_release",  # 4
    "lateral",  # 5
    "nasal",  # 6
    "strident",  # 7
    "voice",  # 8
    "spread_glottis",  # 9
    "constricted_glottis",  # 10
    "anterior",  # 11
    "coronal",  # 12
    "distributed",  # 13
    "labial",  # 14
    "high",  # 15
    "low",  # 16
    "back",  # 17
    "round",  # 18
    "tense",  # 19
    "long",  # 20
    "click",  # 21
    "nasal_vowel",  # 22
)

_NEUTRAL: FeatureVector = tuple(0.5 for _ in range(NUM_FEATURES))


def _pm_vec_to_floats(vec: List) -> FeatureVector:
    """Convert True/False/None vector to 0.0/1.0/0.5 floats."""
    return tuple(
        1.0 if v is True else (0.0 if v is False else 0.5)
        for v in vec
    )


# ═══════════════════════════════════════════════════════════════════════════
# Feature lookup
# ═══════════════════════════════════════════════════════════════════════════

def _feature_vector(segment: str) -> FeatureVector:
    """Return the 23-feature vector of the vendored table for *segment*.

    handles composite phones (diacritics,  modifiers like ˤ ˞ ː) natively.
    Returns the neutral vector (all 0.5)
    if the segment is unknown, so distance calculations degrade gracefully.
    """
    if not segment or segment == "∅":
        return _NEUTRAL
    try:
        return _pm_vec_to_floats(vectorize_phones(segment))
    except (ValueError, KeyError):
        # Fallback: try stripping common combining marks
        stripped = segment
        for diac in ("̃", "̥", "̩", "̪", "̻", "̺", "̝", "̞", "̈", "̊", "̆",
                     "ʰ", "ʷ", "ʱ", "ˤ", "ˠ", "ʲ", "ˑ", "ː"):
            stripped = stripped.replace(diac, "")
        if stripped and stripped != segment:
            try:
                return _pm_vec_to_floats(vectorize_phones(stripped))
            except (ValueError, KeyError):
                pass
        return _NEUTRAL


# ═══════════════════════════════════════════════════════════════════════════
# Segment-level distance
# ═══════════════════════════════════════════════════════════════════════════

@functools.lru_cache(maxsize=1 << 18)
def segment_distance(seg_a: str, seg_b: str, strict: bool = False) -> float:
    """Phonetic distance between two IPA segments, normalised to [0.0, 1.0].

    The feature distance weighs the major-class features (syllabic, sonorant,
    consonantal) above the minor ones (strident, distributed, long). A vowel against a
    consonant always returns 1.0. With ``strict=True``, a segment that gives an all-0.5
    (unknown) feature vector raises ``ValueError``. The default degrades gracefully.
    """
    if seg_a == seg_b:
        return 0.0
    if not seg_a or not seg_b or seg_a == "∅" or seg_b == "∅":
        return 1.0
    if strict:
        for seg in (seg_a, seg_b):
            vec = _feature_vector(seg)
            if all(v == 0.5 for v in vec):
                raise ValueError(f"Unknown IPA segment: {seg!r}")
    try:
        d = phonetic_distance(seg_a, seg_b)
        # returns 0–1 for vowels, 0–2 for consonants.
        # Normalise to [0, 1].
        return min(d, 1.0)
    except (ValueError, KeyError):
        # Fallback: normalised Hamming distance over the raw feature vectors
        # (mean absolute difference per feature, each in [0, 1]).
        vec_a = _feature_vector(seg_a)
        vec_b = _feature_vector(seg_b)
        diff = sum(abs(a - b) for a, b in zip(vec_a, vec_b))
        return diff / NUM_FEATURES


# ═══════════════════════════════════════════════════════════════════════════
# Inventory-level distance
# ═══════════════════════════════════════════════════════════════════════════

def _extract_phonemes(spec: LanguageSpec) -> Set[str]:
    """The language's phoneme inventory.

    Prefers the inventory the spec DECLARES. A language's sounds are not a
    property of its writing system: an unwritten language has a phonology and no
    graphemes, and a logographic script encodes no sound at all, so reading the
    inventory out of the spelling cannot work for either.

    Falls back to deriving it from ``graphemes`` when no inventory is declared —
    which is what every spec did before ``phonemes`` existed, and what leaves them
    unchanged.
    """
    if spec.phonemes:
        return {p for p in spec.phonemes if p}

    phonemes: Set[str] = set()
    for ipa_list in spec.graphemes.values():
        for ipa in ipa_list:
            if ipa and ipa != "":
                phonemes.add(ipa)
    return phonemes


def _extract_allophones(spec: LanguageSpec) -> Set[str]:
    """Extract the set of all surface realisations."""
    phones: Set[str] = set()
    for allo_list in spec.allophones.values():
        for allo in allo_list:
            if allo and allo not in ("∅", ""):
                phones.add(allo)
    return phones


@dataclass(frozen=True)
class InventoryDistance:
    """Result of comparing two phoneme inventories."""
    jaccard: float
    """Jaccard distance (1 - |A∩B|/|A∪B|) on raw phoneme sets."""
    feature_mean: float
    """Mean minimum feature distance (for each phoneme in A, find closest
    in B; average over both directions)."""
    size_a: int
    """Number of phonemes in language A."""
    size_b: int
    """Number of phonemes in language B."""
    shared: int
    """Number of phonemes in common."""

    def __repr__(self) -> str:
        return (
            f"InventoryDistance(jaccard={self.jaccard:.3f}, "
            f"feature={self.feature_mean:.3f}, "
            f"shared={self.shared}/{max(self.size_a, self.size_b)})"
        )


def inventory_distance(spec_a: LanguageSpec, spec_b: LanguageSpec) -> InventoryDistance:
    """Compare the phoneme inventories of two languages."""
    set_a = _extract_phonemes(spec_a)
    set_b = _extract_phonemes(spec_b)

    shared = set_a & set_b
    union = set_a | set_b
    jaccard = 1.0 - (len(shared) / len(union)) if union else 0.0

    # Feature-based: mean minimum distance (asymmetric, then average)
    def _mean_min_dist(src: Set[str], tgt: Set[str]) -> float:
        if not src or not tgt:
            return 1.0
        # A vowel against a consonant is 1.0, so only the segments of the
        # class of ``s`` need a call.
        by_class = {True: [], False: []}
        for t in tgt:
            by_class[bool(_profile(t)[0])].append(t)
        total = 0.0
        for s in src:
            if s in tgt:
                continue  # segment_distance(s, s) is 0.0
            vowel = bool(_profile(s)[0])
            best = 1.0 if by_class[not vowel] else None
            for t in by_class[vowel]:
                d = segment_distance(s, t)
                if best is None or d < best:
                    best = d
            total += best
        return total / len(src)

    fwd = _mean_min_dist(set_a, set_b)
    bwd = _mean_min_dist(set_b, set_a)

    return InventoryDistance(
        jaccard=jaccard,
        feature_mean=(fwd + bwd) / 2,
        size_a=len(set_a),
        size_b=len(set_b),
        shared=len(shared),
    )


# ═══════════════════════════════════════════════════════════════════════════
# Grapheme divergence
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class GraphemeDivergence:
    """How differently two languages use the same graphemes."""
    shared_graphemes: int
    """Number of grapheme keys in common."""
    total_graphemes: int
    """Number of grapheme keys in the union."""
    mean_ipa_distance: float
    """Mean feature distance between IPA mappings of shared graphemes."""
    overlap_ratio: float
    """Fraction of shared graphemes (Jaccard on grapheme key sets)."""

    def __repr__(self) -> str:
        return (
            f"GraphemeDivergence(shared={self.shared_graphemes}/"
            f"{self.total_graphemes}, ipa_dist={self.mean_ipa_distance:.3f}, "
            f"overlap={self.overlap_ratio:.3f})"
        )


def grapheme_divergence(spec_a: LanguageSpec, spec_b: LanguageSpec) -> GraphemeDivergence:
    """Measure how differently two languages map shared graphemes to IPA."""
    keys_a = set(k.lower() for k in spec_a.graphemes)
    keys_b = set(k.lower() for k in spec_b.graphemes)
    shared = keys_a & keys_b
    union = keys_a | keys_b

    if not shared:
        return GraphemeDivergence(0, len(union), 1.0, 0.0)

    ga = {k.lower(): v for k, v in spec_a.graphemes.items()}
    gb = {k.lower(): v for k, v in spec_b.graphemes.items()}

    total_dist = 0.0
    for key in shared:
        ipa_a = ga[key]
        ipa_b = gb[key]
        # For each grapheme, compute mean pairwise feature distance
        # between the IPA sets
        if not ipa_a or not ipa_b:
            total_dist += 1.0
            continue
        # Minimum distance from each IPA in A to closest in B, averaged
        min_dists: List[float] = []
        for ia in ipa_a:
            if not ia:
                continue
            best = min((segment_distance(ia, ib) for ib in ipa_b if ib), default=1.0)
            min_dists.append(best)
        for ib in ipa_b:
            if not ib:
                continue
            best = min((segment_distance(ib, ia) for ia in ipa_a if ia), default=1.0)
            min_dists.append(best)
        total_dist += (sum(min_dists) / len(min_dists)) if min_dists else 1.0

    overlap = len(shared) / len(union) if union else 0.0

    return GraphemeDivergence(
        shared_graphemes=len(shared),
        total_graphemes=len(union),
        mean_ipa_distance=total_dist / len(shared),
        overlap_ratio=overlap,
    )


# ═══════════════════════════════════════════════════════════════════════════
# Allophone overlap
# ═══════════════════════════════════════════════════════════════════════════

def allophone_overlap(spec_a: LanguageSpec, spec_b: LanguageSpec) -> float:
    """Jaccard similarity (0–1) of the allophone surface-form inventories."""
    set_a = _extract_allophones(spec_a)
    set_b = _extract_allophones(spec_b)
    if not set_a and not set_b:
        return 1.0
    union = set_a | set_b
    shared = set_a & set_b
    return len(shared) / len(union) if union else 0.0


# ═══════════════════════════════════════════════════════════════════════════
# Combined phonological distance
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class PhonologicalDistance:
    """Combined phonological distance between two languages.

    ``combined`` is computed from the two axes that describe SOUND — the phoneme
    inventory and the allophone system.  It says nothing about how either language
    is WRITTEN, and it must not: Hindi and Urdu share a phonology and not a script,
    Serbian and Croatian likewise; a phonological metric that read the writing system
    would call each of those pairs distant, which is simply false.

    The orthographic axes are measured separately and deliberately kept out of the
    score: :func:`grapheme_divergence` (reading — same letters, which sounds?),
    :func:`spelling_divergence` (spelling — same sounds, which letters?) and
    :func:`orthographic_distance` (which also factors in the script).
    """
    inventory: InventoryDistance
    grapheme: GraphemeDivergence
    """Grapheme (reading) divergence, reported for reference only.

    NOT a term of ``combined`` — orthography is not phonology.  Read it when you want
    the orthographic side; do not read it expecting it to be inside the score.
    """
    allophone_sim: float
    combined: float
    """Weighted combination of the PHONOLOGICAL axes only (inventory + allophony):
    0.0 = identical, 1.0 = maximally different."""

    def __repr__(self) -> str:
        return (
            f"PhonologicalDistance(combined={self.combined:.3f}, "
            f"inv={self.inventory.feature_mean:.3f}, "
            f"allo={self.allophone_sim:.3f}, "
            f"[graph={self.grapheme.mean_ipa_distance:.3f} not scored])"
        )


def phonological_distance(
        spec_a: LanguageSpec,
        spec_b: LanguageSpec,
        *,
        w_inventory: float = 0.60,
        w_allophone: float = 0.40,
) -> PhonologicalDistance:
    """Compute a combined phonological distance between two languages.

    The score uses the phoneme inventories (each spec's declared ``phonemes`` first, see
    :func:`_extract_phonemes`) and the allophone systems, weighted by *w_inventory* and
    *w_allophone* (which should sum to 1.0). The grapheme mapping is reported on the
    result and takes no part in the score, so two languages with one phonology and two
    scripts come out near-identical. For spelling use :func:`grapheme_divergence`,
    :func:`spelling_divergence` or :func:`orthographic_distance`, and use
    :func:`weighted_full_distance` to weigh sound and spelling together.
    """
    inv = inventory_distance(spec_a, spec_b)
    gra = grapheme_divergence(spec_a, spec_b)
    allo = allophone_overlap(spec_a, spec_b)

    # Normalise allophone to distance (1 - similarity)
    allo_dist = 1.0 - allo

    combined = (
            w_inventory * inv.feature_mean
            + w_allophone * allo_dist
    )

    return PhonologicalDistance(
        inventory=inv,
        grapheme=gra,
        allophone_sim=allo,
        combined=combined,
    )


# ═══════════════════════════════════════════════════════════════════════════
# Pairwise distance matrix
# ═══════════════════════════════════════════════════════════════════════════

def pairwise_distances(
        specs: List[LanguageSpec],
        metric: str = "combined",
) -> List[List[float]]:
    """Compute a symmetric distance matrix for a list of languages.

    Parameters
    ----------
    specs : list of LanguageSpec
    metric : str
        "combined" (default), "inventory", "grapheme", "allophone",
        or "ancestry" (uses ancestry-weighted phylogenetic distance).

    Returns
    -------
    List[List[float]]
        Square distance matrix (0-indexed, same order as *specs*).
    """
    n = len(specs)
    matrix = [[0.0] * n for _ in range(n)]

    for i in range(n):
        for j in range(i + 1, n):
            if metric == "ancestry":
                d = 1.0 - linguatag.ancestry_similarity(specs[i].code, specs[j].code)
            else:
                pd = phonological_distance(specs[i], specs[j])
                if metric == "combined":
                    d = pd.combined
                elif metric == "inventory":
                    d = pd.inventory.feature_mean
                elif metric == "grapheme":
                    d = pd.grapheme.mean_ipa_distance
                elif metric == "allophone":
                    d = 1.0 - pd.allophone_sim
                else:
                    d = pd.combined
            matrix[i][j] = d
            matrix[j][i] = d

    return matrix


def full_distance(
        spec_a: LanguageSpec,
        spec_b: LanguageSpec,
        *,
        w_phonological: float = 0.60,
        w_ancestry: float = 0.40,
) -> float:
    """Combined phonological + ancestry distance.

    It combines :func:`phonological_distance` (inventory and allophones, no orthography)
    with the ancestry distance, weighted by *w_phonological* and *w_ancestry* (which
    should sum to 1.0), and lies in [0.0, 1.0]. To include the writing system, use :func:`weighted_full_distance`,
    which has a ``w_grapheme`` term.
    """
    pd = phonological_distance(spec_a, spec_b)
    anc_sim = linguatag.ancestry_similarity(spec_a.code, spec_b.code)
    return w_phonological * pd.combined + w_ancestry * (1.0 - anc_sim)


# ═══════════════════════════════════════════════════════════════════════════
# Tone distance
# ═══════════════════════════════════════════════════════════════════════════

def tone_distance(spec_a: LanguageSpec, spec_b: LanguageSpec) -> float:
    """Jaccard distance on tone inventories.

    Languages with no tones get distance 0.0 from each other,
    maximal distance (1.0) from tonal languages.
    """
    inv_a = spec_a.tone_inventory
    inv_b = spec_b.tone_inventory
    set_a = set(inv_a.keys()) if inv_a else set()
    set_b = set(inv_b.keys()) if inv_b else set()

    if not set_a and not set_b:
        return 0.0
    if not set_a or not set_b:
        return 1.0

    union = set_a | set_b
    shared = set_a & set_b
    return 1.0 - (len(shared) / len(union))


# ═══════════════════════════════════════════════════════════════════════════
# Orthographic distance (integrates script distance)
# ═══════════════════════════════════════════════════════════════════════════

def orthographic_distance(spec_a: LanguageSpec, spec_b: LanguageSpec) -> float:
    """Combined distance factoring in script difference.

    For same-script languages, this reduces to grapheme divergence.
    For cross-script languages, adds script typological distance.
    """
    from linguatag import script_distance_by_name

    gra = grapheme_divergence(spec_a, spec_b)

    # Try to get script distance
    try:
        s_dist = script_distance_by_name(spec_a.script, spec_b.script)
    except KeyError:
        s_dist = 0.0 if spec_a.script == spec_b.script else 0.5

    if s_dist == 0.0:
        return gra.mean_ipa_distance
    return 0.6 * s_dist + 0.4 * gra.mean_ipa_distance


# ═══════════════════════════════════════════════════════════════════════════
# Phoneme coverage (asymmetric)
# ═══════════════════════════════════════════════════════════════════════════

def phoneme_coverage(spec_native: LanguageSpec, spec_target: LanguageSpec) -> float:
    """Asymmetric: fraction of spec_target's phonemes already in spec_native's inventory.

    Parameters
    ----------
    spec_native : LanguageSpec
        The learner's native language.
    spec_target : LanguageSpec
        The language being acquired.

    Returns
    -------
    float
        1.0 = spec_native covers all of spec_target's phonemes (easy transfer).
        0.0 = no shared phonemes (hard transfer).
    """
    native_phones = _extract_phonemes(spec_native)
    target_phones = _extract_phonemes(spec_target)
    if not target_phones:
        return 1.0
    return len(native_phones & target_phones) / len(target_phones)


# ═══════════════════════════════════════════════════════════════════════════
# Weighted full distance
# ═══════════════════════════════════════════════════════════════════════════

def weighted_full_distance(
        spec_a: LanguageSpec,
        spec_b: LanguageSpec,
        *,
        w_inventory: float = 0.25,
        w_grapheme: float = 0.20,
        w_allophone: float = 0.15,
        w_ancestry: float = 0.40,
        w_temporal: float = 0.0,
        reference_year: int = 2025,
) -> "WeightedDistance":
    """Single configurable entry point combining all distance components.

    The weights *w_inventory*, *w_grapheme*, *w_allophone* and *w_ancestry* need not
    sum to 1.0, because they are normalised. *w_temporal* defaults to ``0.0`` (disabled).
    A positive value includes ``linguatag.temporal_distance``, with *reference_year* for living
    languages. When either language lacks timespan data, that component is dropped and
    the other weights are renormalised. Returns a frozen :class:`WeightedDistance` with the
    per-component scores and the weighted ``combined`` value in [0.0, 1.0].
    """
    inv = inventory_distance(spec_a, spec_b)
    gra = grapheme_divergence(spec_a, spec_b)
    allo = allophone_overlap(spec_a, spec_b)
    anc = linguatag.ancestry_similarity(spec_a.code, spec_b.code)
    temp = linguatag.temporal_distance(spec_a.code, spec_b.code, reference_year=reference_year)

    # If temporal data is unavailable, exclude it from the combined score
    effective_w_temporal = w_temporal if temp is not None else 0.0
    total_w = w_inventory + w_grapheme + w_allophone + w_ancestry + effective_w_temporal
    combined = (
        w_inventory * inv.feature_mean
        + w_grapheme * gra.mean_ipa_distance
        + w_allophone * (1.0 - allo)
        + w_ancestry * (1.0 - anc)
        + effective_w_temporal * (temp if temp is not None else 0.0)
    ) / total_w
    return WeightedDistance(
        inventory=inv.feature_mean,
        grapheme=gra.mean_ipa_distance,
        allophone=allo,
        ancestry=anc,
        temporal=temp,
        combined=combined,
        weights=(w_inventory, w_grapheme, w_allophone, w_ancestry, w_temporal),
    )


# ═══════════════════════════════════════════════════════════════════════════
# Positional divergence
# ═══════════════════════════════════════════════════════════════════════════

def positional_divergence(spec_a: LanguageSpec, spec_b: LanguageSpec) -> float:
    """Measures how differently two specs use positional grapheme overrides.

    Returns 0.0 when neither spec has positional graphemes or when specs are
    identical.  Returns a float in [0.0, 1.0].

    Parameters
    ----------
    spec_a, spec_b : LanguageSpec
        Languages to compare.

    Returns
    -------
    float
        0.0 = identical positional usage; 1.0 = maximally different.
    """
    def _get_positional_mappings(spec: LanguageSpec) -> Dict[str, Dict[str, str]]:
        """Return {grapheme: {position_value: ipa_candidates}} for positional graphemes."""
        result: Dict[str, Dict[str, str]] = {}
        for grapheme, pos_map in spec.positional_graphemes.items():
            entry: Dict[str, str] = {}
            for pos, ipa_list in pos_map.items():
                entry[pos.value] = ipa_list[0] if ipa_list else ""
            if entry:
                result[grapheme] = entry
        return result

    pos_a = _get_positional_mappings(spec_a)
    pos_b = _get_positional_mappings(spec_b)

    if not pos_a and not pos_b:
        return 0.0

    all_graphemes = set(pos_a) | set(pos_b)
    if not all_graphemes:
        return 0.0

    total_divergence = 0.0
    for g in all_graphemes:
        if g in pos_a and g not in pos_b:
            total_divergence += 1.0
        elif g in pos_b and g not in pos_a:
            total_divergence += 1.0
        else:
            # Both have positional overrides for this grapheme
            positions = set(pos_a[g]) | set(pos_b[g])
            for pos in positions:
                ipa_a = pos_a[g].get(pos)
                ipa_b = pos_b[g].get(pos)
                if ipa_a is None or ipa_b is None:
                    total_divergence += 1.0 / len(positions)
                else:
                    total_divergence += segment_distance(ipa_a, ipa_b) / len(positions)

    return min(1.0, total_divergence / len(all_graphemes))


# ═══════════════════════════════════════════════════════════════════════════
# Spelling divergence — the inverse of grapheme divergence
# ═══════════════════════════════════════════════════════════════════════════

@dataclass(frozen=True)
class SpellingDivergence:
    """How differently two orthographies WRITE the same sounds."""

    shared_phonemes: int
    """Number of phonemes both orthographies can spell."""
    total_phonemes: int
    """Number of phonemes in the union of the two inverted maps."""
    mean_distance: float
    """Mean spelling distance over the shared phonemes (0 = spelled identically)."""
    identical_spellings: int
    """Shared phonemes the two orthographies spell exactly alike."""
    disjoint_spellings: int
    """Shared phonemes for which the two share no spelling at all."""


def _invert_graphemes(spec: LanguageSpec) -> Dict[str, Set[str]]:
    """Invert a spec's grapheme map into ``phoneme -> {graphemes that write it}``.

    ``graphemes`` answers "how is this written pronounced?"; the inverse answers
    "how is this sound written?". A grapheme with several candidates contributes
    to each of them, and a phoneme is routinely spelled several ways.
    """
    inverted: Dict[str, Set[str]] = {}
    for grapheme, ipas in (spec.graphemes or {}).items():
        for ipa in (ipas or ()):
            if not ipa:
                continue  # a silent grapheme spells no phoneme
            inverted.setdefault(ipa, set()).add(grapheme.lower())
    return inverted


def spelling_divergence(
        spec_a: LanguageSpec, spec_b: LanguageSpec) -> SpellingDivergence:
    """Measure how differently two orthographies spell the same phonemes.

    The inverse of :func:`grapheme_divergence`. That one asks about reading: given the
    same text, do the two sound alike (``j`` is /ʒ/ in Portuguese and /x/ in Spanish)?
    This one asks about spelling: given the same sound, do the two write it alike?
    Reintegrationist and RAG Galician share a phonology and spell /ɲ/ with ``nh`` and
    ``ñ``, so their reading divergence is nil, and only this function sees the
    difference. Returns 1.0 (maximal divergence) when the two share no phoneme.
    """
    inv_a = _invert_graphemes(spec_a)
    inv_b = _invert_graphemes(spec_b)
    shared = set(inv_a) & set(inv_b)
    union = set(inv_a) | set(inv_b)
    if not shared:
        return SpellingDivergence(0, len(union), 1.0, 0, 0)

    distances: List[float] = []
    identical = 0
    disjoint = 0
    for phoneme in shared:
        spellings_a, spellings_b = inv_a[phoneme], inv_b[phoneme]
        overlap = spellings_a & spellings_b
        # Jaccard distance over the sets of graphemes that write this phoneme:
        # 0.0 when both orthographies spell it exactly the same way, 1.0 when
        # they share no spelling for it at all.
        distance = 1.0 - len(overlap) / len(spellings_a | spellings_b)
        distances.append(distance)
        if distance == 0.0:
            identical += 1
        elif not overlap:
            disjoint += 1

    return SpellingDivergence(
        shared_phonemes=len(shared),
        total_phonemes=len(union),
        mean_distance=sum(distances) / len(distances),
        identical_spellings=identical,
        disjoint_spellings=disjoint,
    )
