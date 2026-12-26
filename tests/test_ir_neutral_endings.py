"""``neutral_endings``: an inflected word has the stress of its base (docs/ir/o2i-ir-v1.md, 3.8.1)."""
import json
import shutil
import subprocess
from pathlib import Path

import pydantic
import pytest

from orthography2ipa import G2P, Pipeline
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter
from orthography2ipa.json_loader import build_stress_rules
from orthography2ipa.schema import StressRulesModel
from orthography2ipa.stress import detect_stress

LUA = Path(__file__).resolve().parent.parent / "scripts" / "ir_lua_cli.lua"
STRESS = {"default_position": 1, "final_stress_endings": ["ut"], "penult_stress_endings": [],
          "stress_words": {"kabal": 1},
          "neutral_endings": {"uten": ["ut"], "en": [""], "alen": ["al"], "e": [""], "s": [""], "oten": []}}


def ir(stress=STRESS):
    fragment = {"ir_version": 1, "langs": ["pt-PT"], "stress": stress}
    return layout.encode(build_ir("pt-PT", fragments=[fragment]))


def stressed(word, stress=STRESS):
    interpreter = Interpreter(ir(stress))
    return interpreter.detect_stress(word, interpreter.syllables(word))


@pytest.mark.parametrize("word, index", [
    ("minut", 1),
    ("minuten", 1),   # the base has a final-stress ending
    ("kabalen", 1),   # the base is a listed word
    ("kabales", 1),   # two endings, one after the other
    ("pikolen", 0),   # no table knows the base: the default
    ("minutoten", 0),  # an empty list stops the search
])
def test_the_stress_of_the_base(word, index):
    assert stressed(word) == index


def test_only_the_longest_ending_applies():
    table = {**STRESS, "neutral_endings": {"n": [""], "en": ["x"]}, "stress_words": {"kabale": 1}}
    assert stressed("kabalen", table) == 0


def test_a_base_as_long_as_the_word_ends_the_search():
    assert stressed("pika", {**STRESS, "neutral_endings": {"a": ["o"], "o": ["a"]}}) == 0


def test_the_rules_engine_gives_the_same_stress():
    rules = build_stress_rules(STRESS)
    assert detect_stress("minuten", rules, ["mi", "nu", "ten"]) == 1
    assert detect_stress("pikolen", rules, ["pi", "ko", "len"]) == 0


@pytest.mark.skipif(shutil.which("luajit") is None, reason="luajit is not installed")
@pytest.mark.parametrize("word", ["minuten", "kabales", "pikolen", "minutoten"])
def test_the_lua_interpreter_gives_the_same_reading(word, tmp_path):
    path = tmp_path / "ir.json"
    path.write_text(json.dumps(ir()), encoding="utf-8")
    proc = subprocess.run(["luajit", str(LUA), str(path), "1"], input=" ".join(str(ord(c)) for c in word) + "\n",
                          capture_output=True, text=True, check=True)
    assert "".join(chr(int(x)) for x in proc.stdout.split()) == Interpreter(ir()).transcribe(word)


@pytest.mark.parametrize("bad", [{"": [""]}, {"en": ["long"]}, {"en": "x"}, ["en"]])
def test_a_wrong_table_is_refused(bad):
    with pytest.raises(ValueError, match="neutral_endings"):
        build_stress_rules({"neutral_endings": bad})
    with pytest.raises(pydantic.ValidationError):
        StressRulesModel(neutral_endings=bad)


def test_the_field_needs_spec_version_1_3():
    assert layout.min_spec_version(build_ir("nl-NL")) == "1.3"
    assert "neutral" not in build_ir("es-ES")["stress"]


# ANS §1.6.2 and §1.6.4.1: inflection and these suffixes do not move the stress. The base has its INT stress.
@pytest.mark.parametrize("word, ipa", [
    ("minuten", "miˈnytən"), ("soldaten", "sɔlˈdaːtən"), ("sociale", "sousiˈaːlə"), ("actuele", "ɑktyˈeilə"),
    ("machines", "mɑˈʃinəs"), ("theorieën", "teioᵊˈriən"), ("moderner", "mouˈdɛɹnəɹ"),
    ("telefoontjes", "teiləˈfountjəs"), ("bonnetje", "ˈbɔnətjə"), ("talentloze", "taːˈlɛntlouzə"),
    # ANS §1.6.2, table 1: the plural in -en of a word in -or or -on moves the stress.
    ("professoren", "proufɛˈsoᵊrən"), ("neutronen", "nøyˈtrounən"),
    # Native verbs and plurals with the same letters keep the first syllable.
    ("kinderen", "ˈkɪndərən"), ("wandelen", "ˈʋɑndələn"), ("regenen", "ˈreiχənən"), ("opgraven", "ˈɔpχraːvən"),
])
def test_dutch_inflection_keeps_the_stress(word, ipa):
    assert G2P("nl-NL", pipeline=Pipeline(lexicon={})).transcribe_word(word) == ipa


# INT: a compound keeps the stress of its first part, also when its last part ends in -heid or -er.
@pytest.mark.parametrize("word, start", [
    ("ontwikkelingsmogelijkheid", "ɔntˈ"), ("schaapscheerder", "ˈ"), ("homecomputer", "ˈ"), ("volksvertegenwoordiger", "ˈ"),
    ("indiener", "ˈ"),
    ("medestudenten", "ˈ"), ("huursoldaten", "ˈ"), ("bouwmaterialen", "ˈ"), ("risicofactoren", "ˈ"), ("dieselmotoren", "ˈ"),
    ("teddybeertje", "ˈ"), ("startkabels", "ˈ"), ("waterskiën", "ˈ"), ("beoorlogen", "bəˈ"),
])
def test_a_dutch_compound_keeps_the_stress_of_its_first_part(word, start):
    assert G2P("nl-NL", pipeline=Pipeline(lexicon={})).transcribe_word(word).startswith(start)


# INT: the second part alone has the stress of its base (student, soldaat, factor: factoren by ANS 1.6.2).
@pytest.mark.parametrize("word, ipa", [
    ("studenten", "styˈdɛntən"), ("soldaten", "sɔlˈdaːtən"), ("materialen", "maːteᵊriˈaːlən"),
    ("factoren", "fɑkˈtoᵊrən"), ("ultieme", "ʏlˈtimə"), ("terminale", "tɛɹmiˈnaːlə"),
])
def test_the_second_part_alone_keeps_the_stress_of_its_base(word, ipa):
    assert G2P("nl-NL", pipeline=Pipeline(lexicon={})).transcribe_word(word) == ipa
