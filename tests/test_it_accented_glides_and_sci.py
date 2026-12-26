"""The accented rising diphthongs and the long [ʃ] of ⟨sci⟩ in Italian.

Stress and hiatus are the readings of the CLIPS lexicon; the geminates follow
the notation of the spec. The class is in Bertinetto & Loporcaro (2005, Table 2,
p. 138); più /pju/ and può /ˈpwɔ/ are DìPIn headwords (Canepari 2026).
"""
import pytest

from orthography2ipa import G2P

LECTS = ("it-IT", "it-IT-x-toscana", "it-IT-x-marche", "it-IT-x-roma",
         "it-IT-x-umbria")

GLIDE = {"più": "ˈpju", "può": "ˈpwɔ", "piè": "ˈpjɛ", "perlopiù": "perloˈpju",
         "cambiò": "kamˈbjɔ"}
HIATUS = {"inviò": "iɱviˈɔ", "rinviò": "riɱviˈɔ", "spiò": "spiˈɔ",
          "traviò": "traviˈɔ", "continuò": "kontinuˈɔ", "abituò": "abituˈɔ",
          "costruì": "kostruˈi", "contribuì": "kontribuˈi"}
LONG = {"uscire": "uʃˈʃire", "uscita": "uʃˈʃita", "lasci": "ˈlaʃʃi",
        "pesci": "ˈpeʃʃi", "conosci": "koˈnoʃʃi"}
SHORT = {"sci": "ˈʃi", "scirocco": "ʃiˈrokːo", "già": "ˈdʒa", "giù": "ˈdʒu",
         "ciò": "ˈtʃɔ", "seguì": "seˈɡwi", "suoi": "ˈswɔi"}


@pytest.fixture(scope="module", params=LECTS)
def engine(request):
    return G2P(request.param)


@pytest.mark.parametrize("word", GLIDE)
def test_accented_rising_diphthong(engine, word):
    assert engine.transcribe_word(word) == GLIDE[word]


@pytest.mark.parametrize("word", HIATUS)
def test_verb_with_a_hiatus(engine, word):
    assert engine.transcribe_word(word) == HIATUS[word]


@pytest.mark.parametrize("word", LONG)
def test_long_sci_between_vowels(word):
    assert G2P("it-IT").transcribe_word(word) == LONG[word]


@pytest.mark.parametrize("word", SHORT)
def test_unchanged(word):
    assert G2P("it-IT").transcribe_word(word) == SHORT[word]
