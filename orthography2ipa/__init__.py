"""orthography2ipa - Linguistically motivated grapheme→IPA and allophone maps.

The engine (:class:`G2P`, :func:`transcribe`) turns text into IPA by resolving the
declarative :class:`LanguageSpec` of a language through a per-word candidate lattice
that a :class:`LatticeRescorer` may re-rank. :func:`get` and :func:`resolve` look up a spec by
code. A lexicon overlay, dialect transforms and the distance metrics sit alongside the
engine as optional tools.

    >>> import orthography2ipa
    >>> orthography2ipa.get("en-GB").graphemes["th"]
    ['θ', 'ð']
"""

from orthography2ipa.distance import (
    GraphemeDivergence,
    SpellingDivergence,
    InventoryDistance,
    PhonologicalDistance,
    allophone_overlap,
    full_distance,
    grapheme_divergence,
    spelling_divergence,
    inventory_distance,
    orthographic_distance,
    pairwise_distances,
    phonological_distance,
    segment_distance,
    tone_distance,
)
from orthography2ipa.g2p import (
    ConfidenceBreakdown,
    G2P,
    TranscriptionResult,
    WordTranscription,
    transcribe,
)
from orthography2ipa.features import GraphemeFeatures, WordFeatures
from orthography2ipa.exceptions import UnmappedGraphemeWarning
from orthography2ipa.lexicon import (
    parse_lexicon_text,
    load_lexicon,
    packaged_lexicon,
    is_ipa_string,
    resolve_lexicon_source,
    packaged_fragments,
    packaged_lexicon_sources,
    validate_lexicon_text,
)
from orthography2ipa.phonetok import (
    Candidate,
    GraphemeContext,
    IPAPath,
    PhonetokTokenizer,
    SegmentSlot,
    Token,
    TokenKind,
    TokenSequence,
    expand_arabic_gemination,
)
from orthography2ipa.rescorer import LatticeRescorer, RescoreContext
from orthography2ipa.sentence import (
    WordContext,
    Position,
    SentenceLattice,
    WordSlot,
)
from orthography2ipa.allophony import (
    AllophoneRescorer,
    compile_allophone_rescorer,
)
from orthography2ipa.registry import (
    ancestry_chain,
    available_codes,
    available_families,
    get,
    get_syllabifier,
    resolve,
    resolves_exactly,
)
from orthography2ipa.sandhi import SandhiEngine
from orthography2ipa.transforms import (
    DIALECT_PROFILES,
    DialectTransform,
    IPAChainShift,
    IPALexicalRule,
    IPARule,
    apply_transform,
    available_profiles,
    debias_lisbon,
    load_clup_profile,
)
from orthography2ipa.plugins import SandhiPlugin
from orthography2ipa.registry import UnknownVariantWarning
from orthography2ipa.phonemes import phoneme_set
from orthography2ipa.inventory import (
    STRESS_MARKS,
    dead_allophone_rules,
    emission_inventory,
    phoneme_inventory,
    tokenize,
)
from orthography2ipa.underspecification import (
    is_underdetermined,
    mark_density,
    underdetermined_positions,
)
from orthography2ipa.stress import (
    apply_stress_mark,
    detect_stress,
    detect_stress_by_weight,
    is_cliticless,
    syllabify,
    syllabify_ipa,
)
from orthography2ipa.vowels import is_ipa_vowel
from orthography2ipa.markup import MarkupError, parse_markup
from orthography2ipa.pipeline import Pipeline
from orthography2ipa.revision import lexicon_revision, spec_revision, transcription_revision
from orthography2ipa.syllabifier_plugin import SyllabifierPlugin
from orthography2ipa.types import (
    AllophoneMap, AllophoneRule, Ancestor, AncestorRole, Grapheme2IPA,
    LanguageSpec, Location, OrthographyKind, OrthographyStandard,
    PositionalGrapheme2IPA, QualityTier,
    SandhiRule, ScriptType, StressRules,
)

__all__ = [
    "transcribe",
    "G2P",
    "Pipeline",
    "ConfidenceBreakdown",
    "TranscriptionResult",
    "WordTranscription",
    "WordFeatures",
    "GraphemeFeatures",
    "get",
    "resolve",
    "resolves_exactly",
    "ancestry_chain",
    "available_codes",
    "available_families",
    "resolve_lexicon_source",
    "load_lexicon",
    "packaged_lexicon",
    "packaged_fragments",
    "packaged_lexicon_sources",
    "spec_revision",
    "lexicon_revision",
    "transcription_revision",
    "is_ipa_string",
    "validate_lexicon_text",
    "WordContext",
    "SandhiEngine",
    "LanguageSpec",
    "Location",
    "OrthographyKind",
    "OrthographyStandard",
    "Grapheme2IPA",
    "AllophoneMap",
    "Ancestor",
    "AncestorRole",
    "PositionalGrapheme2IPA",
    "QualityTier",
    "ScriptType",
    "SandhiRule",
    "AllophoneRule",
    "AllophoneRescorer",
    "compile_allophone_rescorer",
    "StressRules",
    "SandhiPlugin",
    "UnknownVariantWarning",
    "emission_inventory",
    "phoneme_inventory",
    "phoneme_set",
    "tokenize",
    "dead_allophone_rules",
    "STRESS_MARKS",
    "is_underdetermined",
    "underdetermined_positions",
    "mark_density",
    "detect_stress",
    "apply_stress_mark",
    "syllabify",
    "syllabify_ipa",
    "SyllabifierPlugin",
    "get_syllabifier",
    "PhonetokTokenizer",
    "expand_arabic_gemination",
    "detect_stress_by_weight",
    "is_cliticless",
    "is_ipa_vowel",
    "MarkupError",
    "parse_markup",
    "parse_lexicon_text",
    "UnmappedGraphemeWarning",
    "Token",
    "TokenKind",
    "IPAPath",
    "Candidate",
    "SegmentSlot",
    "GraphemeContext",
    "TokenSequence",
    "LatticeRescorer",
    "RescoreContext",
    "Position",
    "WordSlot",
    "SentenceLattice",
    "segment_distance",
    "inventory_distance",
    "grapheme_divergence",
    "allophone_overlap",
    "phonological_distance",
    "full_distance",
    "pairwise_distances",
    "InventoryDistance",
    "GraphemeDivergence",
    "SpellingDivergence",
    "spelling_divergence",
    "PhonologicalDistance",
    # transforms
    "apply_transform",
    "debias_lisbon",
    "available_profiles",
    "DIALECT_PROFILES",
    "DialectTransform",
    "IPARule",
    "IPAChainShift",
    "IPALexicalRule",
    "load_clup_profile",
]
from orthography2ipa.version import VERSION_STR
__version__ = VERSION_STR
