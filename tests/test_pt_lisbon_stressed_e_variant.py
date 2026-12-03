"""Stressed e before a palatal in pt-PT-x-lisbon keeps [e] as a candidate.

Priberam lists a pt-PT variant timbre "|â| ou |ê|" for espelho, so [ɐ] and
[e] are both listed variants (issue #2950).
"""
from __future__ import annotations

import pytest

from orthography2ipa import G2P


@pytest.mark.xfail(
    strict=True,
    reason="#2950: LX_STRESSED_E_PREPALATAL emits [ɐ] as the only output",
)
def test_espelho_candidates_keep_the_e_form() -> None:
    candidates = G2P("pt-PT-x-lisbon").word_candidates("espelho", k=8)
    assert any("ˈpe" in c for c in candidates)
