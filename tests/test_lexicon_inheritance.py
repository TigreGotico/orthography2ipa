"""A spec inherits the packaged lexicon of its ``lexicon_base``.

Fake entry points replace those of the environment, so an installed package has no effect.
"""
import pytest

from orthography2ipa import available_codes, get, lexicon_revision, packaged_lexicon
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
                                  "pt-UY", "ext-PT-x-barranco", "pt-PT", "pt-BR", "la"])
def test_a_spec_with_other_sounds_inherits_no_row(code):
    assert get(code).graphemes and get(code).lexicon_base is None


def test_an_own_word_exception_wins_over_an_inherited_row(install):
    assert (get("en-CA").word_exceptions["there"], get("en-GB").word_exceptions["there"]) == ("ðɛəɹ", "ðɛə")
    install(LEXICON, "en-GB", there="ðɛː", gato="a")
    assert packaged_lexicon("en-CA") == {"gato": "a"}


def test_a_regional_provider_that_fails_is_an_error(install, tmp_path):
    install(LEXICON, "pt-PT", gato="a")
    install(LEXICON, "pt-PT-x-coimbra", gato="A")
    (tmp_path / f"{LEXICON}.pt-PT-x-coimbra.tsv").unlink()
    with pytest.raises(LookupError, match="file of 'pt-PT-x-coimbra' is not available"):
        packaged_lexicon("pt-PT-x-coimbra")


def test_each_chain_names_registered_specs_and_ends():
    codes = set(available_codes())
    for code in codes:
        chain = [code]
        while base := get(chain[-1]).lexicon_base:
            assert base in codes and base not in chain, (code, chain, base)
            chain.append(base)


def test_an_exception_that_the_base_has_too_keeps_the_inherited_row(install):
    assert get("pt-PT-x-coimbra").word_exceptions["boutique"] == get("pt-PT").word_exceptions["boutique"]
    install(LEXICON, "pt-PT", boutique="buˈtik")
    assert packaged_lexicon("pt-PT-x-coimbra") == {"boutique": "buˈtik"}


def test_an_exception_that_only_the_base_has_keeps_the_inherited_row(install):
    assert "design" in get("pt-PT").word_exceptions
    assert "design" not in (get("pt-PT-x-beira").word_exceptions or {})
    install(LEXICON, "pt-PT", design="diˈzajn")
    assert packaged_lexicon("pt-PT-x-beira") == {"design": "diˈzajn"}


def test_no_living_variety_inherits_from_an_older_stage():
    for code in available_codes():
        spec = get(code)
        if spec.lexicon_base and not (spec.timespan and spec.timespan.end_year is not None):
            stage = get(spec.lexicon_base).timespan
            assert not (stage and stage.end_year is not None), (code, spec.lexicon_base)
