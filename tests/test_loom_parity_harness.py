"""The head selection of scripts/loom_parity.py."""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
from loom_parity import split_file  # noqa: E402


def _records(name):
    return [json.loads(line) for line in open(REPO / "tests/conformance/ir-v1" / name, encoding="utf-8")]


def test_contact_file_head_is_the_lect_not_the_donor():
    head, rows, needs_donors = split_file(_records("arz-EG-contact.jsonl"))
    assert head["kind"] == "ir"
    assert head["lang"] == "arz-EG"
    assert needs_donors is True
    assert len(rows) == 21
    assert all(r["kind"] != "donor" for r in rows)


def test_plain_file_needs_no_donors():
    path = next(p for p in sorted((REPO / "tests/conformance/ir-v1").glob("*.jsonl")) if "contact" not in p.name)
    records = _records(path.name)
    head, rows, needs_donors = split_file(records)
    assert head is records[0]
    assert needs_donors is False
    assert rows == records[1:]


def _result(**vectors):
    base = {"cases": 10, "returned": 10, "identical": 10, "error_cases": 1, "error_cases_refused": 1}
    return {"vectors": {**base, **vectors}}


def test_a_clean_run_has_no_failure():
    from loom_parity import failures
    assert failures(_result()) == []
    assert failures({**_result(), "gold": {"sentences": 5, "returned": 5, "identical": 5}}) == []


def test_each_broken_rule_gives_its_line():
    from loom_parity import failures
    assert failures(_result(identical=8)) == ["vectors: 2 of 10 cases differ"]
    assert failures(_result(error_cases_refused=0)) == ["vectors: 1 of 1 error cases not refused"]
    assert failures(_result(returned=9, identical=9)) == ["vectors: 10 cases in, 9 outputs out",
                                                          "vectors: 1 of 10 cases differ"]
    gold = {"sentences": 5, "returned": 4, "identical": 3}
    assert failures({**_result(), "gold": gold}) == ["gold: 5 sentences in, 4 outputs out",
                                                     "gold: 2 of 5 sentences differ"]


def test_outputs_counts_only_the_lines_the_host_wrote():
    import subprocess
    from loom_parity import outputs
    done = lambda out: subprocess.CompletedProcess([], 0, stdout=out, stderr="")
    assert outputs(done("a\nb\n"), 2) == ["a", "b"]
    assert outputs(done("a\n\n"), 2) == ["a", ""]
    assert outputs(done("a\n"), 2) == ["a"]


def test_a_run_with_nothing_in_it_fails():
    from loom_parity import failures
    empty = {"cases": 0, "returned": 0, "identical": 0, "error_cases": 0, "error_cases_refused": 0}
    assert failures({"vectors": empty}) == ["vectors: no case ran", "vectors: no error case ran"]
    assert failures(_result(error_cases=0, error_cases_refused=0)) == ["vectors: no error case ran"]
    gold = {"sentences": 0, "returned": 0, "identical": 0}
    assert failures({**_result(), "gold": gold}) == ["gold: no sentence ran"]


def test_main_fails_with_one_line_when_the_host_is_missing(tmp_path, monkeypatch, capsys):
    import pytest
    import loom_parity
    monkeypatch.chdir(REPO)
    monkeypatch.setattr(sys, "argv", ["loom_parity.py", str(tmp_path / "no_host"), "0" * 40,
                                      "--out", str(tmp_path / "out.json"), "--skip-gold"])
    with pytest.raises(SystemExit) as stop:
        loom_parity.main()
    assert stop.value.code == 1
    err = capsys.readouterr().err
    assert err.startswith("FAIL ") and "no_host" in err and "Traceback" not in err
    assert not (tmp_path / "out.json").exists()


def test_main_fails_when_the_host_stops(tmp_path, monkeypatch, capsys):
    import pytest
    import loom_parity
    host = tmp_path / "host"
    host.write_text("#!/bin/sh\necho broken >&2\nexit 3\n")
    host.chmod(0o755)
    monkeypatch.chdir(REPO)
    monkeypatch.setattr(sys, "argv", ["loom_parity.py", str(host), "0" * 40,
                                      "--out", str(tmp_path / "out.json"), "--skip-gold"])
    with pytest.raises(SystemExit) as stop:
        loom_parity.main()
    assert stop.value.code == 1
    assert capsys.readouterr().err.strip() == "FAIL host exited 3: broken"
