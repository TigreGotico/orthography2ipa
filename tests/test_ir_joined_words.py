"""A hyphen run whose joined spelling has an override is one word (3.11).

Each expected reading is the row the test supplies, so the engine under test
is not the source of the gold.
"""
import json
from pathlib import Path

import pytest

from orthography2ipa import G2P, Pipeline
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir

FRAGMENT = json.loads((Path(__file__).parent / "data" / "ir_fragment_joined.json").read_text(encoding="utf-8"))
ROWS = {"e-mail": "ˈimejl", "wi-fi": "wajˈfaj", "abat-jour": "ˌabaˈʒuɾ"}


def engine(rows=ROWS, lang="nl-NL"):
    return G2P(lang, pipeline=Pipeline(lexicon=rows))


@pytest.mark.parametrize("text", ["e-mail", "E-mail", "e‐mail", "e‑mail"])
def test_a_listed_run_reads_its_row(text):
    g = engine()
    assert g.transcribe(text) == "ˈimejl"
    assert g.transcribe_word(text) == "ˈimejl"


def test_the_run_is_one_word():
    words = engine().transcribe_detailed("de wi-fi, thuis").words
    assert [w.word for w in words] == ["de", "wi-fi", "thuis"]
    assert words[1].ipa == "wajˈfaj"


@pytest.mark.parametrize("text, run", [("e-mail-adres", ["ˈimejl", "adres"]),
                                       ("test-e-mail", ["test", "ˈimejl"]),
                                       ("wi-fi-e-mail", ["wajˈfaj", "ˈimejl"])])
def test_a_shorter_run_inside_a_longer_one(text, run):
    g = engine()
    expected = " ".join(part if part in ROWS.values() else g.transcribe(part) for part in run)
    assert g.transcribe(text) == expected


@pytest.mark.parametrize("text", ["e - mail", "e--mail", "e–mail", "bel-etage"])
def test_a_run_with_no_row_is_read_by_its_parts(text):
    assert engine().transcribe(text) == engine(rows={}).transcribe(text)


def test_the_bound_is_eight_parts():
    eight = "um-dois-três-quatro-cinco-seis-sete-oito"
    g = engine({eight: "ˈojtu", eight + "-nove": "ˈnɔv"}, "pt-PT")
    assert g.transcribe(eight) == "ˈojtu"
    assert g.transcribe(eight + "-nove") == "ˌojtu " + g.transcribe("nove")


def test_an_elided_clitic_counts_only_before_the_first_hyphen():
    g = engine({"água": "ˈaɣwɐ", "abat-jour": "abaˈʒuɾ"}, "pt-PT")
    assert [w.word for w in g.transcribe_detailed("abat-d'água").words] == ["abat", "d'água"]
    [word] = g.transcribe_detailed("d'abat-jour").words
    assert word.word == "d'abat-jour"
    assert word.ipa.endswith("abaˈʒuɾ")


def test_a_compound_marks_the_listed_run_as_one_element():
    g = engine(lang="pt-PT")
    assert g.transcribe("abat-jour-azul").startswith("ˌabaˌʒuɾ ")
    assert g.transcribe_word("abat-jour-azul") == g.transcribe("abat-jour-azul").replace(" ", "")


def test_a_sandhi_rule_reads_the_joined_spelling_of_the_merged_word():
    fragment = {"ir_version": 1, "sandhi": [{"left": "$", "left_out": "X", "pause": True,
                                             "left_joined_spelling": "^e-mail-adres$"}]}
    g = G2P("nl-NL", pipeline=Pipeline(lexicon=ROWS, fragments=[fragment]))
    assert g.transcribe("e-mail-adres").endswith("X")


def test_a_right_joined_pattern_does_not_match_a_run_no_hyphen_joins():
    """PT_VERB_CLITIC_OPEN_O: in ⟨coro controlo-me⟩ the clitic follows controlo, not coro."""
    g = engine({"controlo-me": "kõˈtɾolumɨ"}, "pt-PT")
    assert g.transcribe("o coro controlo-me") == "u ˈkoɾu kõˈtɾolumɨ"


@pytest.mark.parametrize("hyphen", ["-", "‐", "‑"])
def test_the_joined_spelling_of_a_run_writes_u002d(hyphen):
    fragment = {"ir_version": 1, "sandhi": [{"left": "$", "left_out": "X", "pause": True,
                                             "left_joined_spelling": "^e-mail(?:-adres)?$"}]}
    g = G2P("nl-NL", pipeline=Pipeline(lexicon=ROWS, fragments=[fragment]))
    assert g.transcribe(f"e{hyphen}mail") == "ˈimejlX"
    assert g.transcribe(f"e{hyphen}mail{hyphen}adres").endswith("X")


def test_a_mark_stage_keeps_the_lexicon_key():
    g = G2P("nl-NL", pipeline=Pipeline(lexicon=ROWS, mark=lambda text: text.replace("i", "í")))
    assert g.transcribe("e-mail") == "ˈimejl"


def test_the_manifest_names_a_hyphenated_override():
    names = dict(item.split("=") for item in layout.manifest(build_ir("pt-PT", fragments=[FRAGMENT])).split(";"))
    assert names["joined_words"] == "1"
    assert layout.min_spec_version(build_ir("pt-PT", fragments=[FRAGMENT])) == "1.6"
    assert "joined_words" not in layout.manifest(build_ir("pt-PT"))
