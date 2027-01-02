"""The sandhi contract.

The transcription is a function of the spec, the input and the caller's explicit
configuration, never of what is installed. A caller passes each step to one engine
in a :class:`~orthography2ipa.pipeline.Pipeline`, and another engine in the
process does not see it. :class:`SandhiPlugin` is the contract for
``Pipeline(sandhi=...)``: it gets the IPA, the spelling and the pause flag of each
word, and returns one IPA string per word.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List, Sequence

__all__ = ["SandhiPlugin"]


class SandhiPlugin(ABC):
    """What happens between words.

    Some of the most audible phonology is not a property of a word at all, but of
    a word *next to another word*, and no word-level engine can see it: a final
    /n/ that assimilates to the next onset (Arabic مِنْ رَبِّهِمْ is *mir
    rabbihim*), a case ending that a pause removes, a French liaison, an elided
    article vowel.

    The spec's own ``sandhi_rules`` cover the regular cases. This is for the ones
    that need code — arbtok's cross-word layer is the worked example, and it
    currently lives downstream where this library cannot see it.
    """

    @abstractmethod
    def apply(
        self,
        words: Sequence[str],
        surfaces: Sequence[str],
        pausal: Sequence[bool],
        lang: str,
    ) -> List[str]:
        """Rewrite the IPA of each word, given its neighbours.

        *words* is each word's IPA. *surfaces* is each word's spelling, aligned with *words*:
        whether a word ends in a case ending is a fact about the page, and the last IPA
        characters confuse an ending with a stem (the ``-in`` of قَاضٍ is an ending, and that
        of مُؤْمِن is the word). *pausal* says whether each word stands before a pause. It is
        given and not inferred, because the engine strips punctuation during word splitting
        and a pause removes a case ending. *lang* is the resolved code.

        The IPA may carry a stress mark (``ˈmin`` is still *min*), because stress is placed
        per word before this runs. Returns a list of the same length: a plugin that returns
        another length has rewritten the sentence and not its sandhi.
        """

    @property
    def language_codes(self) -> List[str]:
        """BCP-47 codes this plugin speaks for. The engine does not read them."""
        return []
