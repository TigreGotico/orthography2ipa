"""stress.hiatus_endings: a written ending that makes its last two vowel letters a hiatus.

The synthetic spec has the digraph ia -> ja, as Italian has. The expected
forms of the Italian words come from Canepari, DiPIn 2026, p. 99 (-emia, -logia,
-patia, -fobia end in a stressed hiatus). The frozen list holds the output of
origin/dev for it-IT before the key existed.
"""
import dataclasses
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from pydantic import ValidationError

from orthography2ipa import registry
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter
from orthography2ipa.schema import StressRulesModel
from orthography2ipa.types import LanguageSpec, StressRules

CLI = Path(__file__).parent.parent / "scripts" / "ir_lua_cli.lua"

GRAPHEMES = {c: [c] for c in "bdfgklmnprstvz"}
GRAPHEMES.update({"a": ["a"], "e": ["e"], "i": ["i"], "o": ["o"], "u": ["u"], "ia": ["ja"], "ie": ["je"], "gi": ["dʒ", "dʒi"]})


def build(endings, exceptions=None):
    stress = StressRules(default_position=-2, diphthongs=("ia", "ie"), hiatus_endings=tuple(endings))
    spec = LanguageSpec(code="xx-test", name="Test", script="Latn", family="Test", graphemes=GRAPHEMES,
                        allophones={}, stress=stress, word_exceptions=exceptions)
    return build_ir("xx-test", spec=spec)


def interpreter(endings, exceptions=None):
    return Interpreter(layout.encode(build(endings, exceptions)))


def test_the_ending_makes_the_last_two_vowels_a_hiatus_and_the_penult_takes_stress():
    it = interpreter(["emia", "fobia"])
    assert it.syllabify_text("anemia") == ("a.ne.mi.a", [2])
    assert it.transcribe("anemia") == "aneˈmia"
    assert it.transcribe("fobia") == "foˈbia"


def test_a_key_that_ends_at_the_cut_loses_its_vowel():
    it = interpreter(["logia"])
    assert [t.grapheme for t in it.grapheme_tokens("fonologia")][-3:] == ["g", "i", "a"]
    assert it.transcribe("fonologia") == "fonoloˈgia"
    assert interpreter([]).transcribe("fonologia") == "fonoˈlodʒa"


def test_the_cut_applies_to_each_hyphen_member():
    assert interpreter(["emia"]).transcribe("anemia-anemia") == "aneˈmia aneˈmia"


def test_a_word_shorter_than_the_ending_cuts_nothing():
    assert interpreter(["anemia"]).hiatus_positions("emia") == frozenset()


def test_an_entry_in_decomposed_form_matches_a_composed_word():
    assert build(["e\u0301mia"])["syllable"]["hiatus_endings"] == ["\u00e9mia"]


def test_the_same_vowels_in_a_word_without_the_ending_stay_a_glide():
    it = interpreter(["emia", "fobia"])
    assert it.syllabify_text("balia") == ("ba.lia", [0])
    assert it.transcribe("balia") == "ˈbalja"
    assert it.transcribe("kamia") == "ˈkamja"


def test_a_plural_ending_cuts_before_its_last_letter():
    it = interpreter(["emie"])
    assert it.syllabify_text("anemie") == ("a.ne.mi.e", [2])
    assert it.transcribe("anemie") == "aneˈmie"


def test_overlapping_endings_give_one_cut():
    assert interpreter(["ia", "emia"]).hiatus_positions("anemia") == frozenset({5})
    assert interpreter(["emia"]).hiatus_positions("anemia") == frozenset({5})


def test_the_match_reads_the_lower_case_word():
    it = interpreter(["EMIA"])
    assert it.transcribe("ANEMIA") == "aneˈmia"
    assert it.transcribe("Anemia") == "aneˈmia"


def test_a_word_exception_wins():
    it = interpreter(["emia"], {"anemia": "ˈanemja"})
    assert it.transcribe("anemia") == "ˈanemja"


def test_an_ending_after_a_consonant_cuts_nothing():
    assert interpreter(["mia", "ma"]).hiatus_positions("kama") == frozenset()


def test_no_key_writes_no_field_and_gives_the_glide():
    assert "hiatus_endings" not in build([])["syllable"]
    assert interpreter([]).transcribe("anemia") == "aˈnemja"


def test_the_ir_field_is_sorted_lower_case():
    assert build(["Fobia", "emia"])["syllable"]["hiatus_endings"] == ["emia", "fobia"]


def test_the_schema_refuses_an_empty_ending():
    with pytest.raises(ValidationError, match="non-empty"):
        StressRulesModel(hiatus_endings=[""])


# Output of origin/dev for it-IT, recorded before the key existed.
ITALIAN = [
    ("anemia", "aˈnemja"),
    ("fonologia", "fonoˈlodʒa"),
    ("cardiopatia", "kardjoˈpatja"),
    ("idrofobia", "idroˈfobja"),
    ("balia", "ˈbalja"),
    ("famiglia", "faˈmiʎʎa"),
    ("emicrania", "emiˈkranja"),
    ("storia", "ˈstorja"),
    ("Italia", "iˈtalja"),
    ("grazia", "ˈɡrattsja"),
    ("casa", "ˈkaza"),
    ("cane", "ˈkane"),
    ("gatto", "ˈɡatːo"),
    ("pizza", "ˈpitːsa"),
    ("spaghetti", "spaˈɡetːi"),
    ("città", "tʃiˈtːa"),
    ("perché", "perˈke"),
    ("università", "universiˈta"),
    ("farmacia", "farˈmatʃa"),
    ("democrazia", "demoˈkrattsja"),
    ("allergia", "aˈlːerdʒa"),
    ("energia", "eˈnerdʒa"),
    ("tecnologia", "teknoˈlodʒa"),
    ("biologia", "bjoˈlodʒa"),
    ("industria", "inˈdustrja"),
    ("materia", "maˈterja"),
    ("magia", "ˈmadʒa"),
    ("teoria", "teˈorja"),
    ("scuola", "ˈskwola"),
    ("uomo", "ˈwomo"),
    ("piano", "ˈpjano"),
    ("lingua", "ˈlinɡwa"),
    ("guerra", "ˈɡwerːa"),
    ("cielo", "ˈtʃelo"),
    ("pioggia", "ˈpjodːʒa"),
    ("camicia", "kaˈmitʃa"),
    ("ciliegia", "tʃiˈljedʒa"),
    ("valigia", "vaˈlidʒa"),
    ("bugia", "ˈbudʒa"),
    ("osteria", "oˈsterja"),
    ("Maria", "ˈmarja"),
    ("Sofia", "ˈsofja"),
    ("Lucia", "ˈlutʃa"),
    ("armonia", "arˈmonja"),
    ("genia", "ˈdʒenja"),
    ("fantasia", "fanˈtazja"),
    ("poesia", "poˈezja"),
    ("pazienza", "patˈtsjentsa"),
    ("società", "sotʃeˈta"),
    ("anemie", "aˈnemje"),
]


def test_it_it_without_the_key_gives_the_frozen_output():
    spec = registry.get("it-IT")
    spec = dataclasses.replace(spec, stress=dataclasses.replace(spec.stress, hiatus_endings=()))
    ir = build_ir("it-IT", spec=spec)
    assert "hiatus_endings" not in ir["syllable"]
    it = Interpreter(layout.encode(ir))
    assert [(word, it.transcribe(word)) for word, _ in ITALIAN] == ITALIAN


@pytest.mark.skipif(shutil.which("luajit") is None, reason="luajit is not installed")
def test_the_lua_interpreter_agrees_with_python(tmp_path):
    ir = layout.encode(build(["emia", "fobia", "emie", "logia"]))
    path = tmp_path / "xx-test.json"
    path.write_text(json.dumps(ir, ensure_ascii=False), encoding="utf-8")
    words = ["anemia", "fobia", "balia", "anemie", "ANEMIA", "kamia", "a", "ia", "mia", "fonologia"]
    stdin = "".join(" ".join(str(ord(c)) for c in w) + "\n" for w in words)
    py = Interpreter(json.loads(path.read_text(encoding="utf-8")))
    for mode in ("1", "syllables"):
        proc = subprocess.run(["luajit", str(CLI), str(path), mode], input=stdin, capture_output=True, text=True,
                              check=True)
        lines = [[chr(int(x)) for x in line.split(" | ")[0].split()] for line in proc.stdout.splitlines()]
        got = ["".join(chars) for chars in lines]
        if mode == "1":
            assert got == [py.transcribe(w) for w in words]
        else:
            assert got == [py.syllabify_text(w)[0] for w in words]
    assert got[:2] == ["a.ne.mi.a", "fo.bi.a"]
