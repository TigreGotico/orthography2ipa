"""Measured reliability of a spec's grapheme-to-phoneme mappings.

``orthography2ipa/confidence/<code>.json`` holds, for one language, how often
a word that uses a mapping matched its gold transcription. A word's
reliability combines the counts of the mappings it uses.
``scripts/gen_confidence_tables.py`` writes the tables.
"""
import json
import math
from functools import lru_cache
from importlib import resources
from typing import Dict, List, Optional, Sequence, Tuple

#: Pseudo-count that pulls a rare mapping's rate toward the language rate.
SMOOTHING = 5
#: Bounds of a rate, so one mapping cannot decide a word alone.
FLOOR, CEILING = 0.02, 0.98

Counts = Tuple[int, int]  # words right, words seen


def _rate(counts: Sequence[int], prior: float) -> float:
    right, seen = counts
    return min(max((right + SMOOTHING * prior) / (seen + SMOOTHING), FLOOR), CEILING)


def _logit(p: float) -> float:
    return math.log(p / (1.0 - p))


def _read(name: str) -> Optional[dict]:
    path = resources.files("orthography2ipa") / "confidence" / f"{name}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


@lru_cache(maxsize=None)
def pooled() -> Dict[str, float]:
    """The rates over all languages: ``words`` and ``override``."""
    return {key: counts[0] / counts[1] for key, counts in _read("_pooled").items() if key != "source"}


@lru_cache(maxsize=None)
def table(code: str) -> Optional[dict]:
    """The table of *code*, or of the nearest shorter tag that has one
    (``pt-PT-x-porto`` reads ``pt-PT``)."""
    parts = code.split("-")
    while parts:
        if parts[-1] != "x":
            found = _read("-".join(parts))
            if found is not None:
                return found
        parts.pop()
    return None


def units(slots) -> List[str]:
    """The keys of a word's lattice *slots*: each mapping, and each pair of
    adjacent mappings with the word edges ``^`` and ``$``."""
    maps = [f"{s.grapheme}→{s.candidates[0].ipa if s.candidates else ''}" for s in slots]
    edged = ["^", *maps, "$"]
    return sorted(set(maps) | {f"{a} {b}" for a, b in zip(edged, edged[1:])})


def word_reliability(code: str, slots) -> float:
    """The estimated chance, in ``[0, 1]``, that the top reading of *slots*
    matches a gold transcription of *code*.

    The language rate, in log-odds, plus the shift of each unit the table
    holds. A language with no table gets the pooled rate of all languages.
    """
    found = table(code)
    if found is None:
        return pooled()["words"]
    prior = _rate(found["words"], pooled()["words"])
    base = _logit(prior)
    score = base
    for key in units(slots):
        counts = found["units"].get(key)
        if counts is not None:
            score += _logit(_rate(counts, prior)) - base
    return 1.0 / (1.0 + math.exp(-score))
