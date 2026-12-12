"""`quality: production` is earned by a trusted board row.

A production spec needs a row in benchmarks/results.json for its code, on an
`expert-human` or `lexicon-derived` gold, with n >= 500 and PER at or under the
deep-orthography ceiling (docs/specs/quality_tiers.md). Crowd-scraped,
machine-generated, competitor-derived, LLM and corrections-overlay rows cannot
certify production.
"""
import json
import os
import pathlib
import sys
import warnings

import pytest

from orthography2ipa import get
from orthography2ipa.types import QualityTier

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from benchmark import CORRECTED_DATASETS  # noqa: E402

ROOT = pathlib.Path(__file__).parent.parent
MIN_N = 500
DEEP_PER_CEILING = 0.25
SHALLOW_PER_CEILING = 0.15
# The shallow orthographies that docs/specs/quality_tiers.md lists in
# "The PER threshold". Every other spec gets the deep ceiling.
SHALLOW_CODES = frozenset({"es-ES", "fi", "eo"})
CERTIFYING_TIERS = frozenset({"expert-human", "lexicon-derived"})

RESULTS = json.loads((ROOT / "benchmarks" / "results.json").read_text(encoding="utf-8"))
DATA = ROOT / "orthography2ipa" / "data"
PRODUCTION_CODES = sorted(
    p.stem for p in DATA.glob("*.json")
    if json.loads(p.read_text(encoding="utf-8")).get("quality") == "production")

_resolved = {}


def _spec_code(tag):
    if tag not in _resolved:
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                _resolved[tag] = get(tag).code
        except Exception:
            _resolved[tag] = None
    return _resolved[tag]


def per_ceiling(code):
    return SHALLOW_PER_CEILING if code in SHALLOW_CODES else DEEP_PER_CEILING


def certifying_rows(code, rows=RESULTS):
    """Rows that can certify `production` for the spec `code`."""
    return [
        r for r in rows
        if (r["lang"] == code or _spec_code(r["lang"]) == code)
        and r.get("provenance") in CERTIFYING_TIERS
        and r["dataset"] not in CORRECTED_DATASETS
        and r["n"] >= MIN_N
        and r["per"] <= per_ceiling(code)
    ]


def _row(dataset, provenance, n, per, lang="pt-PT"):
    return {"lang": lang, "dataset": dataset, "provenance": provenance, "n": n, "per": per}


@pytest.mark.parametrize("provenance,n,per,certifies", [
    ("expert-human", 500, 0.25, True),
    ("lexicon-derived", 500, 0.25, True),
    ("expert-human", 499, 0.01, False),
    ("lexicon-derived", 5000, 0.2501, False),
    ("crowd-scraped", 5000, 0.01, False),
    ("lexicon-unverified", 5000, 0.01, False),
    ("machine-generated", 5000, 0.01, False),
    ("epitran-derived", 5000, 0.01, False),
    ("espeak-derived", 5000, 0.01, False),
    ("llm-corrected", 5000, 0.01, False),
    ("lupo-derived", 5000, 0.01, False),
])
def test_rule_on_literal_rows(provenance, n, per, certifies):
    rows = [_row("some_gold", provenance, n, per)]
    assert bool(certifying_rows("pt-PT", rows)) is certifies


@pytest.mark.parametrize("code,per,certifies", [
    ("fi", 0.15, True),
    ("fi", 0.1501, False),
    ("es-ES", 0.15, True),
    ("es-ES", 0.1501, False),
    ("eo", 0.1501, False),
    ("eo", 0.15, True),
    ("pt-BR", 0.1501, True),
    ("pt-BR", 0.25, True),
    ("pt-BR", 0.2501, False),
])
def test_ceiling_depends_on_orthography_depth(code, per, certifies):
    rows = [_row("some_gold", "lexicon-derived", 1000, per, lang=code)]
    assert bool(certifying_rows(code, rows)) is certifies


def test_overlay_row_never_certifies():
    rows = [_row("portuguese_unified_corrected", "lexicon-derived", 9000, 0.1)]
    assert certifying_rows("pt-PT", rows) == []


def test_production_specs_checked():
    print("production specs checked:", ", ".join(PRODUCTION_CODES))
    assert PRODUCTION_CODES


@pytest.mark.parametrize("code", PRODUCTION_CODES)
def test_production_tier_is_earned(code):
    assert get(code).quality is QualityTier.PRODUCTION
    rows = certifying_rows(code)
    seen = [(r["lang"], r["dataset"], r["provenance"], r["n"], r["per"])
            for r in RESULTS if r["lang"] == code or _spec_code(r["lang"]) == code]
    assert rows, (
        f"{code} is production but no row on an expert-human or lexicon-derived "
        f"gold has n >= {MIN_N} and PER <= {per_ceiling(code)}. Rows: {seen}")


@pytest.mark.parametrize("board", ["results.json", "results_ci_sample.json"])
def test_board_quality_tier_equals_spec_quality(board):
    rows = json.loads((ROOT / "benchmarks" / board).read_text(encoding="utf-8"))
    stale = []
    for r in rows:
        code = _spec_code(r["lang"])
        want = get(code).quality.value if code else None
        if r["quality_tier"] != want:
            stale.append((r["lang"], r["dataset"], r["quality_tier"], want))
    assert stale == []


def test_lexicon_unverified_gates_but_never_certifies():
    from benchmark import RELIABILITY_TIERS, can_gate_promotion

    tier = "lexicon-unverified"
    assert can_gate_promotion(tier) is True
    assert tier not in CERTIFYING_TIERS
    at = RELIABILITY_TIERS.index(tier)
    assert RELIABILITY_TIERS[at - 1] == "crowd-scraped"
    assert RELIABILITY_TIERS[at + 1] == "machine-generated"
