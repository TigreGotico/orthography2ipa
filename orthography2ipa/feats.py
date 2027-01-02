"""
adapted from: https://github.com/lingz/pyphone - MIT License

Distinctive-feature matrix for IPA phones used by PyPhone: a hybrid SPE/IPA
system for segment distance. Each phone maps to a vector of ``NUM_FEATURES``
features, boolean where defined and ``None`` where a feature is not defined for
the phone. The features and their groups are listed in ``docs/guide/distance.md``.
"""
import functools
import unicodedata
from typing import Dict, List, Optional, Union

import numpy as np

FEATURE_NAMES = (
    "syllabic", "sonorant", "consonantal", "continuant", "delayed_release", "lateral",
    "nasal", "strident", "voice", "spread_glottis", "constricted_glottis", "anterior",
    "coronal", "distributed", "labial", "high", "low", "back", "round", "tense", "long",
    "click", "nasal_vowel",
)
NUM_FEATURES = len(FEATURE_NAMES)

# ---------------------------------------------------------------------------
# phone_features:
#   A mapping of IPA phones to a NUM_FEATURES-element feature vector.
#
# Notes:
# - Values are manually derived from articulatory definitions in IPA
#   and standard distinctive-feature systems.
# - `None` indicates the feature is not defined for the phone's class.
# - Used internally for computing similarity/distance between phones.
# ---------------------------------------------------------------------------

phone_features: Dict[str, List[Optional[bool]]] = {
    # Example (one phone explained as template):
    #
    # "c": [
    #   False,  # 0 syllabic — stops are not syllabic
    #   False,  # 1 sonorant — stops are not sonorant
    #   True,   # 2 consonantal — major-class consonant
    #   False,  # 3 continuant — plosive stops are non-continuant
    #   False,  # 4 delayed_release — not an affricate
    #   False,  # 5 lateral — not lateral
    #   False,  # 6 nasal — not nasal
    #   None,   # 7 strident — stridency undefined for non-fricative stops
    #   False,  # 8 voice — voiceless
    #   False,  # 9 spread_glottis — not aspirated
    #   False,  # 10 constricted_glottis — no ejective/creaky state
    #   False,  # 11 anterior — velars not coronal/anterior
    #   False,  # 12 coronal — velars are dorsal, not coronal
    #   None,   # 13 distributed — irrelevant for dorsals
    #   False,  # 14 labial — not labial
    #   True,   # 15 high — dorsal place implies [+high] in SPE terms
    #   False,  # 16 low — not low
    #   False,  # 17 back — front velar [c] is [-back]
    #   False,  # 18 round — not rounded
    #   None,   # 19 tense — undefined for consonants
    #   False,  # 20 long — not lengthened
    # ],
    #
    # All other entries follow the same feature-index ordering.
    # -----------------------------------------------------------------------
    # Feature indices 0-20: original 21 features
    # Feature index 21: click (True for click consonants)
    # Feature index 22: nasal_vowel (True for nasalized vowels)
    #
    # All existing phones get False for indices 21 and 22.
    # -----------------------------------------------------------------------
    # Plosives / stops
    "c": [False, False, True, False, False, False, False, None, False, False, False, False, False, None, False, True,
          False, False, False, None, False, False, False],
    "ɡ": [False, False, True, False, False, False, False, None, True, False, False, False, False, None, False, True,
          False, True, False, None, False, False, False],
    "k": [False, False, True, False, False, False, False, None, False, False, False, False, False, None, False, True,
          False, True, False, None, False, False, False],
    "q": [False, False, True, False, False, False, False, None, False, False, False, False, False, None, False, False,
          False, True, False, None, False, False, False],
    "ɖ": [False, False, True, False, False, False, False, None, True, False, False, False, True, False, False, False,
          False, False, False, None, False, False, False],
    "ɟ": [False, False, True, False, False, False, False, None, True, False, False, False, False, None, False, True,
          False, False, False, None, False, False, False],
    "ɠ": [False, False, True, False, False, False, False, None, True, False, True, False, False, None, False, True,
          False, True, False, None, False, False, False],
    "ɢ": [False, False, True, False, False, False, False, None, True, False, False, False, False, None, False, False,
          False, True, False, None, False, False, False],
    "ʄ": [False, False, True, False, False, False, False, None, True, False, True, False, False, None, False, True,
          False, False, False, None, False, False, False],
    "ʈ": [False, False, True, False, False, False, False, False, False, False, False, False, True, False, False, False,
          False, False, False, None, False, False, False],
    "ʛ": [False, False, True, False, False, False, False, None, True, False, True, False, False, None, False, False,
          False, True, False, None, False, False, False],
    "b": [False, False, True, False, False, False, False, None, True, False, False, True, False, None, True, False,
          False, False, False, None, False, False, False],
    "d": [False, False, True, False, False, False, False, False, True, False, False, True, True, False, False, False,
          False, False, False, None, False, False, False],
    "p": [False, False, True, False, False, False, False, None, False, False, False, True, False, None, True, False,
          False, False, False, None, False, False, False],
    "t": [False, False, True, False, False, False, False, False, False, False, False, True, True, False, False, False,
          False, False, False, None, False, False, False],
    "ɓ": [False, False, True, False, False, False, False, None, True, False, True, True, False, None, True, False,
          False, False, False, None, False, False, False],
    "ɗ": [False, False, True, False, False, False, False, False, True, False, True, True, True, False, False, False,
          False, False, False, None, False, False, False],
    # Fricatives
    "x": [False, False, True, True, False, False, False, None, False, False, False, False, False, None, False, True,
          False, True, False, None, False, False, False],
    "ç": [False, False, True, True, False, False, False, None, False, False, False, False, False, None, False, True,
          False, False, False, None, False, False, False],
    "ħ": [False, False, True, True, False, False, False, None, False, False, False, False, False, None, False, False,
          True, True, False, None, False, False, False],
    "ɣ": [False, False, True, True, False, False, False, None, True, False, False, False, False, None, False, True,
          False, True, False, None, False, False, False],
    "ʁ": [False, False, True, True, False, False, False, None, True, False, False, False, False, None, False, False,
          False, True, False, None, False, False, False],
    "ʂ": [False, False, True, True, False, False, False, True, False, False, False, False, True, False, False, False,
          False, False, False, None, False, False, False],
    "ʃ": [False, False, True, True, False, False, False, True, False, False, False, False, True, True, False, False,
          False, False, False, None, False, False, False],
    "ʐ": [False, False, True, True, False, False, False, True, True, False, False, False, True, False, False, False,
          False, False, False, None, False, False, False],
    "ʒ": [False, False, True, True, False, False, False, True, True, False, False, False, True, True, False, False,
          False, False, False, None, False, False, False],
    "ʕ": [False, False, True, True, False, False, False, None, True, False, False, False, False, None, False, False,
          True, True, False, None, False, False, False],
    "ʝ": [False, False, True, True, False, False, False, None, True, False, False, False, False, None, False, True,
          False, False, False, None, False, False, False],
    "χ": [False, False, True, True, False, False, False, None, False, False, False, False, False, None, False, False,
          False, True, False, None, False, False, False],
    "f": [False, False, True, True, False, False, False, None, False, False, False, True, False, None, True, False,
          False, False, False, None, False, False, False],
    "s": [False, False, True, True, False, False, False, True, False, False, False, True, True, False, False, False,
          False, False, False, None, False, False, False],
    "v": [False, False, True, True, False, False, False, None, True, False, False, True, False, None, True, False,
          False, False, False, None, False, False, False],
    "z": [False, False, True, True, False, False, False, True, True, False, False, True, True, False, False, False,
          False, False, False, None, False, False, False],
    "ð": [False, False, True, True, False, False, False, False, True, False, False, True, True, True, False, False,
          False, False, False, None, False, False, False],
    "ɸ": [False, False, True, True, False, False, False, None, False, False, False, True, False, None, True, False,
          False, False, False, None, False, False, False],
    "β": [False, False, True, True, False, False, False, None, True, False, False, True, False, None, True, False,
          False, False, False, None, False, False, False],
    "θ": [False, False, True, True, False, False, False, False, False, False, False, True, True, True, False, False,
          False, False, False, None, False, False, False],
    "ɧ": [False, False, True, True, True, False, False, None, False, False, False, False, True, True, False, True,
          False, None, False, None, False, False, False],
    "ɕ": [False, False, True, True, True, False, False, True, False, False, False, True, True, True, False, True, False,
          False, False, None, False, False, False],
    "ɬ": [False, False, True, True, True, True, False, False, False, False, False, True, True, False, False, None, None,
          None, False, None, False, False, False],
    "ɮ": [False, False, True, True, True, True, False, False, True, False, False, True, True, False, False, None, None,
          None, False, None, False, False, False],
    "ʑ": [False, False, True, True, True, False, False, True, True, False, False, True, True, True, False, True, False,
          False, False, None, False, False, False],
    # Nasals
    "ɱ": [False, True, True, False, None, False, True, None, True, False, False, True, False, None, True, None, None,
          None, False, None, False, False, False],
    "ʔ": [False, True, False, False, False, False, False, None, False, False, True, False, False, None, False, False,
          False, False, False, None, False, False, False],
    "ŋ": [False, True, True, False, False, False, True, None, True, False, False, False, False, None, False, True,
          False, True, False, None, False, False, False],
    "ɳ": [False, True, True, False, False, False, True, False, True, False, False, False, True, None, False, False,
          False, False, False, None, False, False, False],
    "ɴ": [False, True, True, False, False, False, True, None, True, False, False, False, False, None, False, False,
          False, True, False, None, False, False, False],
    "m": [False, True, True, False, False, False, True, None, True, False, False, True, False, None, True, False, False,
          False, False, None, False, False, False],
    "n": [False, True, True, False, False, False, True, False, True, False, False, True, True, False, False, False,
          False, False, False, None, False, False, False],
    "ɲ": [False, True, True, False, False, False, True, False, True, False, False, True, False, None, False, True,
          False, False, False, None, False, False, False],
    # Approximants / glides
    "ɥ": [False, True, False, True, None, False, False, None, True, False, False, None, False, None, True, True, False,
          False, True, True, False, False, False],
    "ɰ": [False, True, False, True, None, False, False, None, True, False, False, None, False, None, False, True, False,
          None, False, True, False, False, False],
    "ʋ": [False, True, False, True, None, False, False, None, True, False, False, True, False, None, True, None, None,
          None, False, None, False, False, False],
    "ʀ": [False, True, True, True, None, False, False, None, True, False, False, None, False, None, False, False, False,
          True, False, None, False, False, False],
    "ʙ": [False, True, True, True, None, False, False, None, True, False, False, True, False, None, True, None, None,
          None, False, None, False, False, False],
    "ʟ": [False, True, True, True, None, True, False, None, True, False, False, None, False, None, False, True, False,
          None, False, None, False, False, False],
    "ɭ": [False, True, True, True, None, True, False, False, True, False, False, False, True, False, False, None, None,
          None, False, None, False, False, False],
    "ɽ": [False, True, True, True, None, False, False, False, True, False, False, False, True, False, False, None, None,
          None, False, None, False, False, False],
    "ʎ": [False, True, True, True, None, True, False, None, True, False, False, False, True, True, False, True, False,
          False, False, None, False, False, False],
    "r": [False, True, True, True, None, False, False, False, True, False, False, True, True, False, False, None, None,
          None, False, None, False, False, False],
    "ɫ": [False, True, True, True, None, True, False, False, True, False, False, True, True, False, False, False, False,
          True, False, None, False, False, False],
    "ɺ": [False, True, True, True, None, True, False, False, True, False, False, True, True, False, False, None, None,
          None, False, None, False, False, False],
    "ɾ": [False, True, True, True, None, False, False, False, True, False, False, True, True, False, False, None, None,
          None, False, None, False, False, False],
    "ʍ": [False, True, False, True, False, False, False, None, False, False, False, False, False, None, True, True,
          False, True, True, None, False, False, False],
    "h": [False, True, True, True, False, False, False, False, False, False, False, False, False, None, False, False,
          False, False, False, None, False, False, False],
    "j": [False, True, False, True, False, False, False, None, True, False, False, False, False, None, False, True,
          False, False, False, None, False, False, False],
    "w": [False, True, False, True, False, False, False, None, True, False, False, False, False, None, True, True,
          False, True, True, None, False, False, False],
    "ɹ": [False, True, False, True, False, False, False, False, True, False, False, False, True, False, False, True,
          False, True, True, None, False, False, False],
    "ɻ": [False, True, False, True, False, False, False, False, True, False, False, False, True, False, False, False,
          False, False, False, None, False, False, False],
    "l": [False, True, True, True, False, True, False, False, True, False, False, True, True, False, False, False,
          False, False, False, None, False, False, False],
    "ɦ": [False, True, True, True, False, False, False, None, True, False, False, False, False, None, False, False,
          False, False, False, None, False, False, False],
    # Vowels (oral)
    "ɑ": [True, True, False, True, None, False, False, None, True, False, False, False, False, False, False, False,
          True, True, False, True, False, False, False],
    "ɘ": [True, True, False, True, None, False, False, None, True, False, False, False, False, False, False, False,
          False, False, False, True, False, False, False],
    "ɞ": [True, True, False, True, None, False, False, None, True, False, False, False, False, False, True, False,
          False, False, True, False, False, False, False],
    "ɤ": [True, True, False, True, None, False, False, None, True, False, False, False, False, False, False, False,
          False, True, False, True, False, False, False],
    "ɵ": [True, True, False, True, None, False, False, None, True, False, False, False, False, False, True, False,
          False, False, True, True, False, False, False],
    "ʉ": [True, True, False, True, None, False, False, None, True, False, False, False, False, False, True, True, False,
          False, True, True, False, False, False],
    "a": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          True, True, False, True, False, False, False],
    "e": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          False, False, False, True, False, False, False],
    "i": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, True,
          False, False, False, True, False, False, False],
    "o": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          False, True, True, True, False, False, False],
    "u": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, True, True,
          False, True, True, True, False, False, False],
    "y": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, True, True,
          False, False, True, True, False, False, False],
    "æ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          True, False, False, True, False, False, False],
    "ø": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          False, False, True, True, False, False, False],
    "œ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          False, False, True, False, False, False, False],
    "ɒ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          True, True, True, True, False, False, False],
    "ɔ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          False, True, True, False, False, False, False],
    "ə": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          False, True, False, False, False, False, False],
    "ɜ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          False, True, False, True, False, False, False],
    "ɛ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          False, False, False, False, False, False, False],
    "ɨ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, True,
          False, True, False, True, False, False, False],
    "ɪ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, True,
          False, False, False, False, False, False, False],
    "ɯ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, True,
          False, True, False, False, False, False, False],
    "ɶ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          True, False, True, True, False, False, False],
    "ʊ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, True,
          False, True, True, False, False, False, False],
    "ɐ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          False, True, False, True, False, False, False],
    "ʌ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, False,
          False, True, False, True, False, False, False],
    "ʏ": [True, True, False, True, False, False, False, None, True, False, False, False, False, False, False, True,
          False, False, True, False, False, False, False],
    # ─── Click consonants ───────────────────────────────────────────────
    # Clicks: non-syllabic, non-sonorant, consonantal, non-continuant stops
    # with click=True (idx 21). Place varies by click type.
    "ǀ": [False, False, True, False, False, False, False, None, False, False, False, True, True, True, False, False,
           False, False, False, None, False, True, False],   # dental click
    "ǁ": [False, False, True, False, False, True, False, None, False, False, False, True, True, False, False, False,
           False, False, False, None, False, True, False],   # lateral click
    "ǂ": [False, False, True, False, False, False, False, None, False, False, False, False, True, True, False, True,
           False, False, False, None, False, True, False],   # palatal click
    "ǃ": [False, False, True, False, False, False, False, None, False, False, False, True, True, False, False, False,
           False, False, False, None, False, True, False],   # alveolar click
    "ʘ": [False, False, True, False, False, False, False, None, False, False, False, True, False, None, True, False,
           False, False, False, None, False, True, False],   # bilabial click
    # ─── Ejective stops ─────────────────────────────────────────────────
    # Ejectives: voiceless, constricted_glottis=True
    "pʼ": [False, False, True, False, False, False, False, None, False, False, True, True, False, None, True, False,
            False, False, False, None, False, False, False],
    "tʼ": [False, False, True, False, False, False, False, False, False, False, True, True, True, False, False, False,
            False, False, False, None, False, False, False],
    "kʼ": [False, False, True, False, False, False, False, None, False, False, True, False, False, None, False, True,
            False, True, False, None, False, False, False],
    "qʼ": [False, False, True, False, False, False, False, None, False, False, True, False, False, None, False, False,
            False, True, False, None, False, False, False],
    "tsʼ": [False, False, True, False, True, False, False, True, False, False, True, True, True, False, False, False,
             False, False, False, None, False, False, False],
    "tʃʼ": [False, False, True, False, True, False, False, True, False, False, True, False, True, True, False, False,
             False, False, False, None, False, False, False],
    # ─── Prenasalized stops ─────────────────────────────────────────────
    "ᵐb": [False, False, True, False, False, False, True, None, True, False, False, True, False, None, True, False,
            False, False, False, None, False, False, False],
    "ⁿd": [False, False, True, False, False, False, True, False, True, False, False, True, True, False, False, False,
            False, False, False, None, False, False, False],
    "ᵑɡ": [False, False, True, False, False, False, True, None, True, False, False, False, False, None, False, True,
            False, True, False, None, False, False, False],
    # ─── Nasalized vowels ───────────────────────────────────────────────
    # Nasalized vowels: same as oral counterpart but nasal=True, nasal_vowel=True (idx 22)
    "ã": [True, True, False, True, False, False, True, None, True, False, False, False, False, False, False, False,
          True, True, False, True, False, False, True],
    "ẽ": [True, True, False, True, False, False, True, None, True, False, False, False, False, False, False, False,
          False, False, False, True, False, False, True],
    "ĩ": [True, True, False, True, False, False, True, None, True, False, False, False, False, False, False, True,
          False, False, False, True, False, False, True],
    "õ": [True, True, False, True, False, False, True, None, True, False, False, False, False, False, False, False,
          False, True, True, True, False, False, True],
    "ũ": [True, True, False, True, False, False, True, None, True, False, False, False, False, False, True, True,
          False, True, True, True, False, False, True],
}

# ---------------------------------------------------------------------------
# vowel_features / consonant_features:
#   Feature index sets used when computing similarity metrics.
#   They define which features contribute to vowel or consonant distance.
# ---------------------------------------------------------------------------

vowel_features = {
    0,  # syllabic
    1,  # sonorant
    3,  # continuant
    8,  # voice
    14,  # labial (relevant for rounding/labiality in vowels)
    15,  # high
    16,  # low
    17,  # back
    18,  # round
    19,  # tense
    20,  # long
    22,  # nasal_vowel
}

consonant_features = {
    1, 2, 3, 4, 5, 6, 7, 8, 10,
    11, 12, 13, 14, 15, 16, 17, 18, 19,
    21,  # click
}

# ---------------------------------------------------------------------------
# modifiers:
#   IPA diacritics that flip or assign features.
#   Each dictionary maps a feature index to the updated boolean value.
# ---------------------------------------------------------------------------

modifiers = {
    "ː": {20: True},  # length mark: [+long]

    "̻": {13: True},  # laminal articulation: [+distributed]

    "̺": {13: False},  # apical articulation: [-distributed]

    "ˤ": {  # pharyngealization: typically [+back, +low]
        16: True,
        17: True,
    },

    "˞": {  # rhoticization
        11: False,  # rhotics are non-anterior
        15: True,  # raised/tighter tongue position
        18: True,  # lip rounding (common in approximant rhotics)
    },

    "̃": {  # nasalization: [+nasal, +nasal_vowel]
        6: True,
        22: True,
    },

    "̥": {  # voicelessness: [-voice]
        8: False,
    },

    "ʲ": {  # palatalization: [+high, -back]
        15: True,
        17: False,
    },

    "ʷ": {  # labialization: [+labial, +round]
        14: True,
        18: True,
    },

    "ⁿ": {  # prenasalization: [+nasal]
        6: True,
    },

    "ʼ": {  # ejective: [+constricted_glottis]
        10: True,
    },

    "\u0329": {0: True},   # syllabic
    "\u030d": {0: True},   # syllabic (vertical line above)
    "ˠ": {17: True},        # velarised: [+back]
}

# Tone is suprasegmental: a tone mark adds no feature and costs nothing.
_TONE_MARKS = (
    # grave, acute, circumflex, macron, double acute, caron, double grave
    "\u0300\u0301\u0302\u0304\u030b\u030c\u030f"
    # macron-acute, grave-macron, macron-grave, acute-macron, grave-acute-grave
    "\u1dc4\u1dc5\u1dc6\u1dc7\u1dc8"
    # tone letters, raised and lowered tone marks
    "\u02e5\u02e6\u02e7\u02e8\u02e9\ua71b\ua71c"
)

# Marks that the binary table cannot express as a feature value: vowel
# quality, tongue root, rounding degree, length degree and phonation. Each
# mark that one phone has and the other lacks costs one feature at the
# uniform weight. A feature value could cost nothing on a base that has it.
_FLIP_MARKS = (
    # lowered, raised, advanced, retracted, less and more rounded,
    # centralised, mid-centralised, extra-short, half-long
    "\u031e\u031d\u031f\u0320\u031c\u0339\u0308\u033d\u0306\u02d1"
    # advanced and retracted tongue root, breathy, creaky, glottalised
    "\u0318\u0319\u0324\u0330\u02c0"
)
modifiers.update({mark: {} for mark in _TONE_MARKS + _FLIP_MARKS})

# ---------------------------------------------------------------------------
# Weights used for feature-distance scoring.
# feature_weights[i] gives the weight of feature index i.
#
# Values are hand-tuned. Higher weights correspond to major-class features.
# ---------------------------------------------------------------------------

feature_weights = [
    0.13793103448275862,  # 0 syllabic          (major class)
    0.13793103448275862,  # 1 sonorant          (major class)
    0.13793103448275862,  # 2 consonantal       (major class)
    0.06896551724137931,  # 3 continuant
    0.03448275862068965,  # 4 delayed release
    0.03448275862068965,  # 5 lateral
    0.03448275862068965,  # 6 nasal
    0.01724137931034483,  # 7 strident
    0.01724137931034483,  # 8 voice
    0.01724137931034483,  # 9 spread_glottis
    0.01724137931034483,  # 10 constricted_glottis
    0.03448275862068965,  # 11 anterior
    0.03448275862068965,  # 12 coronal
    0.01724137931034483,  # 13 distributed
    0.03448275862068965,  # 14 labial
    0.03448275862068965,  # 15 high
    0.03448275862068965,  # 16 low
    0.03448275862068965,  # 17 back
    0.03448275862068965,  # 18 round
    0.03448275862068965,  # 19 tense
    0.01724137931034483,  # 20 long
    0.01724137931034483,  # 21 click
    0.01724137931034483,  # 22 nasal_vowel
]

total_vowel_weight = sum(feature_weights[i] for i in vowel_features)
total_consonant_weight = sum(feature_weights[i] for i in consonant_features)

standard_weights = [1 / NUM_FEATURES] * NUM_FEATURES
zero_weights = [0] * NUM_FEATURES

# Cache for feature vectors of composite phones.
# Composite phones (like "ɜ˞") require merging multiple feature sets.
# Since merging costs time, we store results after first computation.
_phone_memory = {}

# Normalization table for irregular or ambiguous IPA symbols.
# When a phone appears in this map, it should be replaced with the canonical form.
_bad_phones = {
    "ɝ": "ɜ˞",
}

# The apical mark costs this much on top of the features, because plain ⟨s z⟩
# are [-distributed] already and the mark would otherwise cost nothing.
_APICAL_MARK = "\u033a"
_APICAL_COST = 1.0 / 16.0

_NOT_A_RELEASE = "hɦħʕ"


def _is_affricate(stop: str, fricative: str) -> bool:
    """True if the two letters are a stop and a fricative of the same voicing
    and major place (labial, coronal or dorsal)."""
    if stop not in phone_features or fricative not in phone_features:
        return False
    s, f = phone_features[stop], phone_features[fricative]
    # sonorant, consonantal, continuant, delayed release, click
    return (
        (s[1], s[2], s[3], s[4], s[21]) == (False, True, False, False, False)
        and (f[1], f[2], f[3]) == (False, True, True)
        and fricative not in _NOT_A_RELEASE
        and (s[8], s[12], s[14]) == (f[8], f[12], f[14])
    )


def vectorize_phones(phones: str) -> List[Union[bool, None]]:
    """
    Resolve a phone or phone-with-modifiers into its 23-feature vector.

    A phone is a single IPA symbol looked up directly, or a composite (``"ɜ˞"``) of base
    phones plus diacritic modifiers (:data:`modifiers`). The base vectors merge feature by
    feature: True dominates, then False over unknown, else ``None``. The modifiers then
    overwrite the feature indices they name, as a diacritic layers a secondary articulation
    onto a base sound. Composite results are memoised in :data:`_phone_memory`.
    """
    global _phone_memory

    # A tie bar only joins symbols.
    phones = phones and phones.replace("\u0361", "").replace("\u035c", "")
    if not phones:
        raise ValueError("Phone is empty or None.")

    # --- Step 1: normalize irregular phones ---
    if phones in _bad_phones:
        phones = _bad_phones[phones]

    # Fast path: a single symbol needs no merging.
    if len(phones) == 1 and phones in phone_features:
        return phone_features[phones]
    if phones in phone_features:
        return tuple(phone_features[phones])

    # A precomposed letter that has no table entry (á, ä, ṳ) splits into its
    # base and its combining marks. Table entries (ã, ç) stay whole.
    phones = "".join(
        c if c in phone_features or c in modifiers
        else unicodedata.normalize("NFD", c)
        for c in phones
    )
    if len(phones) == 1 or (
        all(c in modifiers for c in phones)
        and any(c in _TONE_MARKS + _FLIP_MARKS for c in phones)
    ):
        raise ValueError(f"Unrecognized phone '{phones}'")

    if phones in _phone_memory:
        return tuple(_phone_memory[phones])

    bases = [p for p in phones if p not in modifiers]
    if len(bases) == 2 and _is_affricate(*bases):
        # A stop with a fricative release: [-continuant, +delayed_release]
        # with the place and voicing of the fricative.
        vec = list(phone_features[bases[1]])
        vec[3], vec[4] = False, True
        for p in phones:
            for feature_idx, mod_val in modifiers.get(p, {}).items():
                vec[feature_idx] = mod_val
        _phone_memory[phones] = tuple(vec)
        return tuple(vec)

    try:
        vec = [None] * NUM_FEATURES
        new_modifiers = []

        # Merge the base phones' feature vectors, per feature index, with
        # True > False > None dominance (True wins outright; unknown never
        # overrides a definite value from another base phone).
        for f_idx in range(NUM_FEATURES):
            merged_val = None
            for p in phones:
                if p in modifiers:
                    new_modifiers.append(modifiers[p])
                    continue
                base_val = phone_features[p][f_idx]
                if base_val is True:
                    merged_val = True
                    break
                elif base_val is False:
                    merged_val = False
            vec[f_idx] = merged_val

        # Diacritics are secondary articulations layered on top: they
        # overwrite whichever feature indices they name, after the base
        # merge above, never the reverse.
        for mod in new_modifiers:
            for feature_idx, mod_val in mod.items():
                vec[feature_idx] = mod_val

        vec = tuple(vec)
        _phone_memory[phones] = vec
        return vec

    except KeyError as e:
        raise ValueError(f"Unrecognized phone '{e.args[0]}'")


_SYLLABICITY_MARKS = "\u0329\u030d"


def _is_vowel_phone(phone: str) -> bool:
    """
    Return True if the phone is a vowel, else False.

    Convention:
        The data model places the vowel/consonant flag in feature[0].
        A True at feature[0] means vowel.
    """
    try:
        return vectorize_phones(phone)[0]
    except (ValueError, KeyError, IndexError):
        return False


def _marks(phone: str) -> str:
    return unicodedata.normalize("NFD", phone)


def _is_vowel_class(phone: str) -> bool:
    """The class that decides which features compare: a syllabic mark does not
    turn a consonant into a vowel."""
    plain = "".join(c for c in phone if c not in _SYLLABICITY_MARKS)
    return _is_vowel_phone(plain or phone)


@functools.lru_cache(maxsize=1 << 16)
def _profile(phone: str):
    """What :func:`phonetic_distance` reads from one phone: its class, its
    feature vector as two bit sets (bit ``i`` of the first is set when feature
    ``i`` is True, of the second when it is False; ``None`` for a phone the
    table cannot resolve) and the count of each flip mark."""
    try:
        vec = vectorize_phones(phone)
        bits = (sum(1 << i for i, v in enumerate(vec) if v is True),
                sum(1 << i for i, v in enumerate(vec) if v is False))
    except (ValueError, KeyError, IndexError):
        bits = None
    marks = _marks(phone)
    return _is_vowel_class(phone), bits, tuple(marks.count(m) for m in _FLIP_MARKS)


@functools.lru_cache(maxsize=1 << 16)
def _mismatch_weight(vowel: bool, differ: int) -> float:
    """Sum of the weights of the class features whose bit is set in ``differ``."""
    indices = vowel_features if vowel else consonant_features
    return sum(feature_weights[idx] for idx in indices if differ >> idx & 1)


def phonetic_distance(phone_a: str, phone_b: str) -> float:
    """
    Weighted-feature distance between two IPA phones.

    A weighted Hamming distance over the feature subset of the phones' class (vowel or
    consonant), normalized by that subset's total weight. A space is a phone that matches
    only itself (0.0, else 1.0). A vowel against a consonant is always 1.0, because the two
    subsets are not commensurable. Consonants are compared over a larger feature set, and
    their raw mismatch sum is scaled ×2, so the range is ``[0, 1]`` for a vowel pair and
    ``[0, 2]`` for a consonant pair.
    """
    if phone_a == ' ' or phone_b == ' ':
        return 0.0 if phone_a == phone_b else 1.0

    vowel, bits_a, flips_a = _profile(phone_a)
    vowel_b, bits_b, flips_b = _profile(phone_b)
    if vowel != vowel_b:
        return 1.0
    if bits_a is None or bits_b is None:
        return 3.0

    # A feature differs when its True bit or its False bit differs.
    differ = (bits_a[0] ^ bits_b[0]) | (bits_a[1] ^ bits_b[1])
    diff_sum = _mismatch_weight(bool(vowel), differ)
    if flips_a != flips_b:
        for count_a, count_b in zip(flips_a, flips_b):
            diff_sum += standard_weights[0] * abs(count_a - count_b)
    if vowel:
        return diff_sum / total_vowel_weight
    if differ & 1:
        # A syllabic consonant differs from its plain base by one binary feature.
        diff_sum += standard_weights[0]
    apical = (_APICAL_MARK in phone_a) != (_APICAL_MARK in phone_b)
    return (diff_sum / total_consonant_weight) * 2.0 + _APICAL_COST * apical
