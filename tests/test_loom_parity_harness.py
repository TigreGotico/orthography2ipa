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
