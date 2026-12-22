"""Syllabifier plugins that ship with orthography2ipa.

The bundled splitter counts nuclei and draws no boundary that a phonologist would sign
off on. A caller may supply a real syllabifier. This module holds the plugins that the
package offers when the underlying package is present, through an extra and never a
hard dependency (``pip install orthography2ipa[portuguese]``). The extra changes no
transcription. The caller builds the plugin and passes it to one engine::

    G2P("pt-PT", pipeline=Pipeline(syllabifier=SilabificadorSyllabifier()))

A plugin supplies syllables and no stress. Stress comes from the spec's
:class:`~orthography2ipa.types.StressRules`, but the syllable count reaches the stress
step, so a syllabifier can move the output of its engine.
"""

from __future__ import annotations

from typing import List, Optional

from orthography2ipa.syllabifier_plugin import SyllabifierPlugin

__all__ = ["SilabificadorSyllabifier"]


class SilabificadorSyllabifier(SyllabifierPlugin):
    """Portuguese syllables from ``silabificador``, a rule-based phonotactic
    syllabifier.

    Optional: ``pip install orthography2ipa[portuguese]``. Building it raises
    :class:`ModuleNotFoundError` when the package is absent. An engine that gets
    no syllabifier uses the bundled splitter, which must be right on its own —
    see ``pt-PT``'s declared ``diphthongs``.
    """

    def __init__(self) -> None:
        from silabificador import Syllabifier  # raises if not installed
        self._syllabifier = Syllabifier()

    def syllabify(self, word: str, lang: Optional[str] = None) -> List[str]:
        return self._syllabifier.syllabify(word)

    @property
    def language_codes(self) -> List[str]:
        # The regional pt-BR specs read the pt-BR grapheme table
        # (graphemes_base), so they take the pt-BR syllables with it.
        return [
            "pt", "pt-PT", "pt-BR", "pt-AO", "pt-MZ", "pt-TL",
            "pt-CV", "pt-GW", "pt-ST", "pt-MO", "pt-UY",
            "pt-BR-x-bahia", "pt-BR-x-caipira", "pt-BR-x-ce",
            "pt-BR-x-cuiaba", "pt-BR-x-floripa", "pt-BR-x-fluminen",
            "pt-BR-x-mg", "pt-BR-x-norte", "pt-BR-x-paraiba", "pt-BR-x-pr",
            "pt-BR-x-recife", "pt-BR-x-rj", "pt-BR-x-sp", "pt-BR-x-sul",
        ]
