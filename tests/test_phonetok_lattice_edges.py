from orthography2ipa.phonetok import _lower
from orthography2ipa.registry import get
from tests.lattice_best import table_g2p


def test_width_zero_lattice_without_a_rescorer_has_no_slots():
    assert table_g2p(get("pt-PT")).ipa_lattice("casa", beam_width=0) == []


def test_lowercasing_with_no_language_is_plain_lowercasing():
    assert _lower("I", None) == "i"
    assert _lower("I", "tr") == "ı"
