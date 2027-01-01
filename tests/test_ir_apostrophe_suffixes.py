"""A suffix after an apostrophe leaves the reading of its host as it is (3.5.5).

Taalunie, Technische Handleiding (2016), 11.1, p. 115: the apostrophe of the Dutch plural,
genitive and diminutive keeps a single free vowel free (opa's, baby'tje).
"""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from orthography2ipa import G2P, Pipeline
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter

LUA = Path(__file__).resolve().parent.parent / "scripts" / "ir_lua_cli.lua"

ROWS = {"baby": "ˈbeibi", "e-mail": "ˈimeil", "foto's": "ˈwx"}


@pytest.fixture(scope="module", params=["nl-NL", "nl-BE"])
def engine(request):
    return G2P(request.param, pipeline=Pipeline(lexicon=ROWS))


@pytest.mark.parametrize("text, ipa", [
    ("baby's", "ˈbeibis"), ("Baby’s", "ˈbeibis"), ("baby'tje", "ˈbeibitjə"), ("baby'tjes", "ˈbeibitjəs"),
    ("e-mail's", "ˈimeils"), ("foto's", "ˈwx"), ("da's", "ˈdɑs"),
])
def test_the_host_takes_its_own_entry(engine, text, ipa):
    assert engine.transcribe(text) == ipa


@pytest.mark.parametrize("host", ["programma", "anna", "otto", "menu", "taxi", "harry", "kawa"])
def test_the_rules_read_the_host_as_a_word(engine, host):
    assert engine.transcribe_word(host + "'s") == engine.transcribe_word(host) + "s"


# INT: programma proː.ˈɣrɑ.maː, menu mə.ˈnyː, collega kɔ.ˈleː.ɣaː: a free vowel at the end.
@pytest.mark.parametrize("word, end", [("programma's", "maːs"), ("menu's", "nys"), ("collega's", "aːs")])
def test_the_vowel_before_the_apostrophe_is_free(word, end):
    assert G2P("nl-NL").transcribe(word).endswith(end)


@pytest.mark.parametrize("text", ["zo'n", "m'n", "'s", "'t"])
def test_a_contraction_keeps_its_entry(engine, text):
    assert engine.transcribe(text) == engine._interpreter._exceptions[text]


def test_another_language_has_no_such_field():
    for code in ("en-GB", "fr-FR", "de-DE"):
        assert "apostrophe_suffixes" not in layout.manifest(build_ir(code))


def test_the_manifest_names_the_field():
    ir = build_ir("nl-BE")
    assert "apostrophe_suffixes=1" in layout.manifest(ir).split(";")
    assert layout.min_spec_version(ir) == "1.7"


@pytest.mark.skipif(shutil.which("luajit") is None, reason="luajit is not installed")
@pytest.mark.parametrize("code", ["nl-NL", "nl-BE"])
def test_the_lua_interpreter_gives_the_same_readings(code, tmp_path):
    words = ["baby's", "Baby’s", "programma's", "da's", "'s", "taxi'tje", "'s's", "x's", "abc'", "e-mail's",
             "video-auto's", "foto's, baby's en 's nachts"]
    ir = build_ir(code, fragments=[{"ir_version": 1, "words": ROWS}])
    path = tmp_path / "ir.json"
    path.write_text(json.dumps(layout.encode(ir)), encoding="utf-8")
    stdin = "".join(" ".join(str(ord(c)) for c in word) + "\n" for word in words)
    proc = subprocess.run(["luajit", str(LUA), str(path), "1"], input=stdin, capture_output=True, text=True, check=True)
    lines = ["".join(chr(int(x)) for x in line.split()) for line in proc.stdout.split("\n")[:-1]]
    interpreter = Interpreter(ir)
    assert lines == [interpreter.transcribe(word) for word in words]
