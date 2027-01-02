"""The word-list guard fails on each way to put words in a spec."""
import importlib.util
import json
import subprocess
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
    {"graphemes": {"casa": ["kaza"]}},
    {"positional_graphemes": {"casa": {"word_initial": ["kaza"]}}},
    {"composition": {"first": [{"element": "auto"}]}},
    {"a_new_list": [{"word": "casa", "ipa": "kaza"}]},
    {"sandhi_rules": [{"id": "S", "left_spelling": "^(?:casa|cosa)$"}]},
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


def test_a_row_of_zero_stays_outside_the_ratchet():
    old = {**LIMITS, "limits": {"ie": {"stress.final_stress_endings": 40}}}
    new = guard.lowered(old, {})
    assert new["limits"] == {"ie": {"stress.final_stress_endings": 0}}
    assert guard.raised(old, new) == []


def test_a_removal_needs_a_lower_limit():
    found = {"it": guard.count({**SPEC, "word_exceptions": {"a": "a"}})}
    assert guard.slack(found, LIMITS) and not guard.slack(found, guard.lowered(LIMITS, found))


def test_letters_of_a_spelling_are_not_words():
    spec = {"code": "it", "graphemes": {"sch": ["sk"], "gli": ["ʎ"]}, "sandhi_rules": [{"id": "S", "left_spelling": "a$"}]}
    assert guard.count(spec) == {}


def test_onsets_are_sounds():
    assert guard.count({"stress": {"onset_clusters": ["pl"], "mark_onsets": ["pj"]}}) == {}


def test_the_sounds_of_a_suffix_after_an_apostrophe_are_no_words():
    assert guard.count({"apostrophe_suffixes": {"s": "s", "tjes": "tjəs"}}) == {}
    assert guard.count({"apostrophe_suffixes": {"s": "s", "homme": "ɔm"}}) == {"apostrophe_suffixes.long": 1}


def test_an_unknown_base_fails():
    with pytest.raises(subprocess.CalledProcessError):
        guard.at_ref("no-such-ref")


def test_the_specs_are_inside_the_limits():
    limits = guard.joint(json.loads((ROOT / guard.LIMITS).read_text(encoding="utf-8")))
    found = guard.counts(limits.get("closed", {}))
    assert guard.over(found, limits) + guard.slack(found, limits) == []


def test_the_ending_lists_count_together():
    """An ending can move between the three lists, and their sum cannot rise."""
    old = {**LIMITS, "limits": {"it": {"stress.final_stress_endings": 1, "stress.penult_stress_endings": 2}}}
    limits = guard.joint(old)
    assert limits["limits"] == {"it": {"stress.endings": 3}}
    assert guard.joint(limits) == limits
    found = {"it": guard.count({"code": "it", "stress": {"final_stress_endings": ["a", "b"],
                                                         "antepenult_stress_endings": ["c"]}})}
    assert found == {"it": {"stress.endings": 3}}
    assert guard.over(found, limits) + guard.slack(found, limits) == []
    more = {"it": guard.count({"code": "it", "stress": {"final_stress_endings": ["a", "b", "c", "d"]}})}
    assert guard.over(more, limits)
    assert guard.raised(limits, {**limits, "limits": {"it": {"stress.endings": 4}}})


CLOSED = {"it": [{"class": "numerals", "source": "a grammar", "words": ["sei", "venti"]}]}


def test_the_words_of_a_closed_class_are_not_counted():
    spec = {"stress": {"stress_words": {"ventisei": 1, "venti": 2, "ventina": 2, "tavola": 3}}}
    assert guard.count(spec) == {"stress.stress_words": 4}
    assert guard.count(spec, guard.closed_words(CLOSED, "it-IT")) == {"stress.stress_words": 2}
    assert guard.count(spec, guard.closed_words(CLOSED, "nl-NL")) == {"stress.stress_words": 4}


def test_a_word_of_a_closed_class_is_no_pattern():
    closed = {"it": [{"class": "all", "source": "none", "words": [".*"]}]}
    assert guard.count(SPEC, guard.closed_words(closed, "it")) == guard.count(SPEC)


def run_main(tmp_path, monkeypatch, spec, limits, base):
    (tmp_path / "it.json").write_text(json.dumps(spec), encoding="utf-8")
    path = tmp_path / "limits.txt"
    path.write_text(json.dumps(limits), encoding="utf-8")
    monkeypatch.setattr(guard, "DATA", tmp_path)
    monkeypatch.setattr(guard, "at_ref", lambda ref: base)
    monkeypatch.setattr("sys.argv", ["check", "--base", "dev", "--limits", str(path)])
    return guard.main()


def test_a_closed_class_leaves_no_free_place_for_another_word(tmp_path, monkeypatch):
    with_class = {**LIMITS, "closed": CLOSED}
    numeral = {**SPEC, "word_exceptions": {"a": "a", "venti": "b"}}
    assert run_main(tmp_path, monkeypatch, SPEC, with_class, with_class) == 0
    assert run_main(tmp_path, monkeypatch, numeral, with_class, with_class) == 1  # the limit must go down
    more = {**SPEC, "word_exceptions": {"a": "a", "b": "b", "venti": "b"}}
    assert run_main(tmp_path, monkeypatch, more, with_class, with_class) == 0


def test_a_class_and_its_use_do_not_go_in_together(tmp_path, monkeypatch):
    more = {**SPEC, "word_exceptions": {"a": "a", "b": "b", "venti": "b"}}
    assert run_main(tmp_path, monkeypatch, more, {**LIMITS, "closed": CLOSED}, LIMITS) == 1


def test_each_closed_class_names_its_source():
    closed = json.loads((ROOT / guard.LIMITS).read_text(encoding="utf-8")).get("closed", {})
    assert all(part["class"] and part["source"] and part["words"] for classes in closed.values() for part in classes)
