"""The allophony and composition parts of a plugin fragment (docs/ir/o2i-ir-v1.md, 3.5.3 and 3.5.4)."""
import copy
import dataclasses
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from orthography2ipa import registry
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter
from orthography2ipa.transforms import DIALECT_PROFILES

HERE = Path(__file__).resolve().parent
LUA = HERE.parent / "scripts" / "ir_lua_cli.lua"
ALLOPHONY = json.loads((HERE / "data" / "ir_fragment_allophony.json").read_text(encoding="utf-8"))
COMPOSITION = json.loads((HERE / "data" / "ir_fragment_composition.json").read_text(encoding="utf-8"))

# (fragment, code, word, spec reading, reading with the fragment)
CASES = [
    (ALLOPHONY, "nl-NL", "functiegroep", "ˈfʏŋktiχrup", "ˈfʏŋksiχrup"),
    (ALLOPHONY, "nl-NL", "informatieavond", "ˈɪnfɔɹmaːtiaːvɔnt", "ˈɪnfɔɹmaːtsiaːvɔnt"),
    (ALLOPHONY, "nl-NL", "tien", "ˈtin", "ˈtin"),
    (ALLOPHONY, "nl-BE", "functiegroep", "ˈfʏŋktiɣrup", "ˈfʏŋksiɣrup"),
    # The second row is for nl-NL only.
    (ALLOPHONY, "nl-BE", "informatieavond", "ˈɪnfɔrmaːtiaːvɔnt", "ˈɪnfɔrmaːtiaːvɔnt"),
    (COMPOSITION, "nl-NL", "collegegeld", "ˈkɔləχəχəlt", "ˈkɔləχəχɛlt"),
    (COMPOSITION, "nl-NL", "collegegeldavond", "ˈkɔləχəχəldaːvɔnt", "ˈkɔləχəχɛldaːvɔnt"),
]


def changed(fragment, part, **keys):
    """*fragment* with *keys* in the first row of *part*; a None value removes the key."""
    out = copy.deepcopy(fragment)
    row = out[part][0] if part == "allophony" else out[part]
    for key, value in keys.items():
        row.pop(key, None)
        if value is not None:
            row[key] = value
    return out



def _lua(doc, text, tmp_path):
    ir = tmp_path / "ir.json"
    ir.write_text(json.dumps(doc), encoding="utf-8")
    proc = subprocess.run(["luajit", str(LUA), str(ir), "1"], input=" ".join(str(ord(c)) for c in text) + "\n",
                          capture_output=True, text=True, check=True)
    return "".join(chr(int(x)) for x in proc.stdout.split())


@pytest.mark.parametrize("fragment, code, word, spec, with_fragment", CASES)
def test_the_fragment_changes_the_reading_of_the_stem(fragment, code, word, spec, with_fragment):
    assert Interpreter(layout.encode(build_ir(code))).transcribe(word) == spec
    assert Interpreter(layout.encode(build_ir(code, fragments=[fragment]))).transcribe(word) == with_fragment


@pytest.mark.skipif(shutil.which("luajit") is None, reason="luajit is not installed")
@pytest.mark.parametrize("fragment, code, word, spec, with_fragment", CASES)
def test_the_lua_interpreter_reads_the_same(fragment, code, word, spec, with_fragment, tmp_path):
    assert _lua(layout.encode(build_ir(code, fragments=[fragment])), word, tmp_path) == with_fragment


def test_a_row_can_give_a_silent_letter_a_sound():
    # A silent letter has the phoneme "": the ⟨h⟩ of Portuguese.
    fragment = {"ir_version": 1, "langs": ["pt-PT"], "allophony": [
        {"id": "X_H", "phonemes": [""], "surface": "h", "grapheme": ["h"], "word_contains_grapheme": ["hobi"]}]}
    readings = [Interpreter(layout.encode(build_ir("pt-PT", fragments=f))).transcribe("hobi")
                for f in ([], [fragment])]
    assert readings == ["ɔˈbi", "hɔˈbi"]


def test_a_dialect_profile_drops_the_rules_that_only_a_fragment_supplies():
    # The Galician vowels do not reduce, so the open pretonic vowels of European Portuguese are not rules of it.
    fragment = {"ir_version": 1, "langs": ["pt-PT"], "allophony": [
        {"id": "PT_PRETONIC_STEM_X", "phonemes": ["ɨ"], "surface": "ɛ", "grapheme": ["e"],
         "word_contains_grapheme": ["projet"]}]}
    reading = {(profile, bool(fragments)): Interpreter(layout.encode(build_ir(
        "pt-PT", dialect_profile=profile, fragments=fragments))).transcribe("projetar")
        for profile in (None, "galician", "galician_west") for fragments in ([], [fragment])}
    assert reading[None, True] != reading[None, False]
    assert reading["galician", True] == reading["galician", False]
    assert reading["galician_west", True] == reading["galician_west", False]


def test_a_profile_with_only_fragment_rules_drops_them(monkeypatch):
    profile = dataclasses.replace(DIALECT_PROFILES["galician"], drop_allophone_rules=(),
                                  drop_fragment_rules=("X_*",))
    monkeypatch.setitem(DIALECT_PROFILES, "galician", profile)
    fragment = {"ir_version": 1, "langs": ["pt-PT"], "allophony": [
        {"id": "X_H", "phonemes": [""], "surface": "h", "grapheme": ["h"], "word_contains_grapheme": ["hobi"]}]}
    readings = [Interpreter(layout.encode(build_ir("pt-PT", dialect_profile="galician", fragments=f))).transcribe("hobi")
                for f in ([], [fragment])]
    assert readings[0] == readings[1]


@pytest.mark.parametrize("fragment", [ALLOPHONY, COMPOSITION])
def test_a_language_out_of_scope_keeps_its_ir(fragment):
    assert build_ir("de-DE", fragments=[fragment]) == build_ir("de-DE")


def test_a_row_goes_in_front_of_the_rule_that_before_names():
    rules = registry.get("nl-NL").allophone_rules
    target = rules[5].id
    placed = changed(ALLOPHONY, "allophony", before=target)
    spec = build_ir("nl-NL")["allophony"]["rules"]
    got = build_ir("nl-NL", fragments=[placed])["allophony"]["rules"]
    assert len(got) == len(spec) + 2
    assert [rule["out"] for rule in got[:7]] == [r["out"] for r in spec[:5]] + [["s"], spec[5]["out"]]
    assert got[-1]["out"] == ["ts"]


def test_a_later_composition_table_replaces_an_earlier_one():
    other = {**COMPOSITION, "composition": {"first": [{"element": "aan", "stems": ["berm"]}]}}
    assert (build_ir("nl-NL", fragments=[COMPOSITION, other])["composition"]
            == build_ir("nl-NL", fragments=[other])["composition"])


FIRST = registry.get("nl-NL").allophone_rules[0].id


@pytest.mark.parametrize("fragment, message", [
    ({**ALLOPHONY, "allophony": {}}, "a list is required"),
    ({k: v for k, v in ALLOPHONY.items() if k != "langs"}, "needs langs"),
    (changed(ALLOPHONY, "allophony", phonemes=None), "a row needs"),
    (changed(ALLOPHONY, "allophony", surface=None), "a row needs"),
    (changed(ALLOPHONY, "allophony", word_contains=["x"]), "unknown key 'word_contains'"),
    (changed(ALLOPHONY, "allophony", langs=["zz-ZZ"]), "names no registered language"),
    (changed(ALLOPHONY, "allophony", before="NO_SUCH_RULE"), "has no rule 'NO_SUCH_RULE'"),
    (changed(ALLOPHONY, "allophony", id=FIRST), "has a rule with this id"),
    (changed(ALLOPHONY, "allophony", word_contains_grapheme="functie"), "'word_contains_grapheme': a non-empty list"),
    (changed(ALLOPHONY, "allophony", word_contains_grapheme=[""]), "'word_contains_grapheme': a non-empty list"),
    (changed(ALLOPHONY, "allophony", phonemes="t"), "'phonemes': a non-empty list"),
    (changed(ALLOPHONY, "allophony", surface=["s"]), "'surface': a value of type str"),
    (changed(ALLOPHONY, "allophony", word_initial="false"), "'word_initial': a value of type bool"),
    (changed(ALLOPHONY, "allophony", id="X_TIE"), "two rows with this id"),
    (changed(ALLOPHONY, "allophony", langs=["de-DE"]), "'de-DE' is not in the langs of the fragment"),
    ({k: v for k, v in COMPOSITION.items() if k != "langs"}, "needs langs"),
    (changed(COMPOSITION, "composition", second="geld"), "key 'second': lowercase NFC"),
    (changed(COMPOSITION, "composition", first=[{"element": "college", "stems": "geld"}]), "'stems': lowercase NFC"),
    (changed(COMPOSITION, "composition", first=[{"element": "College"}]), "lowercase NFC"),
    (changed(COMPOSITION, "composition", first=[{"element": "a"}]), "one letter needs stems"),
    (changed(COMPOSITION, "composition", first=[{"element": "aan"}, {"element": "aan"}]), "two rows for 'aan'"),
    (changed(COMPOSITION, "composition", first=None), "non-empty 'first' list"),
    (changed(COMPOSITION, "composition", third=[]), "unknown key 'third'"),
    (changed(COMPOSITION, "composition", first=[{"stems": ["geld"]}]), "'element' is required"),
])
def test_a_malformed_part_is_refused(fragment, message):
    with pytest.raises(ValueError, match=message):
        build_ir("nl-NL", fragments=[fragment])
