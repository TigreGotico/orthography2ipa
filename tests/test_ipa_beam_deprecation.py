"""`ipa_beam` and `ipa_best` warn; `ipa_lattice` stays silent."""
import warnings

import pytest

from orthography2ipa import get
from orthography2ipa.phonetok import PhonetokTokenizer


@pytest.fixture(scope="module")
def tok():
    return PhonetokTokenizer(get("pt"))


@pytest.mark.parametrize("name", ["ipa_beam", "ipa_best"])
def test_warns_with_replacement(tok, name):
    with pytest.warns(DeprecationWarning) as rec:
        getattr(tok, name)("casa")
    assert [str(w.message) for w in rec] == [
        f"{name} is deprecated; use G2P.candidates or G2P.transcribe, or ipa_lattice"
    ]
    assert rec[0].filename == __file__


def test_ipa_lattice_is_silent(tok):
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        tok.ipa_lattice("casa")
