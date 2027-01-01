"""A compound reads its listed last part as the word on its own (3.5.6).

INT pronunciation data: team /ˈtim/, station /staː.ˈʃɔn/, busstation /ˈbʉ.stɑ.tʃɔn/.
"""
import json
import shutil
import subprocess
import unicodedata
from pathlib import Path

import pytest

from orthography2ipa import G2P, Pipeline
from orthography2ipa.exceptions import UnmappedScriptError
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter

LUA = Path(__file__).resolve().parent.parent / "scripts" / "ir_lua_cli.lua"
FRAGMENT = json.loads((Path(__file__).parent / "data" / "ir_fragment_compounds.json").read_text(encoding="utf-8"))
ROWS = {"team": "ˈtim", "teams": "ˈtims", "dealer": "ˈdilər", "station": "stɑˈtʃɔn", "manager": "ˈmɛnədʒər",
        "pistool": "piˈstoːl", "daten": "ˈdeːtən", "soldaten": "sɔlˈdaːtən", "politie": "poːˈlisi", "diëtist": "dietɪst"}


@pytest.fixture(scope="module", params=["nl-NL", "nl-BE"])
def engine(request):
    return G2P(request.param, pipeline=Pipeline(lexicon=ROWS, fragments=[FRAGMENT]))


@pytest.mark.parametrize("word, first, last", [
    ("reddingsteam", "reddings", "tim"), ("Reddingsteams", "reddings", "tims"), ("treinstation", "trein", "stɑtʃɔn"),
    ("politiestation", "politie", "stɑtʃɔn"), ("reddingsteammanager", "reddingsteam", "mɛnədʒər"),
])
def test_the_last_part_keeps_its_reading_without_its_stress(engine, word, first, last):
    assert engine.transcribe(word) == engine.transcribe(first) + last


@pytest.mark.parametrize("word, end", [("drugsdealer", "zdilər"), ("boekdealer", "buɡdilər"), ("sportteam", "ɔrtim"), ("neppistool", "nɛpistoːl")])
def test_the_sounds_at_the_seam_meet(engine, word, end):
    ipa = engine.transcribe(word)
    assert ipa.replace("ˈ", "").replace("ɹ", "r").replace("r̥", "r").endswith(end)


def test_a_join_can_name_its_languages():
    """ANS 1.5.2.7: the Netherlands drop the [n] after schwa at the end of a first part."""
    for code, ipa in (("nl-NL", "ˈmɑnətim"), ("nl-BE", "ˈmɑnəntim")):
        engine = G2P(code, pipeline=Pipeline(lexicon=ROWS, fragments=[FRAGMENT]))
        assert engine.transcribe("mannenteam") == ipa


def test_a_first_part_with_no_mark_takes_the_stress_on_its_first_syllable(engine):
    assert "ˈ" not in engine.transcribe("het")
    assert engine.transcribe("hetteam") in ("ˈətim", "ˈɦətim")


@pytest.mark.parametrize("word", ["team", "steam", "xxsteam", "bedaten", "vriendenteamje"])
def test_another_word_is_no_compound(engine, word):
    """The first part has three letters, a vowel and is no unstressed prefix."""
    assert engine._interpreter._last_part(word) is None
    assert engine.transcribe(word) == G2P(engine.lang, pipeline=Pipeline(lexicon=ROWS)).transcribe(word)


def test_a_listed_word_is_not_divided():
    parts = [*FRAGMENT["compounds"]["last_parts"], "kandidaten"]
    engine = G2P("nl-NL", pipeline=Pipeline(lexicon=ROWS, fragments=[{**FRAGMENT, "compounds": {"last_parts": parts}}]))
    plain = G2P("nl-NL")
    assert engine.transcribe("kandidaten") == plain.transcribe("kandidaten")
    assert engine.transcribe("topkandidaten") == plain.transcribe("top") + plain.transcribe("kandidaten").replace("ˈ", "")


def test_the_reading_of_an_entry_is_not_divided(engine):
    assert engine.transcribe("soldaten") == "sɔlˈdaːtən"


@pytest.mark.parametrize("word", ["reddingsteam", "drugsdealer", "treinstation"])
def test_the_greedy_candidate_is_the_reading(engine, word):
    assert engine.word_candidates(word, beam_width=1) == [engine.transcribe_word(word)]


def test_each_candidate_of_the_first_part_takes_the_last_part(engine):
    assert engine.word_candidates("programmateam") == [r + "tim" for r in engine.word_candidates("programma")]
    [beam] = engine.transcribe_detailed("programmateam", search="beam").words
    assert all("".join(path.segments).endswith("tim") for path in beam.candidates)


def test_the_confidence_is_the_one_of_the_first_part(engine):
    assert engine.word_confidence("reddingsteam") == engine.word_confidence("reddings") < 1


@pytest.mark.parametrize("word", ["reddingsteam", "politiestation", "politiestation's", "politieteammanager", "programmadaten"])
def test_both_confidence_methods_agree(engine, word):
    [detail] = engine.transcribe_detailed(word).words
    assert detail.confidence == engine.word_confidence(word)
    assert (detail.confidence == 1) is word.startswith("politie")


def test_the_letters_of_an_entry_are_mapped():
    fragment = {**FRAGMENT, "compounds": {"last_parts": ["słup", "team"]}}
    engine = G2P("nl-NL", on_unmapped="raise", pipeline=Pipeline(lexicon={**ROWS, "słup": "ˈslup"}, fragments=[fragment]))
    for word in ("reddingssłup", "politiesłup", "słupteam", "słupteam's"):
        assert engine.transcribe_detailed(word).words[0].unmapped == ()
    with pytest.raises(UnmappedScriptError):
        engine.transcribe("łateam")


@pytest.mark.parametrize("marked", ["réddingsteam", "reddingstéam", "bedríj\u0301fsteam", "stationteám", "wijkstatíon"])
def test_a_mark_stage_keeps_the_last_part(marked):
    """⟨j⟩ with an acute has no single character."""
    bare = unicodedata.normalize("NFC", "".join(c for c in unicodedata.normalize("NFD", marked) if not unicodedata.combining(c)))
    last = "tim" if bare.endswith("team") else "stɑtʃɔn"
    engine = G2P("nl-NL", pipeline=Pipeline(lexicon=ROWS, fragments=[FRAGMENT],
                                            mark=lambda text: text.replace(bare, marked)))
    assert engine.transcribe(bare).endswith(last)
    assert engine.transcribe(f"{bare}'s").endswith(f"{last}s")


@pytest.mark.parametrize("row", [("sportclubteam", "sportteam"), ("spórtclubteam", "sportteam")])
def test_a_respelled_compound_keeps_its_letters(row):
    """A ``respell`` row that fits only the marked or only the bare spelling."""
    fragment = {**FRAGMENT, "respell": {"words": dict([row])}}
    engine = G2P("nl-NL", pipeline=Pipeline(lexicon=ROWS, fragments=[fragment],
                                            mark=lambda text: text.replace("sportclubteam", "spórtclubteam")))
    plain = G2P("nl-NL", pipeline=Pipeline(lexicon=ROWS, fragments=[FRAGMENT]))
    read = "spórtclubteam" if row[0] == "sportclubteam" else "sportteam"
    assert engine.transcribe("sportclubteam") == plain.transcribe(read)


def test_the_confidence_does_not_depend_on_the_normal_form(engine):
    assert engine.word_confidence(unicodedata.normalize("NFD", "diëtiststation")) == engine.word_confidence("diëtiststation") == 1


def test_a_beam_path_has_no_stress_mark(engine):
    [beam] = engine.transcribe_detailed("designatieteam", search="beam").words
    assert beam.ipa.index("ˈ") > 0
    assert "".join(beam.candidates[0].segments) == beam.ipa.replace("ˈ", "")


def test_a_code_out_of_scope_has_no_table():
    assert "compounds" not in build_ir("nl-NL-x-polder", fragments=[FRAGMENT])["word"]
    assert "last_parts" not in layout.manifest(build_ir("nl-NL"))


def test_the_manifest_names_the_field():
    ir = build_ir("nl-NL", fragments=[FRAGMENT])
    assert "last_parts=1" in layout.manifest(ir).split(";")
    assert layout.min_spec_version(ir) == "1.8"


@pytest.mark.parametrize("change, message", [
    ({"last_parts": []}, "non-empty 'last_parts'"), ({"last_parts": ["Team"]}, "lowercase NFC"), ({"first": []}, "unknown key 'first'"),
    ({"joins": [{"left": "t", "right": "t", "left_out": ""}]}, "are required"), ({"joins": [["t", "t", "", "t"]]}, "are required"),
    ({"joins": [{"left": "", "right": "t", "left_out": "", "right_out": "t"}]}, "left not empty"),
    ({"joins": None}, "a list is required"), ({"joins": 5}, "a list is required"), ({"last_parts": ["e-mail"]}, "must be a letter"),
])
def test_a_malformed_table_is_refused(change, message):
    with pytest.raises(ValueError, match=message):
        build_ir("nl-NL", fragments=[{**FRAGMENT, "compounds": {**FRAGMENT["compounds"], **change}}])


def test_a_table_needs_langs():
    with pytest.raises(ValueError, match="needs langs"):
        build_ir("nl-NL", fragments=[{k: v for k, v in FRAGMENT.items() if k != "langs"}])


@pytest.mark.skipif(shutil.which("luajit") is None, reason="luajit is not installed")
@pytest.mark.parametrize("code", ["nl-NL", "nl-BE"])
def test_the_lua_interpreter_gives_the_same_readings(code, tmp_path):
    words = ["reddingsteam", "REDDINGSTEAM", "drugsdealer", "boekdealer", "sportteam", "neppistool", "diëtistteam", "soldaten", "steam",
             "bedaten", "reddingsteammanager", "reddingsteam's", "politiestation in het treinstation", "zee-team", "team"]
    ir = build_ir(code, fragments=[FRAGMENT, {"ir_version": 1, "words": ROWS}])
    path = tmp_path / "ir.json"
    path.write_text(json.dumps(layout.encode(ir)), encoding="utf-8")
    stdin = "".join(" ".join(str(ord(c)) for c in word) + "\n" for word in words)
    proc = subprocess.run(["luajit", str(LUA), str(path), "1"], input=stdin, capture_output=True, text=True, check=True)
    lines = ["".join(chr(int(x)) for x in line.split()) for line in proc.stdout.split("\n")[:-1]]
    interpreter = Interpreter(ir)
    assert lines == [interpreter.transcribe(word) for word in words]
