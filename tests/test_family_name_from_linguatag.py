"""A family node with no x-clade stub above it takes its family name from linguatag.

Expected paths are the values that the x-clade stubs gave before the nodes moved.
"""
import pytest

from orthography2ipa import get

FAMILY_PATHS = [
    ("ine", ("Indo-European",)),
    ("gem", ("Indo-European", "Germanic")),
    ("sq", ("Indo-European", "Albanian")),
    ("sem", ("Afro-Asiatic", "Semitic")),
    ("ber", ("Afro-Asiatic", "Berber")),
    ("urj", ("Uralic",)),
    ("qu", ("Quechuan",)),
    ("de-DE", ("Indo-European", "Germanic", "Northwest Germanic", "West Germanic")),
    ("ar", ("Afro-Asiatic", "Semitic", "Central Semitic")),
    ("fi", ("Uralic", "Finnic")),
]


@pytest.mark.parametrize("code,expected", FAMILY_PATHS)
def test_family_path_keeps_the_family_name(code, expected):
    spec = get(code)
    assert spec.family_path == expected
    assert spec.family == " > ".join(expected)


def test_family_node_has_no_stub_parent():
    assert get("gem").inherits == "ine"
    assert get("urj").inherits is None


def test_nic_stays_on_its_stub_because_linguatag_has_no_name_for_it():
    spec = get("nic")
    assert spec.inherits == "x-clade-atla1278"
    assert spec.family_path == ("Atlantic-Congo",)


def test_khi_is_an_areal_grouping_with_no_family():
    spec = get("khi")
    assert spec.inherits is None
    assert spec.family_path == ()
