"""The stress part of a plugin fragment (docs/ir/o2i-ir-v1.md, 3.5.2): each key replaces the spec's key."""
import copy
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from orthography2ipa import registry
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter

HERE = Path(__file__).resolve().parent
LUA = HERE.parent / "scripts" / "ir_lua_cli.lua"
FRAGMENT = json.loads((HERE / "data" / "ir_fragment_stress.json").read_text(encoding="utf-8"))
PT_BLOCK = json.loads((HERE.parent / "orthography2ipa" / "data" / "pt-PT.json").read_text(encoding="utf-8"))["stress"]


def fragment(**stress):
    return {"ir_version": 1, "langs": ["pt-PT"], "stress": stress}


def _lua(doc, text, tmp_path):
    ir = tmp_path / "ir.json"
    ir.write_text(json.dumps(doc), encoding="utf-8")
    proc = subprocess.run(["luajit", str(LUA), str(ir), "1"], input=" ".join(str(ord(c)) for c in text) + "\n",
                          capture_output=True, text=True, check=True)
    return "".join(chr(int(x)) for x in proc.stdout.split())


def python_reading(word, *fragments, code="pt-PT"):
    return Interpreter(layout.encode(build_ir(code, fragments=list(fragments)))).transcribe(word)


# (word, spec reading, reading with FRAGMENT); the fragment drops "mente" from the
# noncohering suffixes (no secondary stress) and the final stress of -z.
CASES = [
    ("rapidamente", "ʁɐˌpidɐˈmẽtɨ", "ʁɐpidɐˈmẽtɨ"),
    ("feliz", "fɨˈliʃ", "ˈfɛliʃ"),
    ("falar", "fɐˈlaɾ", "fɐˈlaɾ"),
    ("casa", "ˈkazɐ", "ˈkazɐ"),
]


@pytest.mark.parametrize("word, spec, with_fragment", CASES)
def test_the_fragment_changes_the_stress_of_the_word(word, spec, with_fragment):
    assert python_reading(word) == spec
    assert python_reading(word, FRAGMENT) == with_fragment


@pytest.mark.skipif(shutil.which("luajit") is None, reason="luajit is not installed")
@pytest.mark.parametrize("word, spec, with_fragment", CASES)
def test_the_lua_interpreter_reads_the_same_stress(word, spec, with_fragment, tmp_path):
    assert _lua(layout.encode(build_ir("pt-PT")), word, tmp_path) == spec
    assert _lua(layout.encode(build_ir("pt-PT", fragments=[FRAGMENT])), word, tmp_path) == with_fragment


def test_a_key_the_fragment_names_replaces_the_spec_value_as_a_whole():
    # The spec list has "z" and "u"; the fragment list has neither, and no row is merged.
    only = fragment(final_stress_endings=["r", "l", "x", "i"])
    assert python_reading("feliz", only) == "ˈfɛliʃ"
    assert python_reading("tabu", only) == "ˈtabu"
    assert python_reading("falar", only) == "fɐˈlaɾ"


def test_a_key_the_fragment_does_not_name_keeps_the_spec_value():
    only = fragment(noncohering_suffixes=[])
    assert python_reading("rapidamente", only) == "ʁɐpidɐˈmẽtɨ"
    assert python_reading("feliz", only) == "fɨˈliʃ"


def test_a_later_fragment_wins_per_key():
    first = fragment(noncohering_suffixes=[], final_stress_endings=["r", "l", "x", "i"])
    later = fragment(noncohering_suffixes=["mente"])
    assert python_reading("rapidamente", first, later) == "ʁɐˌpidɐˈmẽtɨ"
    assert python_reading("feliz", first, later) == "ˈfɛliʃ"


def test_a_fragment_with_the_spec_block_gives_the_same_ir():
    whole = {k: v for k, v in PT_BLOCK.items() if k != "syllable_tables"}
    for code in ("pt-PT", "it-IT"):
        block = whole if code == "pt-PT" else {k: v for k, v in json.loads(
            (HERE.parent / "orthography2ipa" / "data" / "it-IT.json").read_text(encoding="utf-8"))["stress"].items()
            if k != "syllable_tables"}
        assert build_ir(code, fragments=[{"ir_version": 1, "stress": block}]) == build_ir(code)


def test_the_revision_follows_one_fragment_value():
    base = layout.spec_revision(build_ir("pt-PT"))
    other = copy.deepcopy(FRAGMENT)
    other["stress"]["noncohering_suffixes"] = ["mente", "ista"]
    revisions = {layout.spec_revision(build_ir("pt-PT", fragments=[f])) for f in (FRAGMENT, other)}
    assert len(revisions) == 2 and base not in revisions


def test_a_fragment_for_pt_pt_does_not_reach_a_lect():
    assert build_ir("pt-PT-x-lisbon", fragments=[FRAGMENT]) == build_ir("pt-PT-x-lisbon")
    assert python_reading("rapidamente", FRAGMENT, code="pt-PT-x-lisbon") == python_reading("rapidamente", code="pt-PT-x-lisbon")


def test_an_out_of_scope_fragment_leaves_the_ir_unchanged():
    assert build_ir("es-ES", fragments=[FRAGMENT]) == build_ir("es-ES")


def test_a_fragment_without_langs_reaches_every_language():
    everywhere = {"ir_version": 1, "stress": {"default_position": -1}}
    assert build_ir("es-ES", fragments=[everywhere]) != build_ir("es-ES")


def test_the_syllable_tables_belong_to_the_syllable_part():
    with pytest.raises(ValueError, match=r"fragment 1 stress key 'syllable_tables': use the 'syllable' part"):
        build_ir("pt-PT", fragments=[FRAGMENT, fragment(syllable_tables={})])


@pytest.mark.parametrize("stress, message", [
    ({"noncohering_sufixes": []}, r"fragment 0 stress key 'noncohering_sufixes': Extra inputs"),
    ({"final_stress_endings": "r"}, r"fragment 0 stress key 'final_stress_endings': Input should be a valid list"),
    ({"default_position": 0}, r"fragment 0 stress key 'default_position': Value error, default_position"),
])
def test_a_wrong_key_or_shape_is_refused(stress, message):
    with pytest.raises(ValueError, match=message):
        build_ir("pt-PT", fragments=[{"ir_version": 1, "stress": stress}])


def test_a_part_that_is_no_object_is_refused():
    with pytest.raises(ValueError, match=r"fragment 0 stress: an object is required"):
        build_ir("pt-PT", fragments=[{"ir_version": 1, "stress": ["r"]}])


def test_an_out_of_scope_fragment_is_still_checked():
    with pytest.raises(ValueError, match="fragment 0 stress key 'default_position'"):
        build_ir("es-ES", fragments=[fragment(default_position=0)])
