"""``stress_words``: the whole-word stress table (docs/ir/o2i-ir-v1.md, 3.8.1)."""
import dataclasses
import json
import shutil
import subprocess
import unicodedata
from pathlib import Path

import pydantic
import pytest

from orthography2ipa import registry
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter
from orthography2ipa.json_loader import build_stress_rules
from orthography2ipa.schema import StressRulesModel
from orthography2ipa.stress import detect_stress

LUA = Path(__file__).resolve().parent.parent / "scripts" / "ir_lua_cli.lua"
TABLE = {"campus": 2, "internet": 1, "cônjuge": 2, "campus3": 3}


def fragment(table=TABLE):
    return {"ir_version": 1, "langs": ["pt-PT"], "stress": {"stress_words": table}}


def python_reading(word, *fragments):
    return Interpreter(layout.encode(build_ir("pt-PT", fragments=list(fragments)))).transcribe(word)


def lua_reading(word, tmp_path, *fragments):
    ir = tmp_path / "ir.json"
    ir.write_text(json.dumps(layout.encode(build_ir("pt-PT", fragments=list(fragments)))), encoding="utf-8")
    proc = subprocess.run(["luajit", str(LUA), str(ir), "1"], input=" ".join(str(ord(c)) for c in word) + "\n",
                          capture_output=True, text=True, check=True)
    return "".join(chr(int(x)) for x in proc.stdout.split())


# (input, reading on dev, reading with TABLE). The readings come from the ending rules
# of pt-PT: -s and -t end a word with final or penult stress; "cônjuge" has a written
# accent; "campus-internet" is a compound whose members are looked up one by one.
CASES = [
    ("campus", "kɐ̃ˈpuʃ", "ˈkɐ̃puʃ"),
    ("internet", "ĩˈtɛɾnɨt", "ĩtɨɾˈnɛt"),
    ("cônjuge", "ˈkõʒuʒɨ", "kõˈʒuʒɨ"),
    ("campus-internet", "kɐ̃ˌpuz ĩˈtɛɾnɨt", "ˌkɐ̃puz ĩtɨɾˈnɛt"),
    ("falar", "fɐˈlaɾ", "fɐˈlaɾ"),
]


@pytest.mark.parametrize("word, default, listed", CASES)
def test_a_listed_word_has_the_listed_stress(word, default, listed):
    assert python_reading(word) == default
    assert python_reading(word, fragment()) == listed


@pytest.mark.skipif(shutil.which("luajit") is None, reason="luajit is not installed")
@pytest.mark.parametrize("word, default, listed", CASES)
def test_the_lua_interpreter_gives_the_same_reading(word, default, listed, tmp_path):
    assert lua_reading(word, tmp_path) == default
    assert lua_reading(word, tmp_path, fragment()) == listed


def test_a_position_beyond_the_syllable_count_runs_the_normal_decision():
    # "campus" has 2 syllables: 3 does not apply.
    assert python_reading("campus", fragment({"campus": 3})) == "kɐ̃ˈpuʃ"


def test_a_key_in_any_case_or_normal_form_is_lowercase_nfc_in_the_ir():
    ir = build_ir("pt-PT", fragments=[fragment({"Campus": 2, unicodedata.normalize("NFD", "cônjuge"): 2})])
    assert ir["stress"]["words"] == [["campus", 2], ["cônjuge", 2]]
    assert python_reading("campus", fragment({"Campus": 2})) == "ˈkɐ̃puʃ"


def test_the_ir_has_no_words_field_without_a_table():
    assert "words" not in build_ir("pt-PT")["stress"]
    assert "words" not in build_ir("pt-PT", fragments=[fragment({})])["stress"]


def test_a_spec_stress_block_takes_the_table():
    spec = registry.get("pt-PT")
    spec = dataclasses.replace(spec, stress=dataclasses.replace(spec.stress, stress_words=(("campus", 2),)))
    ir = build_ir("pt-PT", spec=spec)
    assert ir["stress"]["words"] == [["campus", 2]]
    assert Interpreter(layout.encode(ir)).transcribe("campus") == "ˈkɐ̃puʃ"


def test_the_rules_engine_decision_reads_the_table():
    ending = {"final_stress_endings": ["s"]}
    listed = build_stress_rules({**ending, "stress_words": {"campus": 2}})
    assert detect_stress("campus", listed, ["cam", "pus"]) == 0
    assert detect_stress("campus", build_stress_rules(ending), ["cam", "pus"]) == 1


@pytest.mark.parametrize("bad", [0, -1, "2", 1.5, True, None])
def test_a_wrong_position_is_refused(bad):
    with pytest.raises(ValueError, match="stress_words"):
        build_stress_rules({"stress_words": {"campus": bad}})
    with pytest.raises(ValueError, match="stress_words"):
        build_ir("pt-PT", fragments=[fragment({"campus": bad})])
    with pytest.raises(pydantic.ValidationError):
        StressRulesModel(stress_words={"campus": bad})


@pytest.mark.parametrize("bad", [["campus"], {"": 1}, "campus"])
def test_a_wrong_table_is_refused(bad):
    with pytest.raises(ValueError, match="stress_words"):
        build_stress_rules({"stress_words": bad})


def test_two_keys_of_one_word_are_refused():
    with pytest.raises(ValueError, match="same word"):
        build_ir("pt-PT", fragments=[fragment({"campus": 2, "Campus": 1})])


def test_an_ipa_word_entry_wins_over_the_table():
    both = {**fragment({"campus": 2}), "words": {"campus": "kɐ̃ˈpuʃ"}}
    assert python_reading("campus", both) == "kɐ̃ˈpuʃ"
