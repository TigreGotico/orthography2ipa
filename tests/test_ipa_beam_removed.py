"""`ipa_beam` and `ipa_best` are removed; `ipa_lattice` stays silent."""
import warnings

import pytest

from orthography2ipa import get
from orthography2ipa.phonetok import PhonetokTokenizer


@pytest.fixture(scope="module")
def tok():
    return PhonetokTokenizer(get("pt"))


@pytest.mark.parametrize("name", ["ipa_beam", "_ipa_beam", "ipa_best", "_expand_beam"])
def test_removed(name):
    assert not hasattr(PhonetokTokenizer, name)


def test_ipa_lattice_is_silent(tok):
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        tok.ipa_lattice("casa")
