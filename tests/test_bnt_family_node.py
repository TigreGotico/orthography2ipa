"""The bnt node is the ISO 639-5 group of living Bantu languages.

It is not the reconstructed ancestor Proto-Bantu. Its name, notes and
links must say so.
"""
from orthography2ipa import get


def test_name_is_the_bantu_group():
    assert get("bnt").name == "Bantu languages (family node)"


def test_notes_do_not_describe_a_reconstruction():
    notes = get("bnt").notes
    assert "Proto-Bantu" not in notes
    assert "reconstructed ancestor" not in notes


def test_links_point_to_iso_639_5_and_glottolog_narrow_bantu():
    assert get("bnt").urls == (
        "https://www.loc.gov/standards/iso639-5/",
        "https://glottolog.org/resource/languoid/id/narr1281",
    )


def test_no_link_points_to_proto_bantu():
    spec = get("bnt")
    assert not spec.wikipedia
    assert all(s.wikipedia_url is None for s in spec.sources)
