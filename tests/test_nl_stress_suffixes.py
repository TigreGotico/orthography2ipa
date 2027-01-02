"""The place of the stress in Dutch words with a learned suffix. Source: the INT pronunciation data (2023)."""
import pytest

from orthography2ipa import G2P

#: The stressed syllable, counted from the end, as INT divides the word: neː.joː.ˈfiːt is 1, hiː.droː.ˈliːː.zə is 2.
INT = {
    1: "neofiet antraciet fabuleus lumineus isomorf amorf holoceen orthodox "
       "acetyleen astronaut polygoon pentagoon sarcofaag grotesk goochelarij harlekijn mandarijn pedagogie isotherm".split(),
    2: "hydrolyse pyrolyse moderato staccato arioso herbicide synopsis hypostase panorama protoplasma psoriasis "
       "memento rigoroso".split(),
    3: "personalia floralia aquarium grammaticus".split(),
}
VOWELS = "aeiouyɑɛɪɔʏəøœɒ"


@pytest.fixture(scope="module")
def g2p():
    return G2P("nl-NL")


def stressed_from_the_end(ipa: str) -> int:
    """The number of vowels and diphthongs from the stress mark on."""
    nuclei, before = 0, ""
    for sound in ipa.split("ˈ")[1]:
        nuclei += sound in VOWELS and before + sound not in ("ei", "ou", "øy", "œy", "ɛi", "ɑu")
        before = sound
    return nuclei


@pytest.mark.parametrize("place,word", [(place, word) for place, words in INT.items() for word in words])
def test_the_suffix_places_the_stress(g2p, place, word):
    assert stressed_from_the_end(g2p.transcribe_word(word)) == place


@pytest.mark.parametrize("word", ["domino", "stadium", "bedrijfskrediet"])
def test_the_same_letters_outside_the_suffix(g2p, word):
    """INT: ˈdoː.miː.noː, ˈstaː.diː.jʉm. ANS §1.6.5.1: a compound has the stress on its first part, here bə.ˈdrɛifs."""
    assert stressed_from_the_end(g2p.transcribe_word(word)) == 3


@pytest.mark.parametrize("word,place", [("valentijn", 3), ("constantijn", 3), ("computeren", 3), ("monitoreenheid", 5),
                                        ("spanningscoefficient", 5)])
def test_words_near_a_suffix(g2p, word, place):
    """en.wiktionary: Valentijn ˈvaːlənˌtɛi̯n, Constantijn ˈkɔnstɑnˌtɛi̯n. nl.wiktionary: computeren kɔmˈpjutərə(n)."""
    assert stressed_from_the_end(g2p.transcribe_word(word)) == place
