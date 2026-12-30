"""Old spellings in Dutch names, and the seams of two compounds."""
from dataclasses import replace

import pytest

from orthography2ipa import G2P, get


# Stroop (2017) on ⟨uy uij⟩. WikiPron: Cruyff krœy̯f, Bruynzeel brœy̯nzeːl. INT: erlenmeyer ˈɛr.lə.mɛi.jər, thuya ˈtyː.jaː. WikiPron: kruirad krœy̯rɑt.
@pytest.mark.parametrize("word, ipa", [
    ("cruyff", "ˈkrœyf"), ("bruynzeel", "ˈbrœynzeil"), ("kruijff", "ˈkrœyf"), ("heijn", "ˈɦɛin"), ("meijer", "ˈmɛiəɹ"),
    ("nuyens", "ˈnœyəns"), ("thuya", "ˈtyjaː"), ("kruirad", "ˈkrœyrɑt")])
def test_old_spellings_in_names(word, ipa):
    assert G2P("nl-NL").transcribe_word(word) == ipa


# INT: dooreengooien doːr.ˈeːŋ.ɣoː.jə, computer kɔm.ˈpjuː.tər.
@pytest.mark.parametrize("word", ["aaneengooien", "bijeengooien", "opeengooien", "ineengooien"])
def test_eengooien_keeps_its_g(word):
    assert "eiŋχoːjən" in G2P("nl-NL").transcribe_word(word)


def test_the_mark_stands_before_pj_and_the_written_syllable_stays_closed():
    spec = get("nl-NL")
    g = G2P("nl-NL", spec=replace(spec, word_exceptions={}))
    assert "pj" in spec.stress.mark_onsets and "pj" not in spec.stress.onset_clusters
    assert g.transcribe_word("hapje") == "ˈɦɑpjə"
    from orthography2ipa.stress import syllabify_for_mark
    assert syllabify_for_mark("kɔmpjutəɹ", spec.stress) == ["kɔm", "pju", "təɹ"]
