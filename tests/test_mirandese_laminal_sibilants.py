"""Mirandese predorsal sibilants are written with the laminal diacritic.

The Convenção Ortográfica da Língua Mirandesa (1999), section S-, -SS-, -S-
(PDF p. 16), says that ⟨s ss⟩ are apical sibilants and that ⟨ç z⟩ are
predorsal sibilants, and it gives the pair coser [kuz̺er] / cozer [kuzer].
Leite de Vasconcellos (1900, vol. I, §13, pp. 189-190) gives ⟨c ç z⟩ the value
of "o ç do Porto", a slightly more forward variant of the linguo-dental
sibilante of Lisbon. The Convenção prints the predorsal series as plain [z];
the spec follows its description and marks both series. The spec marks the apical series with U+033A and
the predorsal series with U+033B, so a feature system does not read both
series as apical.
"""
import pytest
from orthography2ipa import G2P

APICAL = "̺"
LAMINAL = "̻"


@pytest.fixture(scope="module", params=["mwl", "mwl-x-ifanes", "mwl-x-sendim"])
def g2p(request):
    return G2P(request.param)


@pytest.mark.parametrize("word, expected", [
    ("cozer", "kuˈz̻eɾ"),
    ("coser", "kuˈz̺eɾ"),
    ("passo", "ˈpas̺u"),
    ("paç", "ˈpas̻"),
    ("cinco", "ˈs̻ĩku"),
    ("cebada", "s̻ɨˈβaðɐ"),
    ("zeniço", "z̻ɨˈnis̻u"),
    ("rapaç", "rɐˈpas̻"),
])
def test_series_marking(g2p, word, expected):
    assert g2p.transcribe(word) == expected


def test_convencao_minimal_pair_differs_only_in_the_diacritic(g2p):
    apical = g2p.transcribe("coser")
    predorsal = g2p.transcribe("cozer")
    assert apical.replace(APICAL, "") == predorsal.replace(LAMINAL, "")
    assert apical != predorsal


def test_final_c_voices_to_laminal_z(g2p):
    assert g2p.transcribe("paç de").startswith("ˈpaz̻ ")


def test_final_z_before_pause_is_laminal_s(g2p):
    assert g2p.transcribe("diz") == "ˈdis̻"


def test_voicing_still_apical_for_s(g2p):
    assert g2p.transcribe("mesmo") == "ˈmez̺mu"
