"""Per-spec candidate weights → probabilistic beam costs.

The shared home of two concerns for :mod:`orthography2ipa.phonetok` and
:mod:`orthography2ipa.g2p`: :func:`normalize_grapheme_value` collapses the plain
list and the weighted-object forms of a grapheme value into
``(ipa_list, weights_or_None)``, and :func:`candidate_base_costs` derives the
additive beam cost. Without weights the cost is the rank (0.0, 1.0, …). With
weights it is ``-log(p)``, where ``p`` is the weight over the entry's sum.

A malformed entry (length mismatch, a negative or non-numeric weight, a zero
sum) falls back to rank costs with a warning. A single zero weight is floored
to :data:`WEIGHT_FLOOR`, so its candidate stays reachable. See
``docs/engine/lattice.md``.
"""
from __future__ import annotations

import math
import warnings
from typing import Dict, List, Optional, Sequence, Tuple

__all__ = [
    "WEIGHT_FLOOR",
    "normalize_grapheme_value",
    "split_weighted_graphemes",
    "candidate_base_costs",
]

# Probability floor for a zero (or vanishing) weight so ``-log(p)`` stays
# finite. Chosen well below any plausible real candidate frequency.
WEIGHT_FLOOR: float = 1e-6


def normalize_grapheme_value(
    value: object,
) -> Tuple[List[str], Optional[List[float]]]:
    """Normalise one grapheme's JSON value to ``(ipa, weights_or_None)``.

    Accepts either the plain-list form ``["k", "s"]`` (→ ``weights`` is
    ``None``) or the weighted-object form
    ``{"ipa": ["k", "s"], "weights": [0.9, 0.1]}`` (→ ``weights`` is the
    list). The returned ``ipa`` is always a plain ``list[str]`` so the
    rest of the package can keep treating ``spec.graphemes`` values as
    plain lists.

    A ``None`` value (used by the inheritance layer to null a grapheme)
    is passed through unchanged as ``(None, None)`` so callers can honour
    the existing "explicitly nulled" semantics.
    """
    if value is None:
        return None, None  # type: ignore[return-value]
    if isinstance(value, dict):
        ipa = list(value.get("ipa", []))
        raw_weights = value.get("weights")
        weights = list(raw_weights) if raw_weights is not None else None
        return ipa, weights
    # Plain list (or any other sequence of strings) → no weights.
    return list(value), None  # type: ignore[arg-type]


def split_weighted_graphemes(
    raw_graphemes: Dict[str, object],
) -> Tuple[Dict[str, List[str]], Dict[str, List[float]]]:
    """Split a raw grapheme table into parallel ``(graphemes, weights)`` dicts.

    ``graphemes`` maps each key to its plain IPA list (the shape every
    existing consumer expects); ``weights`` contains an entry **only** for
    keys whose JSON used the weighted-object form, mapping the key to its
    weight list. Keys without weights are simply absent from ``weights``
    (equivalent to rank behaviour), keeping the weight table sparse.

    ``None`` grapheme values (inheritance nulls) are preserved in
    ``graphemes`` so downstream ``__post_init__`` filtering still works.
    """
    graphemes: Dict[str, List[str]] = {}
    weights: Dict[str, List[float]] = {}
    for key, value in raw_graphemes.items():
        ipa, w = normalize_grapheme_value(value)
        graphemes[key] = ipa
        if w is not None:
            weights[key] = w
    return graphemes, weights


def _valid_weights(weights: Optional[Sequence[float]], n: int) -> bool:
    """Return ``True`` when *weights* is a usable distribution for *n* candidates."""
    if not weights:
        return False
    if len(weights) != n:
        return False
    total = 0.0
    for w in weights:
        if not isinstance(w, (int, float)) or isinstance(w, bool):
            return False
        if w < 0:
            return False
        total += w
    return total > 0.0


def candidate_base_costs(
    ipa: Sequence[str],
    weights: Optional[Sequence[float]] = None,
    *,
    grapheme: str = "",
) -> List[float]:
    """Return the additive beam cost for each candidate in *ipa*.

    Without weights, or with malformed weights, the cost is the rank ``[0.0, 1.0, 2.0, …]``,
    so plain-list specs never change. With valid weights it is ``[-log(p_i), …]``, where
    ``p_i`` is the weight of candidate *i* over the weight sum, floored by
    :data:`WEIGHT_FLOOR` so that a zero weight stays finite. *grapheme* only makes a
    malformed-weights warning actionable.
    """
    n = len(ipa)
    if not _valid_weights(weights, n):
        if weights:
            warnings.warn(
                f"ignoring malformed weights for grapheme {grapheme!r}: "
                f"expected {n} non-negative weights summing to >0, "
                f"got {list(weights)!r}; falling back to rank ordering",
                stacklevel=2,
            )
        return [float(rank) for rank in range(n)]

    total = float(sum(weights))  # type: ignore[arg-type]
    costs: List[float] = []
    for w in weights:  # type: ignore[union-attr]
        p = max(w / total, WEIGHT_FLOOR)
        costs.append(-math.log(p))
    return costs
