"""Stress and vowel height of the Italian verb endings.

DìPIn (Canepari 2026), §3.12.6, pp. 108-110, lists the endings and the forms of
essere and avere; each word below is one of its examples or takes its ending.
The geminates follow the notation of the spec.
"""
import pytest

from orthography2ipa import G2P

FORMS = {
    "avevano": "aˈvevano", "andavano": "anˈdavano", "finivano": "fiˈnivano",
    "andarono": "anˈdarono", "poterono": "poˈterono", "finirono": "fiˈnirono",
    "amassero": "aˈmasːero", "volessero": "voˈlesːero",
    "finissero": "fiˈnisːero", "avrebbero": "aˈvrɛbːero",
    "finiscono": "fiˈniskono",
    "avrebbe": "aˈvrɛbːe", "potrei": "poˈtrɛj", "vorrei": "voˈrːɛj",
    "potei": "poˈtej",
    "essere": "ˈɛsːere", "era": "ˈɛra", "erano": "ˈɛrano", "sei": "ˈsɛj",
    "siano": "ˈsiano", "ho": "ˈɔ", "ebbe": "ˈɛbːe", "ebbi": "ˈɛbːi",
    "fossero": "ˈfosːero", "fossimo": "ˈfosːimo",
}
# the same letters outside the verb ending, and the forms of crescere
KEEP = {
    "divano": "diˈvano", "scrivano": "skriˈvano", "nebbia": "ˈnebːja",
    "crebbero": "ˈkrebːero", "telefono": "teˈlɛfono", "lavano": "ˈlavano",
}
ROWS = {**FORMS, **KEEP}


@pytest.fixture(scope="module")
def engine():
    return G2P("it-IT")


@pytest.mark.parametrize("word", ROWS)
def test_verb_form(engine, word):
    assert engine.transcribe_word(word) == ROWS[word]
