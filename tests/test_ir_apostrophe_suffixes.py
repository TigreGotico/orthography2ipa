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

ROWS = {"gps": "χeipeiɛs", "baby": "ˈbeibi", "e-mail": "ˈimeil", "foto's": "ˈwx"}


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


# The stress is the one of the host, also when its entry has no stress mark.
@pytest.mark.parametrize("host", ["het", "de", "een", "me", "diëtist", "gps", "gelei"])
@pytest.mark.parametrize("suffix, sounds", [("s", "s"), ("tje", "tjə")])
def test_an_entry_with_no_stress_mark_gives_the_stress_of_the_host(code_rows, host, suffix, sounds):
    ipa = code_rows.transcribe(host)
    word = f"{host}'{suffix}"
    assert code_rows.transcribe(word) == ipa + sounds[ipa.endswith(sounds[0]):]
    assert code_rows.word_candidates(word, beam_width=1) == [code_rows.transcribe(word)]


@pytest.fixture(scope="module", params=["nl-NL", "nl-BE"])
def code_rows(request):
    rows = {"diëtist": "dieitɪst", "gps": "χeipeiɛs", "gelei": "ʒəlɛi"}
    return G2P(request.param, pipeline=Pipeline(lexicon=rows))


def test_a_beam_path_writes_the_shared_sound_once():
    [word] = G2P("nl-NL").transcribe_detailed("hans's", search="beam").words
    assert "".join(word.candidates[0].segments) == "ɦɑns"


# Hans, Max and Dennis end in the sound of the suffix.
@pytest.mark.parametrize("host", ["hans", "max", "dennis", "thomas"])
def test_a_sound_is_written_once_at_the_join(engine, host):
    assert engine.transcribe(host + "'s") == engine.transcribe(host)


@pytest.mark.parametrize("word", ["baby's", "programma's", "hans's", "taxi'tje"])
def test_the_greedy_candidate_is_the_reading(engine, word):
    assert engine.word_candidates(word, beam_width=1) == [engine.transcribe_word(word)]


def test_each_candidate_of_the_host_takes_the_suffix(engine):
    assert engine.word_candidates("programma's") == [r + "s" for r in engine.word_candidates("programma")]


@pytest.mark.parametrize("marked, ipa", [("báby's", "ˈbeibis"), ("fóto's", "ˈwx")])
def test_a_mark_step_keeps_the_entry_of_the_host(marked, ipa):
    plain = marked.replace("á", "a").replace("ó", "o")
    engine = G2P("nl-BE", pipeline=Pipeline(lexicon=ROWS, mark=lambda text: text.replace(plain, marked)))
    assert engine.transcribe(plain) == ipa


def test_a_mark_step_keeps_the_vowel_that_the_rules_read():
    engine = G2P("nl-BE", pipeline=Pipeline(mark=lambda text: text.replace("opa", "ópa")))
    assert engine.transcribe("opa's") == "ˈoːpaːs"


def test_the_entry_of_the_host_supplies_its_letters():
    engine = G2P("nl-NL", pipeline=Pipeline(lexicon={"słup": "ˈslup"}), on_unmapped="raise")
    [word] = engine.transcribe_detailed("słup's").words
    assert (word.ipa, word.unmapped, word.confidence) == ("ˈslups", (), 1.0)
    assert engine.word_confidence("słup's") == 1.0


def test_the_confidence_is_the_one_of_the_host(engine):
    assert engine.word_confidence("programma's") == engine.word_confidence("programma")


def test_a_digit_or_a_mark_before_the_apostrophe_takes_no_suffix(engine):
    it = engine._interpreter
    assert it._apostrophe_suffix("baby's") == ("baby", "s")
    assert it._apostrophe_suffix("2's") is None and it._apostrophe_suffix("a-'s") is None


@pytest.mark.skipif(shutil.which("luajit") is None, reason="luajit is not installed")
@pytest.mark.parametrize("code", ["nl-NL", "nl-BE"])
def test_the_lua_interpreter_gives_the_same_readings(code, tmp_path):
    words = ["baby's", "Baby’s", "programma's", "da's", "'s", "taxi'tje", "'s's", "x's", "Hans's", "Max’s", "gps'tje", "het's", "'t'tje", "abc'", "e-mail's",
             "video-auto's", "foto's, baby's en 's nachts"]
    ir = build_ir(code, fragments=[{"ir_version": 1, "words": ROWS}])
    path = tmp_path / "ir.json"
    path.write_text(json.dumps(layout.encode(ir)), encoding="utf-8")
    stdin = "".join(" ".join(str(ord(c)) for c in word) + "\n" for word in words)
    proc = subprocess.run(["luajit", str(LUA), str(path), "1"], input=stdin, capture_output=True, text=True, check=True)
    lines = ["".join(chr(int(x)) for x in line.split()) for line in proc.stdout.split("\n")[:-1]]
    interpreter = Interpreter(ir)
    assert lines == [interpreter.transcribe(word) for word in words]
