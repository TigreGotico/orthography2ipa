"""Frequent Italian words whose stress or vowel height the spelling does not show.

Each page is that of the headword in DìPIn (Canepari 2026). An inflected form gives the page of its headword.
"""
import pytest

from orthography2ipa import G2P

HEIGHT = [
    ("volta", 479, "ˈvɔlta"), ("donna", 461, "ˈdɔnːa"), ("guerra", 546, "ˈɡwɛrːa"), ("corpo", 420, "ˈkɔrpo"),
    ("adesso", 237, "aˈdɛsːo"), ("tesoro", 913, "teˈzɔro"), ("forza", 505, "ˈfɔrtsa"), ("gioco", 529, "ˈdʒɔko"),
    ("verso", 959, "ˈvɛrso"), ("resta", 803, "ˈrɛsta"), ("restano", 803, "ˈrɛstano"), ("porta", 765, "ˈpɔrta"),
    ("vangelo", 951, "vanʲˈdʒɛlo"), ("credito", 426, "ˈkredito"),
]
STRESS = [
    ("difficile", 452, "diˈfːitʃile"), ("epoca", 479, "ˈɛpoka"), ("secolo", 849, "ˈsɛkolo"),
    ("zucchero", 989, "ˈdzukːero"), ("filosofo", 499, "fiˈlɔzofo"), ("scientifico", 844, "ʃenˈtifiko"),
    ("sifilide", 863, "siˈfilide"), ("amano", 108, "ˈamano"), ("parlino", 109, "ˈparlino"),
]
HIATUS = [
    ("periodo", 739, "peˈriodo"), ("borghesia", 326, "borɡeˈzia"), ("zodiaco", 988, "dzoˈdiako"),
    ("triade", 931, "ˈtriade"), ("pendio", 735, "penˈdio"), ("diluito", 452, "diluˈito"),
    ("sceicco", 841, "ʃeˈikːo"),
]


@pytest.fixture(scope="module")
def italian():
    return G2P("it-IT")


@pytest.mark.parametrize(("word", "page", "ipa"), [*HEIGHT, *STRESS, *HIATUS])
def test_word(italian, word, page, ipa):
    assert italian.transcribe_word(word) == ipa, f"DìPIn p. {page}"
