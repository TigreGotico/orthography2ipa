"""Afrikaans inherits the allophone rules of nl-NL, but the evidence for most of them is Dutch only."""
import json
from pathlib import Path

import pytest

import orthography2ipa
from orthography2ipa import G2P

DATA = Path(orthography2ipa.__file__).parent / "data"
#: Dutch rules that hold for Afrikaans too: final devoicing, French ⟨qu⟩ and -lik.
SHARED = {"NL_CODA_DEVOICE_G", "NL_CODA_DEVOICE_V", "NL_CODA_DEVOICE_Z", "NL_QU_FRENCH_K", "NL_LIJK_SCHWA"}


def _rule_ids(code):
    return {rule["id"] for rule in json.loads((DATA / f"{code}.json").read_text(encoding="utf-8"))["allophone_rules"]}


def test_each_dutch_rule_is_shared_or_stated_by_afrikaans():
    assert _rule_ids("nl-NL") - _rule_ids("af") == SHARED


# WikiPron gives dwaal [dvɑːl]; Wissing 2020 gives short ⟨i⟩ as [ə].
@pytest.mark.parametrize("word, ipa", [
    ("dwaal", "ˈdvɑːl"),
    ("aanbid", "ˈɑːnbət"),
    ("beperking", "ˈbɛpərkəŋ"),
    ("duikweg", "ˈdœykvəx"),
    ("misdaadtoneel", "ˈməsdɑːtɔniəl"),
    ("energie", "ˈɛnərxi"),
])
def test_dutch_rules_do_not_reach_afrikaans(word, ipa):
    assert G2P("af").transcribe(word) == ipa
