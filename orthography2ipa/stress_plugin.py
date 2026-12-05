"""Stress plugins, and the rule that makes an output-changing plugin safe.

The transcription is a function of the spec and the input, never of the
environment. A package that decides where the stress falls would give one word
two answers (``coelho`` reads ˈkuɐʎu or ˈkoɐʎu). So a plugin that the caller
passes to an engine is declared at the call site. A plugin that changes the
transcription is named by the spec, and a spec that names a plugin that is not
installed raises an error, with no fallback to another answer.

``StressRules.source`` is ``"rules"`` by default. A spec that sets
``source: "plugin"`` states that its stress is not expressible as endings or
syllable weight (lexical stress, as in Russian, or stress that needs
morphology), and the engine then requires the plugin. The mechanism is
deprecated. See ``docs/specs/data_model.md`` and ``docs/engine/architecture.md``.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List, Optional, Sequence

from orthography2ipa.lexicon import _warn_deprecated

__all__ = ["StressPlugin"]


class StressPlugin(ABC):
    """Deprecated: decides which syllable carries primary stress, for the languages it claims.

    Only consulted when the spec asks for it (``StressRules.source == "plugin"``).
    A subclass warns when it is defined. The stress rules of the spec place the
    stress.
    """

    def __init_subclass__(cls, **kwargs) -> None:
        super().__init_subclass__(**kwargs)
        # The frames are this method, ABCMeta.__new__ and the class statement.
        _warn_deprecated("StressPlugin", "the stress rules of the spec", stacklevel=4)

    @abstractmethod
    def stressed_index(
        self,
        word: str,
        syllables: Sequence[str],
        lang: str,
    ) -> Optional[int]:
        """Index of the stressed syllable in *syllables*, or ``None`` if unsure.

        ``None`` means *I do not know*, and the engine falls back to the spec's
        declarative rules. It does not mean *unstressed*. A plugin that guesses
        rather than abstaining is worse than no plugin, because a wrong stress
        moves every reduction the stress conditions.
        """

    @property
    @abstractmethod
    def language_codes(self) -> List[str]:
        """BCP-47 codes this plugin speaks for, and only these."""

    @property
    def priority(self) -> int:
        """Highest wins, for a code claimed by several plugins."""
        return 50
