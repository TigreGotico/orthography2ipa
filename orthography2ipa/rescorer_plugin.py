"""Lattice plugins: an external tool contributing phonology to one language.

A rescorer changes what the engine says, so its contract differs from the
syllabifier check, which requires no change. A rescorer plugin may change the
transcription, but it must:

1. speak only for the language codes it claims,
2. emit no symbol outside the spec's inventory (:mod:`orthography2ipa.inventory`),
   because a TTS front end builds its embeddings from that inventory, and
3. be deterministic.

:func:`~orthography2ipa.conformance.assert_rescorer_conforms` checks the three.
A plugin that needs a new symbol states it in the spec. The mechanism is
deprecated: a caller passes rescorers in ``Pipeline(rescore=...)``. See
``docs/engine/architecture.md`` (Pluggable steps).
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List, Sequence

from orthography2ipa.lexicon import _warn_deprecated
from orthography2ipa.rescorer import LatticeRescorer

__all__ = ["RescorerPlugin"]


class RescorerPlugin(ABC):
    """Deprecated: contributes lattice rescorers — phonology — for one or more languages.

    A subclass warns when it is defined. Pass the rescorers in
    ``Pipeline(rescore=...)``.
    """

    def __init_subclass__(cls, **kwargs) -> None:
        super().__init_subclass__(**kwargs)
        # The frames are this method, ABCMeta.__new__ and the class statement.
        _warn_deprecated("RescorerPlugin", "Pipeline(rescore=...)", stacklevel=4)

    @abstractmethod
    def rescorers(self, lang: str) -> Sequence[LatticeRescorer]:
        """The rescorers this plugin contributes for *lang*, in application order.

        Called only for a code in :attr:`language_codes`. Return an empty sequence
        to contribute nothing for a particular variety.
        """

    @property
    @abstractmethod
    def language_codes(self) -> List[str]:
        """BCP-47 codes this plugin speaks for, and only these."""

    @property
    def priority(self) -> int:
        """Order among plugins claiming the same code. Higher runs later, so a
        higher-priority plugin sees the lower one's work — realization is a
        cascade, not a competition, and the last word wins."""
        return 50
