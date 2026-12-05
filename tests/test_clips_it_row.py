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


def test_loader_reads_word_and_ipa_columns(monkeypatch, tmp_path):
    tsv = tmp_path / "c.tsv"
    tsv.write_text("word\tipa\tsampa\tdmi\tsource_id\n"
                   "pesca\tˈpeska\t'peska\tpe1sca\tPHUpesca\n"
                   "pesca\tˈpɛska\t'pEska\tpe2sca\tPHUpesca2\n",
                   encoding="utf-8")
    monkeypatch.setattr(benchmark, "_fetch_file", lambda url, name: str(tsv))
    assert benchmark.load_clips_it("it-IT", sys.maxsize) == [
        ("pesca", "ˈpeska"), ("pesca", "ˈpɛska")]
    assert benchmark.load_clips_it("it-IT", 1) == [("pesca", "ˈpeska")]


def test_row_count_equals_the_published_count_of_the_card():
    try:
        card = urllib.request.urlopen(
            CARD_URL.format(revision=benchmark.CLIPS_IT_REVISION),
            timeout=30).read().decode("utf-8")
        pairs = benchmark.load_clips_it("it-IT", sys.maxsize)
    except OSError:
        pytest.skip("Hugging Face is not reachable")
    published = re.search(r"Rows published in `data/clips_it.tsv` \| ([\d,]+) \|", card)
    assert len(pairs) == int(published.group(1).replace(",", ""))
