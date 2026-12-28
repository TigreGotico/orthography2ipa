"""Frequent Italian words whose stress or vowel height the spelling does not show.

Each page is that of the headword in DìPIn (Canepari 2026). An inflected form gives the page of its headword.
"""
import pytest

from orthography2ipa import G2P, get

HEIGHT = [
    ("adesso", 237, "aˈdɛsːo"),
    ("verso", 959, "ˈvɛrso"),
]
STRESS = [
    ("scientifico", 844, "ʃenˈtifiko"),
]
HIATUS = [
    ("diluito", 452, "diluˈito"),
    # DìPIn prints the frequent word first where a spelling has two readings
    ("esercito", 484, "eˈzɛrtʃito"), ("compito", 410, "ˈkompito"), ("fascino", 493, "ˈfaʃʃino"),
    ("ipotesi", 575, "iˈpɔtezi"), ("collo", 407, "ˈkɔlːo"),
]
# The third person plural keeps the stress and the vowel of the first person, whose page this is.
PLURALS = [
]
INFLECTED = [
]
# An exception or a stress row for a word that no rule reads correctly
WORDS = [
    ("regia", 800, "reˈdʒia"),
    ("neutro", 688, "ˈnɛwtro"),
    ("terapeutico", 910, "teraˈpɛwtiko"),
    ("terapeutiche", 910, "teraˈpɛwtike"),
    ("reuma", 804, "ˈrɛwma"),
]
# The first pages of the dictionary
LETTER_A = [
]
# DìPIn prints the other reading first (I slice, hatchet); this is the frequent word (I accept, affection, accepts).
SECOND_HEADWORD = [
    ("accetta", 231, "aˈtːʃɛtːa"), ("affetto", 239, "aˈfːɛtːo"),
]
UOSO = [
]
# DìPIn has no headword for these; the CLIPS lexicon gives the vowel or the stress.
CLIPS = [
    ("purtroppo", "purˈtrɔpːo"), ("dorme", "ˈdɔrme"), ("coinvolto", "kojɱˈvɔlto"),
    ("inguine", "ˈiŋɡwine"), ("inguini", "ˈiŋɡwini"), ("rispettuoso", "rispetːuˈozo"),
]
DOUBLE_F = [
]


@pytest.fixture(scope="module")
def italian():
    return G2P("it-IT")


@pytest.mark.parametrize(("word", "page", "ipa"), [*HEIGHT, *STRESS, *HIATUS, *PLURALS, *INFLECTED, *WORDS, *LETTER_A, *SECOND_HEADWORD, *UOSO, *DOUBLE_F])
def test_word(italian, word, page, ipa):
    assert italian.transcribe_word(word) == ipa, f"DìPIn p. {page}"


@pytest.mark.parametrize(("word", "ipa"), [("tavolino", "tavoˈlino"), ("regalino", "reɡaˈlino")])
def test_a_diminutive_with_the_spelling_of_a_verb_plural(italian, word, ipa):
    """Tavolino, not *tàvolino*: DìPIn has no page for these words."""
    assert italian.transcribe_word(word) == ipa


@pytest.mark.parametrize("lect", ["toscana", "umbria", "marche", "roma"])
@pytest.mark.parametrize("letter", ["E", "O"])
def test_a_lect_keeps_the_close_words_of_the_parent(lect, letter):
    """The list of a lect replaces the list of it-IT, so a word is close there too, or DìPIn marks it open."""
    def words(code, rule):
        return {word for r in get(code).allophone_rules if r.id == rule for word in r.word or ()}

    close = f"IT_{letter}_CLOSE_HEADWORD"
    lost = words("it-IT", close) - words(f"it-IT-x-{lect}", close)
    assert lost <= words(f"it-IT-x-{lect}", f"IT_{letter}_OPEN_HEADWORD_REGIONAL")


@pytest.mark.parametrize(("lect", "word", "ipa"), [
    ("marche", "svelto", "ˈzvelto"), ("toscana", "coppia", "ˈkopːja"),
])
def test_a_lect_follows_the_mark_of_the_headword(lect, word, ipa):
    assert G2P(f"it-IT-x-{lect}").transcribe_word(word) == ipa
