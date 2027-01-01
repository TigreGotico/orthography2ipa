"""The ``composition`` table, the position ``stem_initial`` and the rule conditions
``stem_initial`` and ``stem_final`` (docs/ir/o2i-ir-v1.md, 3.4.1), on a made-up spec.

The expected strings are worked out by hand from the algorithm in 3.4.1: the made-up
spec maps every letter to itself, ⟨s⟩ to [S] at a stem start and to [z] between vowels,
⟨m⟩ and ⟨i⟩ to [M] and [I] at a stem start and ⟨a⟩ to [A] at a stem end (the last three as allophone rules).
"""
import dataclasses
import json
import subprocess
from pathlib import Path

import pytest
from pydantic import ValidationError

from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter
from orthography2ipa.phonetok import PhonetokTokenizer
from orthography2ipa.schema import LanguageSpecModel
from orthography2ipa.types import AllophoneRule, GraphemePosition as P, LanguageSpec, StressRules
from tests.tok_best import best_ipa

REPO = Path(__file__).resolve().parent.parent
LUA_CLI = REPO / "scripts" / "ir_lua_cli.lua"

COMPOSITION = {
    "first": [
        {"element": "giro"},
        {"element": "mio"},
        {"element": "derma"},
        {"element": "ant"},
        {"element": "anti"},
        {"element": "ri", "stems": ["sal"]},
        {"element": "d", "stems": ["sab"]},
        {"element": "tri", "onset": ["s"]},
    ],
    "second": ["sol", "sar", "isa"],
}

#: word -> IPA, worked out by hand from 3.4.1
CASES = [
    ("girosole", "giroSole"),         # giro | sole: `sol` is in `second`
    ("girosa", "giroza"),             # `sa` is no stem: no boundary, ⟨s⟩ is intervocalic
    ("dermamiosar", "dermAMioSar"),   # chaining: derma | mio | sar; ⟨a⟩ ends the first part
    ("dermamio", "dermamio"),         # no boundary at the word end, so `mio` is no link
    ("miosar", "mioSar"),
    ("mioso", "miozo"),               # `so` is no stem
    ("mios", "mios"),                 # a suffix makes no boundary
    ("antisol", "antiSol"),           # the longest element `anti` qualifies
    ("antisa", "antIza"),             # `anti` + `sa` fails, so the shorter `ant` + `isa` holds
    ("risalire", "riSalire"),         # a row with stems: `sal`
    ("risolire", "rizolire"),         # `sol` is in `second`, and a row with stems ignores `second`
    ("rissal", "rissal"),
    ("dsab", "dSab"),                 # one letter, with its own stems
    ("trisar", "triSar"),             # `onset` s holds
    ("triisa", "triiza"),             # `isa` is a stem, but the onset is not s
    ("GIROSOLE", "giroSole"),         # the table reads the lowercased word; the grapheme keys are lowercase
]


def _spec(composition=COMPOSITION, rules=True):
    letters = {c: [c] for c in "abdegilmnoprstu"}
    allophone_rules = (
        AllophoneRule(id="m_init", phonemes=("m",), surface="M", stem_initial=True),
        AllophoneRule(id="a_final", phonemes=("a",), surface="A", stem_final=True),
        AllophoneRule(id="i_init", phonemes=("i",), surface="I", stem_initial=True),
    ) if rules else ()
    return LanguageSpec(
        code="xx-comp", name="Made up", family="Test", script="Latin", graphemes=letters, allophones={},
        positional_graphemes={"s": {P.STEM_INITIAL: ["S"], P.INTERVOCALIC: ["z"]}},
        allophone_rules=allophone_rules, composition=composition)


def _ir_doc(spec=None):
    doc = layout.encode(build_ir("xx-comp", spec=spec or _spec()))
    return json.loads(json.dumps(doc))


def _lua(doc, texts, tmp_path):
    ir_path = tmp_path / "ir.json"
    ir_path.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    stdin = "".join(" ".join(str(ord(c)) for c in t) + "\n" for t in texts)
    proc = subprocess.run(["luajit", str(LUA_CLI), str(ir_path), "1"], input=stdin,
                          capture_output=True, text=True, check=True)
    return ["".join(chr(int(x)) for x in line.split()) for line in proc.stdout.split("\n")[:-1]]


@pytest.mark.parametrize("word,ipa", CASES)
def test_python_interpreter_reads_the_boundaries(word, ipa):
    assert Interpreter(_ir_doc()).transcribe(word) == ipa


def test_lua_interpreter_gives_the_same_output(tmp_path):
    doc = _ir_doc()
    words = [w for w, _ in CASES]
    assert _lua(doc, words, tmp_path) == [Interpreter(doc).transcribe(w) for w in words]
    assert _lua(doc, words, tmp_path) == [ipa for _, ipa in CASES]


def test_the_ir_holds_the_rows_longest_element_first():
    first = [row["element"] for row in build_ir("xx-comp", spec=_spec())["composition"]["first"]]
    assert first == ["derma", "anti", "giro", "ant", "mio", "tri", "ri", "d"]


def test_a_spec_that_never_reads_a_boundary_gets_no_table():
    spec = LanguageSpec(code="xx-comp", name="Made up", family="Test", script="Latin",
                        graphemes={"a": ["a"], "s": ["s"]}, allophones={}, composition=COMPOSITION)
    doc = build_ir("xx-comp", spec=spec)
    assert "composition" not in doc


def test_the_position_stem_initial_ranks_after_word_final_and_before_intervocalic():
    entry = next(e for e in build_ir("xx-comp", spec=_spec())["entries"] if e["key"] == "s")
    assert [c for _, c in entry["positional"]] == [["S"], ["z"]]
    assert entry["positional"][0][0] == ["boundary", 0]


@pytest.mark.parametrize("word,ipa", [
    ("giremet", "girEmit"),       # gir | e.met: open, no consonant after the boundary; the second ⟨e⟩ is not the first vowel
    ("girstrepel", "girstrEpil"), # gir | stre.pel: three consonants after the boundary
    ("girpelt", "girpƐlt"),       # gir | pelt: closed
    ("girmopel", "girmopil"),     # gir | mo.pel: ⟨e⟩ is not the first vowel of the second part
    ("gaspelt", "gaspilt"),       # no boundary
])
def test_the_first_vowel_of_a_second_part_has_its_own_positions(word, ipa, tmp_path):
    spec = LanguageSpec(
        code="xx-comp", name="Made up", family="Test", script="Latin",
        graphemes={c: [c] for c in "abdegilmnoprstu"}, allophones={},
        positional_graphemes={"e": {P.NUCLEUS_STEM_OPEN: ["E"], P.NUCLEUS_STEM_CLOSED: ["Ɛ"], P.DEFAULT: ["i"]}},
        stress=StressRules(stress_mark="", default_position=-1), composition={"first": [{"element": "gir", "stems": ["eme", "strep", "pel", "mop"]}]})
    doc = _ir_doc(spec)
    assert Interpreter(doc).transcribe(word) == ipa
    assert _lua(doc, [word], tmp_path) == [ipa]


def test_the_legacy_tokenizer_loads_the_spec_and_ignores_the_table():
    assert isinstance(best_ipa(PhonetokTokenizer(_spec()), "girosole"), str)


@pytest.mark.parametrize("composition,message", [
    ({"first": [{"element": "Giro"}]}, "lowercase NFC"),
    ({"first": [{"element": "g"}]}, "needs its own stems"),
    ({"first": [{"element": "gi"}, {"element": "gi"}]}, "twice"),
    ({"first": [{"element": "gi", "color": 1}]}, "Extra inputs"),
    ({"first": [{"element": "gi", "stems": []}]}, "must hold a string"),
    ({"first": []}, "at least 1"),
    ({"first": [{"element": "gi"}], "second": ["so", "so"]}, "twice"),
    ({"first": [{"element": "gi", "citation_status": "cited"}]}, "needs a source_id"),
])
def test_the_validator_names_each_shape_error(composition, message):
    doc = {"code": "xx", "name": "X", "script": "Latin", "composition": composition}
    with pytest.raises(ValidationError, match=message):
        LanguageSpecModel.model_validate(doc)


def test_the_validator_refuses_an_unknown_source_id():
    doc = {"code": "xx", "name": "X", "script": "Latin",
           "composition": {"first": [{"element": "gi", "source_id": "nope"}]}}
    with pytest.raises(ValidationError, match="not an id in the sources list"):
        LanguageSpecModel.model_validate(doc)


def test_an_interpreter_without_the_node_refuses_the_ir(monkeypatch):
    doc = _ir_doc()
    assert doc["primitives"]["node.boundary"] == 1
    monkeypatch.delitem(layout.SEMANTICS, "node.boundary")
    with pytest.raises(Exception, match=r"unsupported primitive version: node\.boundary needs 1, this interpreter has None"):
        Interpreter(doc)


def test_the_manifest_lists_the_names_only_when_the_ir_uses_them():
    no_table = build_ir("xx-comp", spec=LanguageSpec(code="xx-comp", name="Made up", family="Test", script="Latin",
                                                    graphemes={"a": ["a"]}, allophones={}))
    assert "composition" not in layout.manifest(no_table) and "boundary" not in layout.manifest(no_table)
    assert layout.min_spec_version(no_table) == "1.0"
    assert layout.min_spec_version(build_ir("xx-comp", spec=_spec())) == "1.1"
    assert layout.min_spec_version(_ir_doc()) == "1.1"


def test_the_minimum_spec_version_of_three_shipped_languages():
    assert layout.min_spec_version(build_ir("fr-FR")) == "1.0"
    assert layout.min_spec_version(build_ir("pt-PT")) == "1.1"
    assert layout.min_spec_version(build_ir("it-IT")) == "1.3"


def test_the_spec_version_is_the_same_in_python_and_lua():
    import re
    lua = (REPO / "orthography2ipa" / "ir" / "interpreter.lua").read_text(encoding="utf-8")
    found = re.search(r"M\.SPEC_VERSION = \{(\d+), (\d+)\}", lua)
    assert (int(found.group(1)), int(found.group(2))) == layout.SPEC_VERSION == (1, 7)


def test_every_introduced_name_is_a_known_name():
    for name in layout.INTRODUCED:
        assert name in layout.SEMANTICS


def test_the_boundary_cache_has_the_same_bound_in_python_and_lua():
    import re
    lua = (REPO / "orthography2ipa" / "ir" / "interpreter.lua").read_text(encoding="utf-8")
    py = (REPO / "orthography2ipa" / "ir" / "interpreter.py").read_text(encoding="utf-8")
    bound = re.search(r"self\._bounds_count >= (\d+)", lua).group(1)
    assert re.search(rf"len\(self\._bounds_cache\) >= {bound}\b", py)


def test_stem_follows_counts_the_slots_to_the_boundary(tmp_path):
    # asal | to: the ⟨a⟩ at index 2 has two slots to the ⟨t⟩, the ⟨a⟩ at index 0 has four
    rule = AllophoneRule(id="a_far", phonemes=("a",), surface="Q", stem_follows=2)
    spec = dataclasses.replace(_spec(), allophone_rules=(rule,),
                               composition={"first": [{"element": "asal", "stems": ["to"]}]})
    doc = _ir_doc(spec)
    assert Interpreter(doc).transcribe("asalto") == "azQlto"
    assert Interpreter(doc).transcribe("asalmo") == "azalmo"
    assert _lua(doc, ["asalto", "asalmo"], tmp_path) == ["azQlto", "azalmo"]
