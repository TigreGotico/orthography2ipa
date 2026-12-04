"""Grapheme tables that the IR compiler and the legacy tokenizer share."""
from __future__ import annotations

import unicodedata
from typing import Dict, Tuple

from orthography2ipa.types import GraphemePosition, LanguageSpec


def normalise(text: str, fold_diacritics) -> str:
    """*text* in NFC, with the spec's segment-less diacritics removed."""
    text = unicodedata.normalize("NFC", text)
    if fold_diacritics:
        decomposed = unicodedata.normalize("NFD", text)
        stripped = "".join(c for c in decomposed if c not in fold_diacritics)
        text = unicodedata.normalize("NFC", stripped)
    return text


def grapheme_tables(spec: LanguageSpec) -> Tuple[Dict[str, Tuple[str, ...]], Dict[str, Tuple[float, ...]]]:
    """The IPA table and the sparse weight table, keyed by lowercase NFC grapheme."""
    fold = frozenset(spec.fold_diacritics)

    def keyed(table: Dict[str, Tuple]) -> Dict[str, Tuple]:
        # A key already in normal form wins over a twin that normalises to it.
        out = {k.lower(): v for k, v in table.items()
               if normalise(k.lower(), fold) == k.lower()}
        for k, v in table.items():
            out.setdefault(normalise(k.lower(), fold), v)
        return out

    ipa = keyed({k: tuple(v) for k, v in spec.graphemes.items()})
    weights = keyed({k: tuple(w) for k, w in (spec.grapheme_weights or {}).items()})
    # Keys that exist only as positional overrides still need an IPA value:
    # the DEFAULT position, else the first declared one.
    for grapheme, pos_map in (spec.positional_graphemes or {}).items():
        key = normalise(grapheme.lower(), fold)
        if key in ipa or not pos_map:
            continue
        candidates = pos_map.get(GraphemePosition.DEFAULT)
        if candidates is None:
            candidates = next(iter(pos_map.values()))
        ipa[key] = tuple(candidates)
    return ipa, weights
