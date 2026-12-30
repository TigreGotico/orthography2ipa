"""Dutch function words in a sentence, old spellings in names, and the seams of two compounds."""
from dataclasses import replace

import pytest

from orthography2ipa import G2P, get


# ANS §1.7.1.3: "functiewoorden krijgen normaal gesproken geen zinsaccent".
def test_function_words_have_no_mark_and_a_full_vowel():
    text = "Er was een man en hij had het met de hond van zijn vrouw."
    assert G2P("nl-NL").transcribe(text) == "ɛɹ ʋɑs ən ˈmɑn ɛn ɦɛi ɦɑt ət mɛt də ˈɦɔnt vɑn zɛin ˈvrɑu"


def test_en_differs_from_een():
    g = G2P("nl-NL")
    assert (g.transcribe("en"), g.transcribe("een")) == ("ɛn", "ən")


def test_a_caller_can_choose_the_full_het():
    spec = get("nl-NL")
    g = G2P("nl-NL", spec=replace(spec, word_exceptions={**spec.word_exceptions, "het": "ɦɛt"}))
    assert g.transcribe("het huis") == "ɦɛt ˈɦœys"


def test_afrikaans_keeps_its_own_list():
    assert "van" not in get("af").stress.cliticless_words


# Stroop (2017) on ⟨uy uij⟩. WikiPron: Cruyff krœy̯f, Bruynzeel brœy̯nzeːl. INT: erlenmeyer ˈɛr.lə.mɛi.jər.
@pytest.mark.parametrize("word, ipa", [
    ("cruyff", "ˈkrœyf"), ("bruynzeel", "ˈbrœynzeil"), ("kruijff", "ˈkrœyf"), ("heijn", "ˈɦɛin"), ("meijer", "ˈmɛiəɹ")])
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
