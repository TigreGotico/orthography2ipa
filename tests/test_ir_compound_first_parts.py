"""``compound_first_parts``: a listed word that begins a compound gives it its stress (docs/ir/o2i-ir-v1.md, 3.8.1)."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter
from orthography2ipa.json_loader import build_stress_rules
from orthography2ipa.stress import detect_stress

LUA = Path(__file__).resolve().parent.parent / "scripts" / "ir_lua_cli.lua"
STRESS = {"default_position": 1, "unstressed_prefixes": ["be"], "schwa_rimes": ["en"], "marked_vowels": ["é"],
          "final_stress_endings": ["al"], "penult_stress_endings": ["eren"], "stress_words": {"taminegal": 1},
          "compound_parts": ["nekal", "kal", "lamo"], "compound_links": ["s"],
          "compound_first_parts": {"tamine": 2, "taminepo": 4, "bemota": 3}, "derivation_endings": ["eren", "ismo"]}
CASES = [
    ("tamine", 0),        # the first part alone is no compound
    ("taminekal", 1),     # not tami + nekal, although nekal is a second part
    ("taminefudo", 1),    # the second part is in no list
    ("tamineslamo", 1),   # with a link
    ("taminepokal", 3),   # the longest first part applies
    ("tamineka", 0),      # a second part has three letters or more
    ("taminestr", 0),     # and a vowel letter
    ("tamineeren", 3),    # a derivation: the ending list applies
    ("taminegal", 3),     # a listed word comes first
    ("taminefudé", 4),    # a written accent comes first
    ("bemotafudo", 2),    # a prefix does not stop the test
]


def ir():
    return layout.encode(build_ir("pt-PT", fragments=[{"ir_version": 1, "langs": ["pt-PT"], "stress": STRESS}]))


@pytest.mark.parametrize("word, index", CASES)
def test_the_stress_of_a_listed_first_part(word, index):
    interpreter = Interpreter(ir())
    syllables = interpreter.syllables(word)
    assert interpreter.detect_stress(word, syllables) == index
    assert detect_stress(word, build_stress_rules(STRESS), syllables) == index


@pytest.mark.parametrize("word, second", [
    ("taminekal", (3, 3)),    # the listed second part that does not begin in the first part
    ("taminefudo", None),     # no list knows where the second part begins
])
def test_the_second_part_begins_after_the_first(word, second):
    interpreter = Interpreter(ir())
    syllables = interpreter.syllables(word)
    assert interpreter._second_part(word, syllables, interpreter.detect_stress(word, syllables)) == second


@pytest.mark.skipif(shutil.which("luajit") is None, reason="luajit is not installed")
def test_the_lua_interpreter_gives_the_same_readings(tmp_path):
    path = tmp_path / "ir.json"
    path.write_text(json.dumps(ir()), encoding="utf-8")
    stdin = "".join(" ".join(str(ord(c)) for c in word) + "\n" for word, _ in CASES)
    proc = subprocess.run(["luajit", str(LUA), str(path), "1"], input=stdin, capture_output=True, text=True, check=True)
    lines = ["".join(chr(int(x)) for x in line.split()) for line in proc.stdout.split("\n")[:-1]]
    interpreter = Interpreter(ir())
    assert lines == [interpreter.transcribe(word) for word, _ in CASES]


@pytest.mark.parametrize("bad", ["x", {"": 1}, {"a": 0}, {"a": True}, ["a"]])
def test_a_wrong_table_is_refused(bad):
    with pytest.raises(ValueError, match="compound_first_parts"):
        build_stress_rules({"compound_first_parts": bad})


def test_the_field_needs_spec_version_1_5():
    assert layout.min_spec_version(ir()) == "1.5"
    assert "first_parts" not in build_ir("es-ES")["stress"]
