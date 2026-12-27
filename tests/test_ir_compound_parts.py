"""``compound_parts``: a compound has the stress of its first part (docs/ir/o2i-ir-v1.md, 3.8.1)."""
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
          "final_stress_endings": ["ut", "al"], "penult_stress_endings": ["alen"], "stress_words": {"kabel": 1, "potikal": 2, "bel": 1},
          "compound_parts": ["kal", "tikal", "malen", "fonal", "ibal"], "compound_links": ["s"],
          "diphthongs": ["ui"], "neutral_endings": {"es": [""]}}
CASES = [
    ("kal", 0),          # a second part alone is no compound
    ("minutkal", 1),     # an ending list knows the first part
    ("kabelkal", 1),     # the first part is a listed word
    ("minutskal", 1),    # the link is removed
    ("pimokal", 0),      # no table knows the first part: its default, not the ending of the second part
    ("bepimokal", 1),    # the default of the first part steps over a prefix
    ("minutkalkal", 1),  # the first part is a compound
    ("minuttikal", 1),   # the longest second part applies
    ("potikal", 1),      # a listed word comes first
    ("pimokél", 2),      # a written accent comes first
    ("bemalen", 1),      # a prefix is no first part: the ending list applies
    ("stkal", 0),        # a first part needs a vowel letter
    ("bestikal", 2),     # a prefix and consonants are no first part
    ("belkal", 0),       # but a listed word is
    ("puibal", 1),       # a digraph is not divided
    ("total", 1),        # no second part: the ending list applies
]


def ir():
    fragment = {"ir_version": 1, "langs": ["pt-PT"], "stress": STRESS}
    return layout.encode(build_ir("pt-PT", fragments=[fragment]))


@pytest.mark.parametrize("word, index", CASES)
def test_the_stress_of_the_first_part(word, index):
    interpreter = Interpreter(ir())
    syllables = interpreter.syllables(word)
    assert interpreter.detect_stress(word, syllables) == index
    assert detect_stress(word, build_stress_rules(STRESS), syllables) == index


@pytest.mark.parametrize("word, second", [
    ("minutkal", (2, 2)),
    ("kabelfonal", (2, 3)),     # the ending list knows the second part
    ("kabelfonales", (2, 3)),   # an inflected compound has the second part of its base
    ("fonal", None),            # the part alone is no compound
    ("bemalen", None),          # a prefix is no first part
])
def test_the_second_part_keeps_the_stress_that_it_has_as_a_word(word, second):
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


@pytest.mark.parametrize("key", ["compound_parts", "compound_links"])
@pytest.mark.parametrize("bad", ["x", [""], [1]])
def test_a_wrong_list_is_refused(key, bad):
    with pytest.raises(ValueError, match=key):
        build_stress_rules({key: bad})


def test_the_field_needs_spec_version_1_4():
    assert layout.min_spec_version(ir()) == "1.4"
    assert "compounds" not in build_ir("es-ES")["stress"]
