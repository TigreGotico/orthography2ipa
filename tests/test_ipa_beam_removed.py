"""``ipa_lattice`` gives no warning."""
import warnings

import pytest

from orthography2ipa import get
from tests.lattice_best import table_g2p


@pytest.fixture(scope="module")
def tok():
    return table_g2p(get("pt"))


def test_ipa_lattice_is_silent(tok):
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        tok.ipa_lattice("casa")
