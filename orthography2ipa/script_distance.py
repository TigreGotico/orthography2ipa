"""script_distance — deprecated. Use ``linguatag.script_distance`` and
``linguatag.script_distance_by_name``.

The two functions here warn and return the linguatag result.
``ScriptFeatures`` and ``SCRIPT_REGISTRY`` stay as data only.
"""
from __future__ import annotations

import warnings
from dataclasses import dataclass
from typing import Dict, Tuple

import linguatag

from orthography2ipa.types import ScriptType

__all__ = [
    "ScriptFeatures",
    "SCRIPT_REGISTRY",
    "script_distance",
    "script_distance_by_name",
]


@dataclass(frozen=True)
class ScriptFeatures:
    """Typological feature bundle for a writing system."""

    name: str
    script_type: ScriptType
    directionality: str  # "LTR", "RTL", "TTB"
    has_case: bool
    vowel_marking: str  # "full", "partial", "inherent", "none"
    unicode_block: str
    ancestor_scripts: Tuple[str, ...] = ()


# ═══════════════════════════════════════════════════════════════════════════
# Pre-built registry of major scripts
# ═══════════════════════════════════════════════════════════════════════════

SCRIPT_REGISTRY: Dict[str, ScriptFeatures] = {
    "Latin": ScriptFeatures(
        "Latin", ScriptType.ALPHABET, "LTR", True, "full",
        "Basic Latin", ("Etruscan", "Greek", "Phoenician"),
    ),
    "Cyrillic": ScriptFeatures(
        "Cyrillic", ScriptType.ALPHABET, "LTR", True, "full",
        "Cyrillic", ("Greek", "Phoenician"),
    ),
    "Greek": ScriptFeatures(
        "Greek", ScriptType.ALPHABET, "LTR", True, "full",
        "Greek", ("Phoenician",),
    ),
    "Armenian": ScriptFeatures(
        "Armenian", ScriptType.ALPHABET, "LTR", True, "full",
        "Armenian", ("Greek", "Phoenician"),
    ),
    "Georgian": ScriptFeatures(
        "Georgian", ScriptType.ALPHABET, "LTR", False, "full",
        "Georgian", ("Greek", "Phoenician"),
    ),
    "Arabic": ScriptFeatures(
        "Arabic", ScriptType.ABJAD, "RTL", False, "partial",
        "Arabic", ("Nabataean", "Aramaic", "Phoenician"),
    ),
    "Hebrew": ScriptFeatures(
        "Hebrew", ScriptType.ABJAD, "RTL", False, "partial",
        "Hebrew", ("Aramaic", "Phoenician"),
    ),
    "Devanagari": ScriptFeatures(
        "Devanagari", ScriptType.ABUGIDA, "LTR", False, "inherent",
        "Devanagari", ("Brahmi",),
    ),
    "Bengali": ScriptFeatures(
        "Bengali", ScriptType.ABUGIDA, "LTR", False, "inherent",
        "Bengali", ("Brahmi",),
    ),
    "Tamil": ScriptFeatures(
        "Tamil", ScriptType.ABUGIDA, "LTR", False, "inherent",
        "Tamil", ("Brahmi",),
    ),
    "Telugu": ScriptFeatures(
        "Telugu", ScriptType.ABUGIDA, "LTR", False, "inherent",
        "Telugu", ("Brahmi",),
    ),
    "Kannada": ScriptFeatures(
        "Kannada", ScriptType.ABUGIDA, "LTR", False, "inherent",
        "Kannada", ("Brahmi",),
    ),
    "Gurmukhi": ScriptFeatures(
        "Gurmukhi", ScriptType.ABUGIDA, "LTR", False, "inherent",
        "Gurmukhi", ("Brahmi",),
    ),
    "Thai": ScriptFeatures(
        "Thai", ScriptType.ABUGIDA, "LTR", False, "inherent",
        "Thai", ("Brahmi",),
    ),
    "Tibetan": ScriptFeatures(
        "Tibetan", ScriptType.ABUGIDA, "LTR", False, "inherent",
        "Tibetan", ("Brahmi",),
    ),
    "Ethiopic": ScriptFeatures(
        "Ethiopic", ScriptType.ABUGIDA, "LTR", False, "inherent",
        "Ethiopic", ("South Arabian",),
    ),
    "Hangul": ScriptFeatures(
        "Hangul", ScriptType.FEATURAL, "LTR", False, "full",
        "Hangul", (),
    ),
    "Hanzi": ScriptFeatures(
        "Hanzi", ScriptType.LOGOGRAPHIC, "LTR", False, "none",
        "CJK Unified", (),
    ),
    "Kana": ScriptFeatures(
        "Kana", ScriptType.SYLLABARY, "LTR", False, "full",
        "Hiragana", (),
    ),
    "Cherokee": ScriptFeatures(
        "Cherokee", ScriptType.SYLLABARY, "LTR", False, "full",
        "Cherokee", (),
    ),
    "IPA-reconstruction": ScriptFeatures(
        "IPA-reconstruction", ScriptType.RECONSTRUCTION, "LTR", False, "full",
        "IPA Extensions", (),
    ),
}


def _features_dict(f: ScriptFeatures) -> dict:
    return {
        "name": f.name,
        "type": f.script_type.value,
        "directionality": f.directionality,
        "has_case": f.has_case,
        "vowel_marking": f.vowel_marking,
        "unicode_block": f.unicode_block,
        "ancestor_scripts": list(f.ancestor_scripts),
    }


def script_distance(a: ScriptFeatures, b: ScriptFeatures) -> float:
    """Deprecated: use ``linguatag.script_distance``."""
    warnings.warn(
        "orthography2ipa.script_distance.script_distance is deprecated; "
        "use linguatag.script_distance",
        DeprecationWarning, stacklevel=2,
    )
    return linguatag.script_distance(_features_dict(a), _features_dict(b))


def script_distance_by_name(a: str, b: str) -> float:
    """Deprecated: use ``linguatag.script_distance_by_name``.

    Raises KeyError for a name that linguatag does not hold.
    """
    warnings.warn(
        "orthography2ipa.script_distance.script_distance_by_name is deprecated; "
        "use linguatag.script_distance_by_name",
        DeprecationWarning, stacklevel=2,
    )
    return linguatag.script_distance_by_name(a, b)
