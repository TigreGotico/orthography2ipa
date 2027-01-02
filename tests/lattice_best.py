"""A G2P over a spec object, and the flat best reading of its lattice."""
from typing import List, Optional

from orthography2ipa import G2P
from orthography2ipa.ir.interpreter import WORD
from orthography2ipa.phonetok import Token, TokenKind, TokenSequence
from orthography2ipa.rescorer import RescorerArg
from orthography2ipa.types import LanguageSpec


def table_g2p(spec: LanguageSpec) -> G2P:
    """An engine that reads the grapheme tables of *spec* without its allophone rules."""
    return G2P(spec.code, spec=spec, apply_allophony=False)


def best_ipa(engine: G2P, text: str, *, rescorer: Optional[RescorerArg] = None) -> str:
    """The top candidate of every lattice slot of *text*, without stress context."""
    return "".join(s.top.ipa for s in engine.ipa_lattice(text, rescorer=rescorer, stress_context=False))


def tokens(engine: G2P, text: str) -> list:
    """The interpreter's tokens of *text*, after its text rewrites."""
    it = engine._interpreter
    return it.tokenize(it.prepare(text))


def grapheme_tokens(engine: G2P, text: str) -> List[Token]:
    """The grapheme tokens of *text*, as the type that rescorers read."""
    return engine._phonetok_tokens([t for t in tokens(engine, text) if t.kind == WORD])


def context_sequence(engine: G2P, text: str) -> TokenSequence:
    """The tokens of *text* with their word-local grapheme contexts."""
    return TokenSequence([Token(TokenKind[t.kind.upper()], t.grapheme, t.readings, t.position, t.length)
                          for t in tokens(engine, text)], engine.spec.vowel_graphemes)
