"""The stress part of a plugin fragment (docs/ir/o2i-ir-v1.md, 3.5.2): the rows of a word table are added, and each other key replaces the spec's key."""
import copy
import dataclasses
import json
import shutil
import subprocess
from pathlib import Path

import pytest
from gguf import GGUFReader
from tests.lua_host import field, phonemize

from orthography2ipa import registry
from orthography2ipa.export_to_loom import export_to_loom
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
    ("claramente", "ˌklaɾɐˈmẽtɨ", "klɐɾɐˈmẽtɨ"),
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


def test_the_rows_of_a_word_table_are_added_to_those_of_the_spec():
    words = lambda block: dict(build_ir("nl-NL", fragments=[{"ir_version": 1, "langs": ["nl-NL"], "stress": block}])["stress"].get("words", {}))
    spec = words({})
    assert spec["waarin"] == 1 and "kabouter" not in spec
    assert words({"stress_words": {"kabouter": 2, "waarin": 2}}) == {**spec, "kabouter": 2, "waarin": 2}
    assert words({"stress_words": {}}) == {}


def test_a_key_the_fragment_does_not_name_keeps_the_spec_value():
    only = fragment(noncohering_suffixes=[])
    assert python_reading("claramente", only) == "klɐɾɐˈmẽtɨ"
    assert python_reading("feliz", only) == "fɨˈliʃ"


def test_a_later_fragment_wins_per_key():
    first = fragment(noncohering_suffixes=[], final_stress_endings=["r", "l", "x", "i"])
    later = fragment(noncohering_suffixes=["mente"])
    assert python_reading("claramente", first, later) == "ˌklaɾɐˈmẽtɨ"
    assert python_reading("feliz", first, later) == "ˈfɛliʃ"


def test_a_fragment_with_the_spec_block_gives_the_same_ir():
    whole = {k: v for k, v in PT_BLOCK.items() if k != "syllable_tables"}
    for code in ("pt-PT", "it-IT"):
        block = whole if code == "pt-PT" else {k: v for k, v in json.loads(
            (HERE.parent / "orthography2ipa" / "data" / "it-IT.json").read_text(encoding="utf-8"))["stress"].items()
            if k != "syllable_tables"}
        assert build_ir(code, fragments=[{"ir_version": 1, "langs": [code], "stress": block}]) == build_ir(code)


def test_the_revision_follows_one_fragment_value():
    base = layout.spec_revision(build_ir("pt-PT"))
    other = copy.deepcopy(FRAGMENT)
    other["stress"]["noncohering_suffixes"] = ["mente", "ista"]
    revisions = {layout.spec_revision(build_ir("pt-PT", fragments=[f])) for f in (FRAGMENT, other)}
    assert len(revisions) == 2 and base not in revisions


def test_a_fragment_for_pt_pt_does_not_reach_a_lect():
    assert build_ir("pt-PT-x-lisbon", fragments=[FRAGMENT]) == build_ir("pt-PT-x-lisbon")
    assert python_reading("claramente", FRAGMENT, code="pt-PT-x-lisbon") == python_reading("claramente", code="pt-PT-x-lisbon")


def test_an_out_of_scope_fragment_leaves_the_ir_unchanged():
    assert build_ir("es-ES", fragments=[FRAGMENT]) == build_ir("es-ES")


def test_a_stress_part_needs_langs():
    with pytest.raises(ValueError, match=r"fragment 0 stress: a stress part needs langs"):
        build_ir("es-ES", fragments=[{"ir_version": 1, "stress": {"default_position": -1}}])


def test_a_spec_with_no_stress_block_takes_its_rules_from_the_fragment():
    bare = dataclasses.replace(registry.get("pt-PT"), stress=None)
    ir = build_ir("pt-PT", spec=bare, fragments=[fragment(final_stress_endings=["r"])])
    assert ir["stress"]["final"] == ["r"]
    assert ir["stress"]["mark"] == "ˈ"


def syllables(*fragments):
    return Interpreter(layout.encode(build_ir("pt-PT", fragments=list(fragments)))).syllables


def test_stress_diphthongs_and_syllable_glides_both_apply_in_either_order():
    # The stress part gives the diphthong list "ei" alone, and the glides add "ey" to it.
    stress, glides = fragment(diphthongs=["ei"]), {"ir_version": 1, "langs": ["pt-PT"], "syllable": {"glides": ["y"]}}
    for order in ((stress, glides), (glides, stress)):
        split = syllables(*order)
        assert [".".join(split(w)) for w in ("pai", "rei", "neymar")] == ["pa.i", "rei", "ney.mar"]
    assert [".".join(syllables(glides)(w)) for w in ("pai", "neymar")] == ["pai", "ney.mar"]
    assert [".".join(syllables()(w)) for w in ("pai", "neymar")] == ["pai", "ne.y.mar"]


def test_the_syllable_tables_belong_to_the_syllable_part():
    with pytest.raises(ValueError, match=r"fragment 1 stress key 'syllable_tables': use the 'syllable' part"):
        build_ir("pt-PT", fragments=[FRAGMENT, fragment(syllable_tables={})])


SHAPES = [
    ({"noncohering_sufixes": []}, r"fragment 0 stress key 'noncohering_sufixes': not a key of the stress block of a spec"),
    ({"max_onset_declared": True}, r"fragment 0 stress key 'max_onset_declared': not a key"),
    ({"final_stress_endings": "r"}, r"fragment 0 stress key 'final_stress_endings': a list of strings is required"),
    ({"final_stress_endings": ["r", 1]}, r"fragment 0 stress key 'final_stress_endings': a list of strings is required"),
    ({"default_position": ["r"]}, r"fragment 0 stress key 'default_position': an int is required"),
    ({"closed_hiatus": ["ai"]}, r"fragment 0 stress key 'closed_hiatus': an object with a non-empty 'pairs'"),
    ({"closed_hiatus": {}}, r"fragment 0 stress key 'closed_hiatus': an object with a non-empty 'pairs'"),
    ({"closed_hiatus": {"pairs": "ab"}}, r"fragment 0 stress key 'closed_hiatus': each entry must be a list of strings"),
    ({"final_diphthongs": {"diphthongs": ["iu"], "finals": [1]}},
     r"fragment 0 stress key 'final_diphthongs': each entry must be a list of strings"),
    ({"quantity_sensitive": "false"}, r"fragment 0 stress key 'quantity_sensitive': a bool is required"),
    ({"stress_mark": 5}, r"fragment 0 stress key 'stress_mark': a str is required"),
    ({"max_onset": -5}, r"fragment 0 stress key 'max_onset': -5 is outside 1..3"),
    ({"default_position": 0}, r"fragment 0 stress key 'default_position': 0 is outside -4..2 \(0 is not a position\)"),
    ({"noncohering_suffixes": [""]}, r"fragment 0 stress key 'noncohering_suffixes': an entry must not be an empty string"),
    ({"secondary_stress": "weird"}, r"fragment 0 stress key 'secondary_stress': 'weird' is not one of"),
]


@pytest.mark.parametrize("stress, message", SHAPES)
def test_a_wrong_key_or_shape_is_refused(stress, message):
    with pytest.raises(ValueError, match=message):
        build_ir("pt-PT", fragments=[fragment(**stress)])


@pytest.mark.parametrize("bad", [{"ir_version": 1, "langs": [5], "stress": {"default_position": -1}},
                                 {"ir_version": 1, "langs": "pt-PT", "stress": {"default_position": -1}}])
def test_bad_langs_with_a_stress_part_is_a_value_error(bad):
    with pytest.raises(ValueError, match=r"fragment langs .*: a non-empty list of strings is required"):
        build_ir("pt-PT", fragments=[bad])


def test_a_fragment_that_is_no_object_is_a_value_error():
    with pytest.raises(ValueError, match=r"fragment 1: an object is required"):
        build_ir("pt-PT", fragments=[FRAGMENT, ["stress"]])


def test_a_stress_part_with_null_langs_is_refused():
    with pytest.raises(ValueError, match=r"fragment 0 stress: a stress part needs langs"):
        build_ir("pt-PT", fragments=[{"ir_version": 1, "langs": None, "stress": {"default_position": -1}}])


def test_the_syllable_foreign_units_join_the_onset_table_of_the_stress_block():
    foreign = {"ir_version": 1, "langs": ["pt-PT"], "syllable": {"foreign": {"units": ["sh"]}}}
    units = build_ir("pt-PT", fragments=[fragment(max_onset=2), foreign])["syllable"]["onsets"]["units"]
    assert "sh" in units
    assert "sh" not in build_ir("pt-PT", fragments=[fragment(max_onset=2)])["syllable"]["onsets"]["units"]


def test_a_null_in_a_part_is_refused():
    with pytest.raises(ValueError, match=r"fragment 0 stress key 'notes': null is not a value; give the empty value"):
        build_ir("pt-PT", fragments=[fragment(notes=None)])


def test_a_null_for_an_optional_key_of_a_spec_block_is_an_absent_key():
    from orthography2ipa.json_loader import build_stress_rules
    nulls = {"notes": None, "closed_hiatus": None, "final_diphthongs": None, "ipa_diphthongs": None,
             "final_stress_endings": None}
    assert build_stress_rules({"marked_vowels": ["á"], **nulls}) == build_stress_rules({"marked_vowels": ["á"]})


@pytest.mark.parametrize("stress", [{"secondary_stress": None}, {"max_onset": 2.0}, {"max_onset": "2"},
                                    {"quantity_sensitive": 1}, {"quantity_sensitive": "false"}])
def test_the_spec_loader_stays_stricter_than_the_schema(stress):
    from orthography2ipa.json_loader import build_stress_rules
    with pytest.raises(ValueError, match="key '"):
        build_stress_rules(stress)


def test_the_spec_loader_refuses_a_string_for_a_list():
    from orthography2ipa.json_loader import build_stress_rules
    with pytest.raises(ValueError, match="key 'marked_vowels': a list of strings is required"):
        build_stress_rules({"marked_vowels": "áé"})


def test_a_part_that_is_no_object_is_refused():
    with pytest.raises(ValueError, match=r"fragment 0 stress: an object is required"):
        build_ir("pt-PT", fragments=[{"ir_version": 1, "stress": ["r"]}])


def test_an_out_of_scope_fragment_is_still_checked():
    with pytest.raises(ValueError, match="fragment 0 stress key 'default_position'"):
        build_ir("es-ES", fragments=[fragment(default_position=0)])


@pytest.mark.skipif(shutil.which("luajit") is None, reason="luajit is not installed")
def test_the_loom_export_carries_the_stress_part(tmp_path):
    out = tmp_path / "pt.gguf"
    export_to_loom(["pt-PT"], out, fragments=(FRAGMENT,))
    reader = GGUFReader(str(out))
    assert field(reader, "loom.phonemizer.data.pt-PT") == json.dumps(
        layout.encode(build_ir("pt-PT", fragments=[FRAGMENT])), ensure_ascii=False, separators=(",", ":"))
    assert phonemize(reader, "claramente", 0, tmp_path)[0] == "klɐɾɐˈmẽtɨ"
