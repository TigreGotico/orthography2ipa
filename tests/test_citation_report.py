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
    assert all(totals[s] > 0 for s in report.STATES if s != "partial")
    for state in report.STATES:
        assert totals[state] == sum(c[state] for c in COMMITTED["specs"].values())
    assert set(totals) == set(report.STATES)


@pytest.mark.parametrize("spec_code", sorted(COMMITTED["specs"]))
def test_uncited_rules_never_rise(spec_code):
    """New rules must carry a citation: unsourced + inferred + partial stays at or below the committed count."""
    now = FRESH["specs"].get(spec_code, dict.fromkeys(report.STATES, 0))
    was = COMMITTED["specs"][spec_code]
    weak = ("unsourced", "inferred", "partial")
    assert sum(now[k] for k in weak) <= sum(was[k] for k in weak)


def test_new_spec_with_uncited_rules_is_refused():
    assert set(FRESH["specs"]) <= set(COMMITTED["specs"])


_NAMES = report.source_names({"sources": [
    {"id": "wright1896_hamza", "author": "Wright, W.", "title": "A Grammar of the Arabic Language"},
    {"id": "ao1990_base18", "author": "Academia", "title": "Acordo Ortográfico"},
]})


@pytest.mark.parametrize(
    "rule, expected",
    [
        ({"notes": "Wright 1896, §6, p. 9: long vowels."}, "cited"),
        ({"notes": "Wright 1896 describes this."}, "inferred"),
        ({"notes": "UNSOURCED: Wright 1896 p. 9"}, "unsourced"),
        ({"notes": "Backs the vowel."}, "unsourced"),
        ({"notes": "Backs the vowel.", "citation_status": "cited"}, "cited"),
        ({"notes": "Wright p. 9", "citation_status": "inferred"}, "inferred"),
        ({"notes": "Backs the vowel.", "citation_status": "partial"}, "partial"),
        ({"notes": "Backs it.", "source_id": "wright1896_hamza", "locator": "p. 9"}, "cited"),
        ({"notes": "Backs it.", "source_id": "wright1896_hamza"}, "unsourced"),
        # Year-colon-page and tight page forms.
        ({"notes": "Wright 2004: 111-116"}, "cited"),
        ({"notes": "Wright 1913: 161, 329-331"}, "cited"),
        ({"notes": "Wright 2023:59"}, "cited"),
        ({"notes": "Wright, p.1335"}, "cited"),
        ({"notes": "Wright (1925: 46)"}, "cited"),
        ({"notes": "Wright 2013 states (fn. 7) that the glide is a transition"}, "cited"),
        ({"notes": "Wright 1896. No source read gives this vowel for the variety."}, "unsourced"),
        ({"notes": "Wright (1978), JIPA 8(1-2):80, records it"}, "cited"),
        # Negatives: a bare year, a time, a ratio are no locator.
        ({"notes": "Wright 2004"}, "inferred"),
        ({"notes": "Wright, spoken at 10:30"}, "inferred"),
        ({"notes": "Wright, a 3:2 ratio"}, "inferred"),
        # Source named by id, id head or title, not only by surname.
        ({"notes": "AO1990 Base III lists x"}, "cited"),
        ({"notes": "The Acordo Ortográfico lists x"}, "inferred"),
        ({"notes": "Portugal lists x, p. 4"}, "unsourced"),
        # No-citation wording.
        ({"notes": "NO citation could be retrieved; Wright is not obtainable."}, "unsourced"),
        ({"notes": "Not asserted. Wright 1896 §6, p. 9 gives the parent rule."}, "inferred"),
        ({"notes": "Wright 1896 §6, p. 9. No source states this rule for the variety."}, "inferred"),
        ({"notes": "Wright 1896, p. 231 (edition 1970 not consulted)."}, "cited"),
    ],
)
def test_derivation(rule, expected):
    assert report.rule_status(rule, _NAMES) == expected


@pytest.mark.parametrize(
    "code, rule_id, expected",
    [
        # Cites Alshammari 2026 §V p.1337 and Mahzari 2023 Table 4 p.803, but also says "no source attests"
        # a side detail; a regex cannot read the sentence scope, so the derivation gives "inferred".
        ("ars-SA", "NAJD_AFFRIC_G_BEFORE", "inferred"),
        # Cites Recasens 1993 §4 and Wheeler 2005 §10.4; "no source reports a variety" is a side clause (same limit).
        ("ca-x-medieval", "CA_NASAL_LABIODENTAL", "inferred"),
        # NOT ASSERTED for this creole; only the lexifier's source (Hualde 2005 ch. 9) has a locator.
        ("cbk-PH", "ES_TRILL_AFTER_CORONAL", "inferred"),
        # "no source describes velarization for Santome"; the only locator backs the coda inventory.
        ("cri", "PT_CODA_L_DARK", "inferred"),
        # NO citation retrieved: the named works are not obtainable and carry no locator.
        ("yo", "YO_NASAL_AFTER_NASAL_ONSET_I_MID", "unsourced"),
        # Names AO1990 Base III and a word list; no page.
        ("pt-PT", "PT_X_KS", "cited"),
    ],
)
def test_rules_read_by_hand(code, rule_id, expected):
    spec = json.loads((report.DATA_DIR / f"{code}.json").read_text(encoding="utf-8"))
    rule = next(r for key in report.RULE_KEYS for r in spec.get(key, ()) if r["id"] == rule_id)
    assert report.rule_status(rule, report.source_names(spec)) == expected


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


def test_schema_accepts_partial():
    model = LanguageSpecModel.model_validate(_spec(citation_status="partial"))
    assert model.allophone_rules[0].citation_status == "partial"


def test_schema_rejects_cited_without_source_id():
    with pytest.raises(ValueError, match="needs a source_id"):
        LanguageSpecModel.model_validate(_spec(citation_status="cited"))


def test_schema_rejects_unknown_status():
    with pytest.raises(ValueError):
        LanguageSpecModel.model_validate(_spec(citation_status="maybe"))


def test_docs_page_prints_the_committed_totals():
    page = (_ROOT / "docs" / "specs" / "citations.md").read_text(encoding="utf-8")
    totals = COMMITTED["totals"]
    for state in report.STATES:
        assert f"| `{state}` | {totals[state]:,} |" in page
    assert f"| Total | {sum(totals.values()):,} |" in page
