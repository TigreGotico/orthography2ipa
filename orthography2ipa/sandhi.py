"""sandhi — cross-word-boundary phonological rule engine.

:class:`SandhiEngine` applies the ``SandhiRule`` objects of
``LanguageSpec.sandhi_rules`` across word boundaries in an IPA token stream.
A rule sees both words and rewrites either side. :meth:`SandhiEngine.apply`
resolves the sides independently, so at most one rule fires per side per
boundary, and contexts match the original words. A rule with a spelling
condition fires only when the caller passes the spellings.

A rule never reaches outside its prosodic domain (Nespor & Vogel 1986,
*Prosodic Phonology*). ``apply`` blocks at the intonational-phrase breaks that
the tokenizer's pause flags give. That is a lower bound, because a phonological
phrase boundary can fall inside a clause. Rule semantics:
``docs/specs/data_model.md``. Fields: ``orthography2ipa/data/SCHEMA.md``.
"""
from __future__ import annotations

import re
from typing import List, Optional, Sequence, Tuple

from orthography2ipa.types import SandhiRule

__all__ = [
    "SandhiEngine",
]


class SandhiEngine:
    """Applies sandhi rules across word boundaries in a token stream."""

    def __init__(self, rules: Tuple[SandhiRule, ...]) -> None:
        self.rules = rules
        # Pre-compile regexes
        self._compiled: List[Tuple[SandhiRule, re.Pattern, re.Pattern, Tuple[Optional[re.Pattern], ...]]] = []
        for rule in rules:
            left_re = re.compile(rule.left_context)
            right_re = re.compile(rule.right_context)
            spelled = tuple(None if text is None else re.compile(text) for text in (
                rule.left_spelling, rule.left_joined_spelling,
                rule.right_spelling, rule.right_joined_spelling))
            self._compiled.append((rule, left_re, right_re, spelled))

    def apply(
        self,
        words_ipa: List[str],
        *,
        obligatory_only: bool = False,
        pausal: Optional[Sequence[bool]] = None,
        spellings: Optional[Sequence[str]] = None,
        joined_spellings: Optional[Sequence[str]] = None,
    ) -> List[str]:
        """Apply sandhi rules between adjacent words and return the modified IPA word list.

        *words_ipa* is the IPA of each word. With *obligatory_only*, only obligatory rules
        apply. ``pausal[i]`` is True when word *i* stands before a pause, and no rule fires
        at that boundary. Without it, the list is one phrase. ``spellings[i]`` is the
        casefolded spelling of word *i*, for the ``left_spelling`` and ``right_spelling``
        conditions. ``joined_spellings[i]`` is the joined spelling for the
        ``*_joined_spelling`` conditions, and defaults to *spellings*.

        A rule with a spelling condition never fires when the spelling it reads is not
        passed. So a spec keeps its spelling conditions in rules of their own, as fr-FR
        keeps its enchaînement rules spelling-free and states the h aspiré block in one
        rule ordered before them.
        """
        # Validate BEFORE the early return: a caller that mismatched the two
        # lists has a bug whether or not the utterance happens to be one word.
        if pausal is not None and len(pausal) != len(words_ipa):
            raise ValueError(
                f"pausal has {len(pausal)} flags for {len(words_ipa)} words"
            )
        for name, values in (("spellings", spellings), ("joined_spellings", joined_spellings)):
            if values is not None and len(values) != len(words_ipa):
                raise ValueError(
                    f"{name} has {len(values)} entries for {len(words_ipa)} words"
                )
        if joined_spellings is None:
            joined_spellings = spellings
        if len(words_ipa) <= 1:
            return list(words_ipa)

        result = list(words_ipa)
        for i in range(len(result) - 1):
            # A sandhi rule applies within its prosodic domain; the
            # intonational phrase that punctuation marks is that domain's outer
            # edge (Nespor & Vogel 1986, *Prosodic Phonology*), and nothing
            # joins the two words a pause separates.
            if pausal is not None and pausal[i]:
                continue
            left = result[i]
            right = result[i + 1]
            # The two sides of a boundary are resolved independently: the
            # first matching rule wins *per side*. A left-only rule set (every
            # rule declaring `transform` and no `right_transform` — the shape
            # every spec had before ``right_transform`` existed) therefore still
            # applies exactly one rule per boundary, to the left word.
            # Contexts are always matched against the ORIGINAL words, so the
            # side that fires first cannot mask the other's trigger.
            left_done = right_done = False
            for rule, left_re, right_re, spelled in self._compiled:
                if left_done and right_done:
                    break
                if obligatory_only and not rule.obligatory:
                    continue
                if not (left_re.search(left) and right_re.search(right)):
                    continue
                left_sp, left_joined, right_sp, right_joined = spelled
                if not (_spelled(left_sp, spellings, i) and _spelled(left_joined, joined_spellings, i)
                        and _spelled(right_sp, spellings, i + 1)
                        and _spelled(right_joined, joined_spellings, i + 1)):
                    continue
                if rule.transform is not None and not left_done:
                    result[i] = left_re.sub(rule.transform, left)
                    left_done = True
                if rule.right_transform is not None and not right_done:
                    result[i + 1] = right_re.sub(rule.right_transform, right)
                    right_done = True
        return result


def _spelled(pattern: Optional[re.Pattern], spellings: Optional[Sequence[str]], i: int) -> bool:
    """A rule's spelling condition on word *i* holds: it has none, or the
    pattern finds a match in the spelling of the word."""
    if pattern is None:
        return True
    return spellings is not None and pattern.search(spellings[i]) is not None
