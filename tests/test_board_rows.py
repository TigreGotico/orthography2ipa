"""``benchmarks/rows/<lang>/<dataset>.json`` holds one file per board row, and
``benchmark.py --rows-out`` writes the engine output of each gold entry."""
import hashlib
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import benchmark  # noqa: E402
import board_rows  # noqa: E402
from orthography2ipa import G2P  # noqa: E402

FULL = {(r["lang"], r["dataset"]): r for r in benchmark.read_scoreboard_rows()}
SAMPLE = {(r["lang"], r["dataset"]): r for r in benchmark.read_ci_sample_rows()}


def test_every_board_row_has_one_row_file():
    assert board_rows.keys() == sorted(FULL) == sorted(SAMPLE)


def test_row_files_hold_the_scores_of_both_boards():
    stale = []
    for lang, dataset in board_rows.keys():
        doc = board_rows.read(lang, dataset)
        for part, board in (("full", FULL), ("ci_sample", SAMPLE)):
            row = board[lang, dataset]
            shared = {k: row[k] for k in board_rows.SHARED_FIELDS if k in row}
            if (doc[part] != board_rows.scores(row)
                    or shared != {k: doc[k] for k in board_rows.SHARED_FIELDS if k in doc}):
                stale.append(f"{lang}/{dataset} {part}")
    assert not stale, (
        "run: python scripts/benchmark.py --scoreboard --lang L --dataset D, "
        f"and the same with --ci-sample, for {stale}")


def test_row_files_name_the_pinned_gold():
    for lang, dataset in board_rows.keys():
        doc = board_rows.read(lang, dataset)
        assert {"repo": doc["dataset_repo"], "revision": doc["dataset_revision"]} == \
            benchmark.gold_origin(dataset), (lang, dataset)


def test_gold_id_is_the_lowest_row_id_of_the_text(monkeypatch):
    rows = [{"id": "b2", "text": "casa"}, {"id": "a1", "text": "casa"},
            {"id": "c3", "text": "mar"}]
    monkeypatch.setattr(benchmark, "read_pinned_gold",
                        lambda source, lang, columns: rows)
    assert benchmark.gold_ids("wikipron", "pt-PT") == {"casa": "a1", "mar": "c3"}
    assert benchmark.gold_ids("mirandese_g2p", "mwl") == {}


def test_word_rows_are_sorted_by_gold_id():
    words = board_rows.word_rows(
        [("mar", "ˈmaɾ", 0.0), ("casa", "ˈkasa", 0.25)], {"mar": "b", "casa": "a"})
    assert words == [{"id": "a", "hyp": "ˈkasa", "exact": False, "per": 0.25},
                     {"id": "b", "hyp": "ˈmaɾ", "exact": True, "per": 0.0}]
    assert board_rows.hyp_sha256(words) == \
        hashlib.sha256("a\tˈkasa\nb\tˈmaɾ\n".encode()).hexdigest()


@pytest.fixture
def board(tmp_path, monkeypatch):
    """An empty board whose one row has two scorable words and one that the
    engine writes nothing for."""
    for name in ("SCOREBOARD_JSON", "SCOREBOARD_MD", "RESULTS_SUMMARY_JSON",
                 "ENVIRONMENT_JSON", "CI_SAMPLE_JSON"):
        monkeypatch.setattr(benchmark, name, str(tmp_path / name))
    monkeypatch.setattr(board_rows, "ROWS_DIR", str(tmp_path / "rows"))
    gold = [("casa", "ˈkazɐ"), ("mar", "ˈmaɾ"), ("字", "x")]
    monkeypatch.setattr(benchmark, "DATASETS",
                        {"mirandese_g2p": (lambda lang, limit: gold[:limit], ["mwl"])})

    def run(*argv):
        monkeypatch.setattr(sys, "argv", ["benchmark.py", *argv])
        benchmark.main()
    return run


def test_scoreboard_run_writes_the_row_file_and_the_word_rows(board, tmp_path):
    board("--scoreboard", "--lang", "mwl", "--rows-out", str(tmp_path / "out"))
    doc = board_rows.read("mwl", "mirandese_g2p")
    lines = (tmp_path / "out" / "mwl" / "mirandese_g2p.jsonl").read_text(
        encoding="utf-8").splitlines()
    words = [json.loads(line) for line in lines]
    assert [w["id"] for w in words] == ["casa", "mar"]
    assert doc["hyp_sha256"] == board_rows.hyp_sha256(words)
    assert (doc["full"]["n"], doc["ci_sample"]["n"], doc["n_skipped"]) == (2, 2, 1)
    assert "oracle_per_top3" in doc["full"]
    assert "oracle_per_top3" not in doc["ci_sample"]


def test_word_rows_hold_the_raw_engine_output(board, tmp_path, monkeypatch):
    """The hash must see a stress mark, a narrow mark and a segment that a
    notation fold rewrites, which PER ignores."""
    monkeypatch.setitem(benchmark.HYP_FOLDS, ("mirandese_g2p", "mwl"),
                        lambda hyp: hyp.replace("k", "q"))
    board("--scoreboard", "--lang", "mwl", "--rows-out", str(tmp_path / "out"))
    line = (tmp_path / "out" / "mwl" / "mirandese_g2p.jsonl").read_text(
        encoding="utf-8").splitlines()[0]
    raw = G2P("mwl").transcribe_word("casa")
    assert "k" in raw
    assert raw != benchmark.normalize(raw, strip_stress=True, broad=True)
    assert json.loads(line)["hyp"] == raw


def test_capped_run_writes_no_row_file(board):
    board("--scoreboard", "--lang", "mwl", "--limit", "1")
    assert board_rows.keys() == []


def test_whole_board_run_removes_the_file_of_a_retired_row(board):
    board_rows.write({"lang": "zz", "dataset": "retired"})
    board("--scoreboard")
    assert board_rows.keys() == [("mwl", "mirandese_g2p")]


def test_scoped_run_keeps_the_other_row_files(board):
    board_rows.write({"lang": "zz", "dataset": "other"})
    board("--scoreboard", "--lang", "mwl")
    assert board_rows.keys() == [("mwl", "mirandese_g2p"), ("zz", "other")]


def test_plain_run_writes_the_word_rows_and_no_row_file(board, tmp_path):
    board("--dataset", "mirandese_g2p", "--rows-out", str(tmp_path / "out"))
    assert (tmp_path / "out" / "mwl" / "mirandese_g2p.jsonl").exists()
    assert board_rows.keys() == []


def test_rows_out_is_refused_for_the_ci_sample(board, tmp_path):
    with pytest.raises(SystemExit) as exc:
        board("--ci-sample", "--rows-out", str(tmp_path / "out"))
    assert exc.value.code == 2


def test_shards_cover_every_registered_row_once(monkeypatch, capsys):
    printed = []
    for shard in range(3):
        monkeypatch.setattr(sys, "argv", [
            "board_rows.py", "--shard", str(shard), "--of", "3"])
        board_rows.main()
        printed += capsys.readouterr().out.splitlines()
    assert sorted(printed) == sorted(
        f"{lang} {dataset}" for dataset, (_, langs) in benchmark.DATASETS.items()
        for lang in langs)


def test_langs_selects_a_language_and_its_variants():
    rows = [("it", "a"), ("it-IT", "b"), ("ita", "c"), ("pt-BR", "d"), ("pt-PT-x-porto", "e")]
    assert board_rows.of_langs(rows, []) == rows
    assert board_rows.of_langs(rows, ["it", "pt-PT"]) == [("it", "a"), ("it-IT", "b"), ("pt-PT-x-porto", "e")]
    with pytest.raises(ValueError, match="no board row for xx"):
        board_rows.of_langs(rows, ["it", "xx"])


def test_missing_names_a_row_without_a_file(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(board_rows, "ROWS_DIR", str(tmp_path))
    board_rows.write({"lang": "fi", "dataset": "wikipron"})
    monkeypatch.setattr(sys, "argv", ["board_rows.py", "--missing"])
    with pytest.raises(SystemExit) as exc:
        board_rows.main()
    out = capsys.readouterr().out.splitlines()
    assert exc.value.code
    assert "  fi ipadict" in out and "  fi wikipron" not in out
