"""it-IT: acute ⟨í ú⟩ equal grave ⟨ì ù⟩, and ⟨q⟩ with no ⟨u⟩ reads /k/.

Sources: Calamai (2011, Treccani, §8) for the acute shape on i and u;
Canepari (2026, DìPIn) pp. 575 Iraq, 785 Qatar, 874 soqquadro, acqua.
"""
import warnings

import pytest

from orthography2ipa import G2P


@pytest.fixture(scope="module")
def g2p():
    return G2P("it-IT")


def transcribe(g2p, word):
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        return g2p.transcribe(word)


@pytest.mark.parametrize(
    "acute,grave,expected",
    [
        ("cosí", "così", "koˈzi"),
        ("piú", "più", "ˈpiu"),
        ("lunedí", "lunedì", "luneˈdi"),
        ("virtú", "virtù", "virˈtu"),
    ],
)
def test_acute_equals_grave(g2p, acute, grave, expected):
    assert transcribe(g2p, grave) == expected
    assert transcribe(g2p, acute) == expected


@pytest.mark.parametrize(
    "word,expected",
    [
        ("Qatar", "ˈkatar"),  # DìPIn p. 785: ka'tar, 'katar
        ("Iraq", "ˈirak"),  # DìPIn p. 575: i'rak, 'irak
    ],
)
def test_bare_q_is_k(g2p, word, expected):
    assert transcribe(g2p, word) == expected


@pytest.mark.parametrize(
    "word,expected",
    [
        ("quando", "ˈkwando"),
        ("acqua", "ˈakkwa"),  # DìPIn: 'akkwa
        ("soqquadro", "sokˈkwadro"),  # DìPIn p. 874: sok'kwadro
    ],
)
def test_qu_unchanged(g2p, word, expected):
    assert transcribe(g2p, word) == expected
