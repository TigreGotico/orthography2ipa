"""The ``clips_it`` row: the CLIPS Italian lexicon pinned at a full commit sha."""
import os
import re
import sys
import urllib.request

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import benchmark  # noqa: E402

CARD_URL = ("https://huggingface.co/datasets/TigreGotico/"
            "clips-italian-lexicon-ipa/resolve/{revision}/README.md")


def test_pin_is_a_full_commit_sha():
    assert re.fullmatch(r"[0-9a-f]{40}", benchmark.CLIPS_IT_REVISION)


def test_registered_with_the_lexicon_unverified_tier():
    assert benchmark.DATASETS["clips_it"][1] == ["it-IT"]
    assert benchmark.provenance_for("clips_it", "it-IT") == "lexicon-unverified"


def _tsv(tmp_path, rows):
    tsv = tmp_path / "c.tsv"
    tsv.write_text("word\tipa\tsampa\tdmi\tsource_id\n" + "".join(
        f"{w}\t{i}\ts\td\tid\n" for w, i in rows), encoding="utf-8")
    return str(tsv)


def test_loader_reads_word_and_ipa_columns(monkeypatch, tmp_path):
    path = _tsv(tmp_path, [("pesca", "ˈpeska"), ("pesca", "ˈpɛska")])
    monkeypatch.setattr(benchmark, "_fetch_file", lambda url, name: path)
    assert benchmark.load_clips_it("it-IT", sys.maxsize) == [
        ("pesca", "ˈpeska"), ("pesca", "ˈpɛska")]


def test_loader_drops_words_that_end_in_an_apostrophe(monkeypatch, tmp_path):
    path = _tsv(tmp_path, [("perche'", "perˈke"), ("perché", "perˈke"),
                           ("dell", "dell")])
    monkeypatch.setattr(benchmark, "_fetch_file", lambda url, name: path)
    assert benchmark.load_clips_it("it-IT", sys.maxsize) == [
        ("perché", "perˈke"), ("dell", "dell")]


def test_limit_is_a_seeded_sample_in_file_order(monkeypatch, tmp_path):
    rows = [(f"w{i:03}", f"i{i:03}") for i in range(100)]
    path = _tsv(tmp_path, rows)
    monkeypatch.setattr(benchmark, "_fetch_file", lambda url, name: path)
    first = benchmark.load_clips_it("it-IT", 10)
    assert first == benchmark.load_clips_it("it-IT", 10)
    assert first == sorted(first)
    assert len(first) == 10 and first != rows[:10]


@pytest.mark.parametrize("engine,set_notation", [
    ("raj", "rai"), ("ˈawto", "ˈauto"), ("mɔj", "mɔi"), ("ˈewro", "ˈeuro"),
    ("ˈjɛri", "ˈjɛri"), ("ˈkwando", "ˈkwando"), ("ˈpjano", "ˈpjano"),
    ("ˈajuto", "ˈajuto"), ("ajˈuto", "ajˈuto"),
])
def test_falling_glides_fold_to_the_set_notation(engine, set_notation):
    assert benchmark.fold_falling_glides(engine) == set_notation


@pytest.mark.parametrize("engine,broad", [
    ("ˈbaŋko", "ˈbanko"), ("aɱˈfora", "anˈfora"), ("ˈpanʲtʃa", "ˈpantʃa"),
    ("ˈbaɲo", "ˈbaɲo"), ("ˈimput", "ˈimput"),
])
def test_nasal_place_folds_to_broad_n(engine, broad):
    assert benchmark.fold_nasal_place(engine) == broad


def test_italian_rows_that_fold_the_engine_output():
    folds = benchmark.HYP_FOLDS
    assert set(folds) == {("clips_it", "it-IT"), ("wikipron", "it")}
    assert folds[("clips_it", "it-IT")]("rajˈbaŋka") == "raiˈbanka"
    assert folds[("wikipron", "it")]("rajˈbaŋka") == "rajˈbanka"


def test_row_count_is_the_card_count_minus_the_apostrophe_rows():
    try:
        card = urllib.request.urlopen(
            CARD_URL.format(revision=benchmark.CLIPS_IT_REVISION),
            timeout=30).read().decode("utf-8")
        pairs = benchmark.load_clips_it("it-IT", sys.maxsize)
    except OSError:
        pytest.skip("Hugging Face is not reachable")
    published = re.search(r"Rows published in `data/clips_it.tsv` \| ([\d,]+) \|", card)
    assert int(published.group(1).replace(",", "")) == 368_810
    assert len(pairs) == 368_810 - 18_519


def test_freshness_rescore_of_the_committed_ci_sample_row_matches():
    import json

    import check_board_freshness as cbf

    with open(benchmark.CI_SAMPLE_JSON, encoding="utf-8") as fh:
        row = next(r for r in json.load(fh) if r["dataset"] == "clips_it")
    try:
        measured, reason = cbf.rescore(row)
    except OSError:
        pytest.skip("Hugging Face is not reachable")
    if measured is None:
        pytest.skip(reason)
    assert measured["per"] == row["per"] == 0.0174
