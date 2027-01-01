"""The configuration one engine runs with, named by the caller.

The transcription is a function of the spec, the input and the caller's explicit
configuration. A :class:`Pipeline` holds that configuration. The caller builds it
and passes it to one engine, so two engines in one process can run different
pipelines side by side, and an engine that gets no pipeline does not see them::

    from orthography2ipa import G2P, Pipeline, load_lexicon

    engine = G2P("en-GB", pipeline=Pipeline(lexicon=load_lexicon("/data/en-GB.tsv")))
"""
from __future__ import annotations

import unicodedata
from dataclasses import dataclass, replace
from itertools import zip_longest
from typing import Callable, List, Mapping, Optional, Tuple

from orthography2ipa.markup import Chunk
from orthography2ipa.plugins import SandhiPlugin
from orthography2ipa.rescorer import LatticeRescorer
from orthography2ipa.syllabifier_plugin import SyllabifierPlugin

__all__ = ["Pipeline"]


@dataclass(frozen=True)
class Pipeline:
    """What one :class:`~orthography2ipa.g2p.G2P` engine uses in place of the defaults.

    Fields: ``lexicon`` (``{word: ipa}``, lowercase NFC keys; ``None`` leaves the
    choice to the deprecated process-wide API), ``syllabifier``, ``expand``,
    ``mark``, ``rescore``, ``sandhi`` and ``fragments`` (plugin fragments, parts
    as in ``docs/ir/o2i-ir-v1.md`` section 3.5). Precedence for a word:
    ``lexicon``, fragment words, ``spec.word_exceptions``, rules. For a word of
    ``cliticless_words`` the spec comes first. Contract of each stage: ``docs/guide/getting_started.md`` and ``docs/engine/plugins.md``.

    A pipeline makes no promise to be hashable: a dict lexicon is not, and a
    callable compares by identity. Key a cache on what builds the pipeline.
    """

    lexicon: Optional[Mapping[str, str]] = None
    syllabifier: Optional[SyllabifierPlugin] = None
    expand: Optional[Callable[[str], str]] = None
    mark: Optional[Callable[[str], str]] = None
    rescore: Tuple[LatticeRescorer, ...] = ()
    sandhi: Optional[SandhiPlugin] = None
    fragments: Tuple[dict, ...] = ()


def _letters(text: str) -> str:
    """*text* in NFD, without its combining marks."""
    return "".join(ch for ch in unicodedata.normalize("NFD", text)
                   if unicodedata.category(ch) != "Mn")


def _check_mark(before: str, after: str) -> None:
    """Raise :class:`ValueError` unless *after* holds the words of *before*."""
    if _letters(before) == _letters(after):
        return
    was, got = next(
        ((old, new) for old, new
         in zip_longest(before.split(), after.split(), fillvalue="")
         if _letters(old) != _letters(new)),
        (before, after))
    raise ValueError(
        f"the mark stage changed {was!r} to {got!r}. A mark stage keeps the "
        f"words: removing its marks must give the input back")


def _cut_marked(marked: str, chunks: List[Chunk]) -> List[Chunk]:
    """Put *marked*, the marked text of *chunks* joined, back into *chunks*.

    A cut counts letters, and it takes the combining marks that follow them. A
    forced chunk keeps its text, so a mark on a forced word goes.
    """
    out: List[Chunk] = []
    pos = 0
    for chunk in chunks:
        start = pos
        remaining = len(_letters(chunk.text))
        while pos < len(marked) and (remaining > 0 or not _letters(marked[pos])):
            remaining -= len(_letters(marked[pos]))
            pos += 1
        out.append(chunk if chunk.is_forced
                   else replace(chunk, text=marked[start:pos]))
    return out
