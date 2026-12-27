"""The word-list guard fails on each way to put words in a spec."""
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("check_word_lists", ROOT / "scripts" / "check_word_lists.py")
guard = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(guard)

LIMITS = {"ratchet": ["it"], "cap": {"*": 3, "word_exceptions": 5},
          "limits": {"it": {"word_exceptions": 2, "stress.stress_words": 1, "allophone_rules.word": 2}}}
SPEC = {"code": "it", "name": "Italian", "word_exceptions": {"a": "a", "b": "b"},
        "stress": {"stress_words": {"c": 1}, "default_position": -2},
        "allophone_rules": [{"id": "R", "word": ["d"]}, {"id": "S", "word": ["e"], "preceded_by_grapheme": ["f", "g"]}]}


def _problems(spec, code="it"):
    return guard.over({code: guard.count(spec)}, LIMITS)


def test_the_counts():
    assert guard.count(SPEC) == {"allophone_rules.word": 2, "stress.stress_words": 1, "word_exceptions": 2}
    assert _problems(SPEC) == []


@pytest.mark.parametrize("change", [
    {"word_exceptions": {"a": "a", "b": "b", "c": "c"}},
    {"stress": {"stress_words": {"c": 1, "d": 2}}},
    {"stress": {"compound_parts": ["casa"]}},
    {"stress": {"neutral_endings": {"ome": ["oom"]}}},
    {"allophone_rules": [{"id": "R", "word": ["d"]}, {"id": "S", "word": ["e"]}, {"id": "T", "word": ["f"]}]},
    {"composition": {"first": [{"element": "auto", "stems": ["salone"]}]}},
    {"a_new_field": ["casa"]},
    {"a_new_table": {"casa": 1}},
    {"stress": {"a_new_table": {"casa": 1}}},
])
def test_one_more_word_fails_in_any_field(change):
    assert _problems({**SPEC, **change})


def test_a_move_to_another_field_or_dialect_fails():
    moved = {**SPEC, "word_exceptions": {}, "stress": {"stress_words": {"a": 1, "b": 1, "c": 1}}}
    assert _problems(moved)
    assert _problems({"code": "it-IT-x-new", "word_exceptions": {"a": "a"}}, "it-IT-x-new")


def test_another_language_has_a_cap():
    row = {str(i): "a" for i in range(5)}
    assert not _problems({"code": "fi", "word_exceptions": row}, "fi")
    assert _problems({"code": "fi", "word_exceptions": {**row, "x": "a"}}, "fi")
    assert _problems({"code": "fi", "a_new_field": ["a", "b", "c", "d"]}, "fi")


@pytest.mark.parametrize("new", [
    {**LIMITS, "ratchet": []},
    {**LIMITS, "cap": {"*": 3, "word_exceptions": 6}},
    {**LIMITS, "limits": {"it": {**LIMITS["limits"]["it"], "word_exceptions": 3}}},
    {**LIMITS, "limits": {**LIMITS["limits"], "it-IT": {"word_exceptions": 1}}},
    {**LIMITS, "limits": {**LIMITS["limits"], "fi": {"word_exceptions": 9}}},
])
def test_a_limit_never_rises(new):
    assert guard.raised(LIMITS, new)


def test_a_limit_can_go_down():
    assert guard.raised(LIMITS, guard.lowered(LIMITS, {"it": {"word_exceptions": 1}})) == []


def test_the_specs_are_inside_the_limits():
    limits = json.loads((ROOT / guard.LIMITS).read_text(encoding="utf-8"))
    assert guard.over(guard.counts(), limits) == []
