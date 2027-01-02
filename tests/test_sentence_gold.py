import csv
from pathlib import Path

import pytest

SENTENCES = Path(__file__).resolve().parent.parent / "benchmarks" / "sentences"


@pytest.mark.parametrize("path", sorted(SENTENCES.glob("*.gold.tsv")), ids=lambda p: p.name)
def test_gold_rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
    assert rows
    for row in rows:
        assert row["match"] in {"full", "stem", "parts", "unknown"}, row
        unknown = row["reading"] == "UNKNOWN"
        assert unknown == (row["match"] == "unknown"), row
        optional = {"note", "source", "address"} if unknown else {"note"}
        assert all(value for key, value in row.items() if key not in optional), row
