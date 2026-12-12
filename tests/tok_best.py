"""Flat best reading of the standalone tokenizer, from its lattice."""
from typing import Optional

from orthography2ipa.phonetok import PhonetokTokenizer, RescorerArg


def best_ipa(tok: PhonetokTokenizer, text: str, *, rescorer: RescorerArg = None) -> str:
    """Join the top candidate of every lattice slot of *text*."""
    return "".join(s.top.ipa for s in tok.ipa_lattice(text, rescorer=rescorer))
