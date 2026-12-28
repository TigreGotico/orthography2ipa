"""A spec inherits the packaged lexicon of its ``lexicon_base``.

Fake entry points replace those of the environment, so an installed package has no effect.
"""
import pytest

from orthography2ipa import get, lexicon_revision, packaged_lexicon
from orthography2ipa import lexicon as lexmod

LEXICON, PATCH = "orthography2ipa.lexicons", "orthography2ipa.lexicon_patches"


class _EntryPoint:
    dist = None

    def __init__(self, group, name, path):
        self.group, self.name, self.path = group, name, path
        self.value = f"fake:{name}"

    def load(self):
        return lambda name: self.path


@pytest.fixture
def install(monkeypatch, tmp_path):
    points = []
    monkeypatch.setattr(lexmod, "entry_points", lambda group: [p for p in points if p.group == group])
    monkeypatch.setattr(lexmod, "_PACKAGED", {})

    def add(group, code, **rows):
        path = tmp_path / f"{group}.{code}.tsv"
        path.write_text("".join(f"{word}\t{ipa}\n" for word, ipa in rows.items()), encoding="utf-8")
        points.append(_EntryPoint(group, code, path))
        lexmod._PACKAGED.clear()
    return add


def test_a_regional_spec_reads_the_rows_of_its_base(install):
    install(LEXICON, "pt-PT", gato="a", rato="b")
    assert packaged_lexicon("pt-PT-x-coimbra") == {"gato": "a", "rato": "b"}


def test_an_own_row_wins_and_an_own_patch_wins_over_an_inherited_exception(install):
    install(LEXICON, "pt-PT", gato="a", rato="b", pato="c")
    install(PATCH, "pt-PT", mato="d")
    install(LEXICON, "pt-PT-x-coimbra", gato="A")
    install(PATCH, "pt-PT-x-coimbra", rato="B")
    assert packaged_lexicon("pt-PT-x-coimbra") == {"gato": "A", "rato": "b", "pato": "c"}
    assert packaged_lexicon("pt-PT-x-coimbra", patches=True) == {
        "gato": "A", "rato": "B", "pato": "c", "mato": "d"}


def test_the_parent_does_not_read_the_child(install):
    install(LEXICON, "pt-PT", gato="a")
    install(LEXICON, "pt-PT-x-coimbra", rato="b")
    assert packaged_lexicon("pt-PT") == {"gato": "a"}


def test_false_turns_the_inheritance_off(install):
    install(LEXICON, "en-GB", bath="ˈbɑːθ")
    with pytest.raises(LookupError, match="lexicon file for 'en-US'"):
        packaged_lexicon("en-US")


def test_the_edge_follows_graphemes_base_inside_one_language():
    assert get("nl-BE-x-antwerp").lexicon_base == "nl-BE"
    assert get("bar-AT").graphemes and get("bar-AT").lexicon_base is None   # Bavarian on the graphemes of de-AT


def test_the_revision_covers_the_inherited_rows(install):
    install(LEXICON, "pt-PT-x-coimbra", gato="A")
    alone = lexicon_revision("pt-PT-x-coimbra")
    install(LEXICON, "pt-PT", rato="b")
    assert lexicon_revision("pt-PT-x-coimbra") != alone


@pytest.mark.parametrize("code", ["nl-BE", "nl-NL-x-limburg", "pt-AO", "pt-PT-x-porto", "pt-BR-x-rj",
                                  "pt-UY", "ext-PT-x-barranco"])
def test_a_spec_with_other_sounds_inherits_no_row(code):
    assert get(code).graphemes and get(code).lexicon_base is None
