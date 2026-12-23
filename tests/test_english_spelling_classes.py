"""English spelling classes that a letter context or a named stem decides.

The en-GB readings are those of Britfone 3.0.1 and the en-US readings those of
CMUdict, in the notation of each spec: a final ⟨le⟩ is [l], where both
dictionaries write [əl]. Britfone has no row for meaningless; WikiPron UK gives
the [ŋl]. The words of KEEP share the letters of a
class and are outside it.
"""
import pytest

from orthography2ipa import G2P

CLASSES = {
    # word: (en-GB, en-US)
    "think": ("ˈθɪŋk", "ˈθɪŋk"), "bank": ("ˈbæŋk", "ˈbæŋk"),
    "single": ("ˈsɪŋɡəl", "ˈsɪŋɡəl"),
    "book": ("ˈbʊk", "ˈbʊk"), "good": ("ˈɡʊd", "ˈɡʊd"),
    "foot": ("ˈfʊt", "ˈfʊt"),
    "told": ("ˈtəʊld", "ˈtoʊld"), "call": ("ˈkɔːl", "ˈkɔl"),
    "talk": ("ˈtɔːk", "ˈtɔk"), "salt": ("ˈsɔːlt", "ˈsɔlt"),
    "want": ("ˈwɒnt", "ˈwɑnt"), "watch": ("ˈwɒtʃ", "ˈwɑtʃ"),
    "kind": ("ˈkaɪnd", "ˈkaɪnd"), "child": ("ˈtʃaɪld", "ˈtʃaɪld"),
    "cars": ("ˈkɑːz", "ˈkɑɹz"), "knows": ("ˈnəʊz", "ˈnoʊz"),
    "horse": ("ˈhɔːs", "ˈhɔɹs"), "nurse": ("ˈnɜːs", "ˈnɝs"),
    "change": ("ˈtʃeɪndʒ", "ˈtʃeɪndʒ"), "taste": ("ˈteɪst", "ˈteɪst"),
}
KEEP = {
    "mankind": ("ˈmænkaɪnd", "ˈmænkaɪnd"),
    "meaningless": ("ˈmiːnɪŋləs", "ˈminɪŋləs"),
    "food": ("ˈfuːd", "ˈfud"), "spooky": ("ˈspuːki", "ˈspuki"),
    "shallow": ("ˈʃæləʊ", "ˈʃæloʊ"), "swam": ("ˈswæm", "ˈswæm"),
    "wagon": ("ˈwæɡən", "ˈwæɡən"), "wind": ("ˈwɪnd", "ˈwɪnd"),
    "children": ("ˈtʃɪldɹən", "ˈtʃɪldɹən"), "bus": ("ˈbʌs", "ˈbʌs"),
    "flower": ("ˈflaʊə", "ˈflaʊɚ"), "growl": ("ˈɡɹaʊl", "ˈɡɹaʊl"),
    "nose": ("ˈnəʊz", "ˈnoʊz"),
}
# closed-class words of the word_exceptions, citation forms
CLOSED = {
    "who": ("huː", "hu"),
    "what": ("wɒt", "wʌt"),
    "would": ("wʊd", "wʊd"),
    "should": ("ʃʊd", "ʃʊd"),
    "could": ("kʊd", "kʊd"),
    "does": ("dʌz", "dʌz"),
    "many": ("ˈmɛni", "ˈmɛni"),
    "any": ("ˈɛni", "ˈɛni"),
    "said": ("sɛd", "sɛd"),
    "again": ("əˈɡɛn", "əˈɡɛn"),
    "because": ("bɪˈkɒz", "bɪˈkɔz"),
    "every": ("ˈɛvɹi", "ˈɛvɹi"),
    "their": ("ðɛə", "ðɛɹ"),
    "there": ("ðɛə", "ðɛɹ"),
    "though": ("ðəʊ", "ðoʊ"),
    "through": ("θɹuː", "θɹu"),
    "enough": ("ɪˈnʌf", "ɪˈnʌf"),
}
ROWS = {**CLASSES, **KEEP}


@pytest.fixture(scope="module")
def engines():
    return G2P("en-GB"), G2P("en-US")


@pytest.mark.parametrize("word", ROWS)
def test_spelling_class(engines, word):
    assert tuple(e.transcribe_word(word) for e in engines) == ROWS[word]


@pytest.mark.parametrize("word", CLOSED)
def test_closed_class_word(engines, word):
    got = tuple(e.transcribe_word(word).replace("ˈ", "") for e in engines)
    assert got == tuple(x.replace("ˈ", "") for x in CLOSED[word])
