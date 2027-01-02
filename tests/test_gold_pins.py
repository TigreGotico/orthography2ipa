"""The board reads its gold from Hugging Face datasets at a full commit sha."""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import benchmark  # noqa: E402


def test_every_pin_is_a_full_commit_sha():
    for name, pin in benchmark.GOLD_PINS["collections"].items():
        assert re.fullmatch(r"[0-9a-f]{40}", pin["revision"]), name


def test_every_upstream_pin_is_a_full_commit_sha_or_a_file_hash():
    for name, pin in benchmark.GOLD_PINS["upstream"].items():
        assert re.fullmatch(r"[0-9a-f]{40}|sha256:[0-9a-f]{64}", pin["revision"]), name


def test_every_source_names_a_pinned_collection():
    collections = benchmark.GOLD_PINS["collections"]
    for source, entry in benchmark.GOLD_PINS["sources"].items():
        assert entry["collection"] in collections, source
        assert entry["langs"], source


def test_the_registry_reads_every_pinned_source_and_only_the_listed_others():
    pinned = set(benchmark.GOLD_PINS["sources"])
    assert set(benchmark.DATASETS) - pinned == set(benchmark.GOLD_PINS["upstream"])
    for source in pinned:
        assert benchmark.DATASETS[source][1] == benchmark.GOLD_PINS["sources"][source]["langs"]


def test_a_word_scores_once_against_every_reading(monkeypatch):
    rows = [
        {"id": "b2", "text": "casa", "ipa": "ˈkazɐ", "alternates": []},
        {"id": "a1", "text": "casa", "ipa": "ˈkaza", "alternates": ["ˈkazɐ"]},
        {"id": "c3", "text": "mar", "ipa": "ˈmaɾ", "alternates": None},
    ]
    monkeypatch.setattr(benchmark, "read_pinned_gold", lambda source, lang: rows)
    assert benchmark.load_pinned_gold("x", "pt-PT", 10) == [
        ("casa", "ˈkaza"), ("casa", "ˈkazɐ"), ("mar", "ˈmaɾ")]
    assert benchmark.load_pinned_gold("x", "pt-PT", 1) == [("casa", "ˈkaza"), ("casa", "ˈkazɐ")]


def test_the_direct_wikipron_loaders_read_one_commit():
    assert re.fullmatch(
        r"https://raw\.githubusercontent\.com/CUNY-CL/wikipron/[0-9a-f]{40}/data/scrape/tsv/",
        benchmark._WIKIPRON_BASE)


def test_a_cached_file_of_another_commit_is_not_read():
    assert benchmark._WIKIPRON_REVISION in benchmark.wikipron_cache_name("pam_latn_broad.tsv")
