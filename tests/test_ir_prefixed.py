"""``stress.prefixed``: a separable prefix leaves the reading of its base unchanged (docs/ir/o2i-ir-v1.md, 3.11)."""
import dataclasses
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from orthography2ipa import G2P, get
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter
from orthography2ipa.json_loader import build_stress_rules

LUA = Path(__file__).resolve().parent.parent / "scripts" / "ir_lua_cli.lua"
FRAGMENT = json.loads((Path(__file__).parent / "data" / "ir_fragment_prefixes.json").read_text(encoding="utf-8"))
SPLITS = [
    ("resoral", ("ri", "soral", "")),
    ("Resoral", ("ri", "soral", "")),
    ("resorais", ("ri", "sorais", "")),        # a neutral ending is taken off the base
    ("sobreanel", ("ˌsobrɨ", "anel", "ɾ")),
    ("resto", None),                           # the rest is no base
    ("re", None),
    ("sobre", None),
    ("soral", None),
]


def ir():
    return layout.encode(build_ir("pt-PT", fragments=[FRAGMENT]))


@pytest.mark.parametrize("word, split", SPLITS)
def test_the_split(word, split):
    assert Interpreter(ir()).prefix_split(word) == split


def test_the_base_keeps_its_reading_and_the_link_stands_before_a_vowel():
    interpreter = Interpreter(ir())
    soral, anel = interpreter.transcribe("soral"), interpreter.transcribe("anel")
    assert not soral.startswith("ˈ")
    assert interpreter.transcribe("resoral") == "ˌri" + soral
    assert interpreter.transcribe("sobresoral") == "ˌsobrɨ" + soral
    assert interpreter.transcribe("sobreanel") == "ˌsobrɨɾ" + anel


@pytest.mark.skipif(shutil.which("luajit") is None, reason="luajit is not installed")
def test_the_lua_interpreter_gives_the_same_readings(tmp_path):
    path = tmp_path / "ir.json"
    path.write_text(json.dumps(ir()), encoding="utf-8")
    stdin = "".join(" ".join(str(ord(c)) for c in word) + "\n" for word, _ in SPLITS)
    proc = subprocess.run(["luajit", str(LUA), str(path), "1"], input=stdin, capture_output=True, text=True, check=True)
    lines = ["".join(chr(int(x)) for x in line.split()) for line in proc.stdout.split("\n")[:-1]]
    interpreter = Interpreter(ir())
    assert lines == [interpreter.transcribe(word) for word, _ in SPLITS]


def test_the_field_needs_spec_version_1_5():
    assert layout.min_spec_version(ir()) == "1.5"
    assert "prefixed" not in build_ir("es-ES")["stress"]


@pytest.mark.parametrize("key, bad", [("noncohering_prefixes", {"re": ""}), ("noncohering_prefix_bases", {"re": [""]})])
def test_a_wrong_table_is_refused(key, bad):
    with pytest.raises(ValueError, match=key):
        build_stress_rules({key: bad})


@pytest.mark.parametrize("code, word, ipa", [
    # Jones 1922 §613-§616 (pp. 120-121): the original word keeps its stress; the reading of the base is the CMUdict one
    ("en-GB", "unhappy", "ʌnˈhæpi"), ("en-GB", "uncertain", "ʌnˈsɜːtən"), ("en-GB", "unprepared", "ˌʌnpɹɪˈpɛəd"),
    ("en-GB", "overact", "ˌəʊvəɹˈækt"), ("en-GB", "overpaid", "ˌəʊvəˈpeɪd"),
    ("en-US", "rebuilds", "ɹiˈbɪldz"), ("en-US", "overact", "ˌoʊvɚˈækt"), ("en-US", "uninspired", "ˌʌnɪnˈspaɪəɹd"),
    ("en-IE", "overpaid", "ˌəʊvəɹˈpeɪd"),  # stress_base: only the readings of the prefixes differ from en-GB
    # a prefix that is not separable: president keeps its first stress, recoil and rescind have the last (CMUdict)
    ("en-US", "president", "ˈpɹɛzɪdənt"), ("en-US", "recoil", "ɹɪˈkɔɪl"), ("en-US", "rescind", "ɹɪˈsɪnd"),
])
def test_english(code, word, ipa):
    assert G2P(code).transcribe_word(word) == ipa


def test_stress_base_changes_only_the_keys_of_the_own_block():
    british, american = (dataclasses.asdict(get(code).stress) for code in ("en-GB", "en-US"))
    assert {key for key in british if british[key] != american[key]} == {"noncohering_prefixes", "noncohering_prefix_links", "notes"}


@pytest.mark.parametrize("words, british, american", [
    # Jones 1919, English Pronouncing Dictionary, at each entry; CMUdict for en-US.
    ("supervisor supervisors", "ˈsuːpəvaɪzə ˈsuːpəvaɪzəz", "ˈsupɚvaɪzɚ ˈsupɚvaɪzɚz"),
    ("premier premiers", "ˈpɹɛmɪə ˈpɹɛmɪəz", "pɹɛˈmɪɹ pɹɛˈmɪɹz"),
    ("premiere premieres", "ˈpɹɛmɪɛə ˈpɹɛmɪɛəz", "pɹɛˈmɪɹ pɹɛˈmɪɹz"),
    ("reputable disreputable", "ˈɹɛpjʊtəbəl dɪsˈɹɛpjʊtəbəl", "ˈɹɛpjətəbəl dɪsˈɹɛpjətəbəl"),
    ("prerequisite prerequisites", "pɹiːˈɹɛkwɪzɪt pɹiːˈɹɛkwɪzɪts", "pɹiˈɹɛkwəzɪt pɹiˈɹɛkwəzɪts"),
    ("discount discounted", "ˈdɪskaʊnt ˈdɪskaʊntɪd", "ˈdɪskaʊnt ˈdɪskaʊntɪd"),
    ("transfer transfers", "ˈtɹænsfə ˈtɹænsfəz", "ˈtɹænsfɚ ˈtɹænsfɚz"),
    ("transform transforms", "tɹænˈsfɔːm tɹænˈsfɔːmz", "tɹænˈsfɔɹm tɹænˈsfɔɹmz"),
    ("research researching", "ɹɪˈsɜːtʃ ɹɪˈsɜːtʃɪŋ", "ˈɹisɝtʃ ˈɹisɝtʃɪŋ"),
    ("retreat reclaim", "ɹɪˈtɹiːt ɹɪˈkleɪm", "ɹɪˈtɹit ɹɪˈkleɪm"),
    ("remit remitted", "ɹɪˈmɪt ɹɪˈmɪtɪd", "ɹɪˈmɪt ɹɪˈmɪtɪd"),
    ("resound redouble", "ɹɪˈzaʊnd ɹɪˈdʌbəl", "ɹɪˈzaʊnd ɹɪˈdʌbəl"),
    ("display distort", "dɪˈspleɪ dɪˈstɔːt", "dɪˈspleɪ dɪˈstɔɹt"),
])
def test_a_prefix_that_is_not_separable(words, british, american):
    for code, expected in (("en-GB", british), ("en-US", american)):
        assert [G2P(code).transcribe_word(word) for word in words.split()] == expected.split()
