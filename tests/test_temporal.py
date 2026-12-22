"""Tests for temporal distance metrics and TimeSpan data model."""
from __future__ import annotations

import pytest

from orthography2ipa.distance import weighted_full_distance
from orthography2ipa.types import LanguageSpec, TimeSpan


# ─────────────────────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────────────────────

def _make_spec(code: str, start: int, end: int | None = None) -> LanguageSpec:
    """Minimal LanguageSpec with only timespan set."""
    return LanguageSpec(
        code=code,
        name=code,
        family="Test",
        script="Latin",
        graphemes={},
        allophones={},
        timespan=TimeSpan(start_year=start, end_year=end),
    )


def _make_spec_no_timespan(code: str = "xx") -> LanguageSpec:
    return LanguageSpec(
        code=code,
        name=code,
        family="Test",
        script="Latin",
        graphemes={},
        allophones={},
        timespan=None,
    )


# ─────────────────────────────────────────────────────────────────────────────
# TimeSpan dataclass
# ─────────────────────────────────────────────────────────────────────────────

class TestTimeSpan:
    def test_historical(self):
        ts = TimeSpan(start_year=450, end_year=1150)
        assert ts.start_year == 450
        assert ts.end_year == 1150

    def test_living(self):
        ts = TimeSpan(start_year=1500, end_year=None)
        assert ts.end_year is None

    def test_bce(self):
        ts = TimeSpan(start_year=-500, end_year=200)
        assert ts.start_year == -500

    def test_frozen(self):
        ts = TimeSpan(start_year=1000, end_year=1200)
        with pytest.raises((AttributeError, TypeError)):
            ts.start_year = 999  # type: ignore[misc]


# ─────────────────────────────────────────────────────────────────────────────
# weighted_full_distance() with temporal component
# ─────────────────────────────────────────────────────────────────────────────

class TestWeightedFullDistanceTemporal:
    def test_default_temporal_weight_zero_backward_compat(self):
        """w_temporal=0 (default) must reproduce pre-temporal behaviour."""
        from orthography2ipa.json_loader import load_json_spec
        fy = load_json_spec("fy")
        nds = load_json_spec("nds")
        wd = weighted_full_distance(fy, nds)
        # temporal field present but weight=0 → combined identical to old formula
        assert wd.temporal is not None  # data present
        assert wd.weights[4] == 0.0    # w_temporal

    def test_temporal_weight_changes_combined(self):
        from orthography2ipa.json_loader import load_json_spec
        ang = load_json_spec("ang")
        nds = load_json_spec("nds")
        wd_no_temp = weighted_full_distance(ang, nds, w_temporal=0.0)
        wd_with_temp = weighted_full_distance(ang, nds, w_temporal=0.3)
        assert wd_with_temp.combined != pytest.approx(wd_no_temp.combined)

    def test_temporal_none_when_data_missing(self):
        """Languages without timespan produce temporal=None, w_temporal excluded."""
        from orthography2ipa.json_loader import load_json_spec
        # Find two languages without timespan
        from orthography2ipa.json_loader import load_all_json_specs
        specs = load_all_json_specs()
        no_ts = [s for s in specs.values() if s.timespan is None]
        if len(no_ts) < 2:
            pytest.skip("Not enough languages without timespan for this test")
        a, b = no_ts[0], no_ts[1]
        wd = weighted_full_distance(a, b, w_temporal=0.2)
        assert wd.temporal is None

    def test_weights_tuple_length_five(self):
        from orthography2ipa.json_loader import load_json_spec
        fy = load_json_spec("fy")
        nds = load_json_spec("nds")
        wd = weighted_full_distance(fy, nds)
        assert len(wd.weights) == 5


# ─────────────────────────────────────────────────────────────────────────────
# JSON round-trip
# ─────────────────────────────────────────────────────────────────────────────

class TestJsonRoundTrip:
    def test_ang_timespan_loaded(self):
        from orthography2ipa.json_loader import load_json_spec
        ang = load_json_spec("ang")
        assert ang.timespan is not None
        assert ang.timespan.start_year == 450
        assert ang.timespan.end_year == 1150

    def test_fy_living_timespan(self):
        from orthography2ipa.json_loader import load_json_spec
        fy = load_json_spec("fy")
        assert fy.timespan is not None
        assert fy.timespan.end_year is None

    def test_gem_bce_timespan(self):
        from orthography2ipa.json_loader import load_json_spec
        gem = load_json_spec("gem")
        assert gem.timespan is not None
        assert gem.timespan.start_year < 0  # BCE
