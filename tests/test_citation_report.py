"""The citation status report: committed file, derivation and ratchet."""
import importlib.util
import json
from pathlib import Path

import pytest

from orthography2ipa.schema import LanguageSpecModel

_ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("citation_report", _ROOT / "scripts" / "citation_report.py")
report = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(report)

COMMITTED = json.loads(report.OUT.read_text(encoding="utf-8"))
FRESH = report.compute()


def test_committed_report_matches_fresh_computation():
    assert COMMITTED == FRESH
    assert report.OUT.read_text(encoding="utf-8") == report.render(FRESH)


def test_totals_are_positive_and_add_up():
    totals = COMMITTED["totals"]
    assert all(totals[s] > 0 for s in report.STATES)
    for state in report.STATES:
        assert totals[state] == sum(c[state] for c in COMMITTED["specs"].values())


@pytest.mark.parametrize("spec_code", sorted(COMMITTED["specs"]))
def test_uncited_rules_never_rise(spec_code):
    """New rules must carry a citation: unsourced + inferred stays at or below the committed count."""
    now = FRESH["specs"].get(spec_code, dict.fromkeys(report.STATES, 0))
    was = COMMITTED["specs"][spec_code]
    assert now["unsourced"] + now["inferred"] <= was["unsourced"] + was["inferred"]


def test_new_spec_with_uncited_rules_is_refused():
    assert set(FRESH["specs"]) <= set(COMMITTED["specs"])


@pytest.mark.parametrize(
    "rule, expected",
    [
        ({"notes": "Wright 1896, §6, p. 9: long vowels."}, "cited"),
        ({"notes": "Wright 1896 describes this."}, "inferred"),
        ({"notes": "UNSOURCED: Wright 1896 p. 9"}, "unsourced"),
        ({"notes": "Backs the vowel."}, "unsourced"),
        ({"notes": "Backs the vowel.", "citation_status": "cited"}, "cited"),
        ({"notes": "Wright p. 9", "citation_status": "inferred"}, "inferred"),
    ],
)
def test_derivation(rule, expected):
    assert report.rule_status(rule, ["wright1896_hamza", "Wright"]) == expected


def test_arabic_worked_example_has_explicit_fields():
    ar = json.loads((report.DATA_DIR / "ar.json").read_text(encoding="utf-8"))
    rules = {r["id"]: r for r in ar["allophone_rules"]}
    for rid in ("AR_LONG_I_AFTER_VOWELLED_GLIDE", "AR_LONG_U_AFTER_VOWELLED_GLIDE"):
        rule = rules[rid]
        assert (rule["source_id"], rule["locator"], rule["citation_status"]) == (
            "wright1896_hamza", "vol. I, §6, p. 9", "cited")
    assert "Wright, A Grammar of the Arabic Language, 3rd ed., vol. I, §6, p. 9" in rules[rid]["notes"]


def _spec(**rule):
    return {
        "code": "xx", "name": "X", "script": "Latin",
        "graphemes": {"a": ["a"]}, "allophones": {"a": ["a"]},
        "sources": [{"id": "s1", "author": "A", "year": 2000, "title": "T"}],
        "allophone_rules": [{"id": "R", "phonemes": ["a"], "surface": "b", **rule}],
    }


def test_schema_accepts_citation_fields():
    model = LanguageSpecModel.model_validate(
        _spec(source_id="s1", locator="p. 46", citation_status="cited"))
    assert model.allophone_rules[0].locator == "p. 46"


def test_schema_rejects_unknown_source_id():
    with pytest.raises(ValueError, match="source_id 'nope'"):
        LanguageSpecModel.model_validate(_spec(source_id="nope"))


def test_schema_rejects_unknown_status():
    with pytest.raises(ValueError):
        LanguageSpecModel.model_validate(_spec(citation_status="maybe"))


def test_docs_page_prints_the_committed_totals():
    page = (_ROOT / "docs" / "specs" / "citations.md").read_text(encoding="utf-8")
    totals = COMMITTED["totals"]
    for state in report.STATES:
        assert f"| `{state}` | {totals[state]:,} |" in page
    assert f"| Total | {sum(totals.values()):,} |" in page
