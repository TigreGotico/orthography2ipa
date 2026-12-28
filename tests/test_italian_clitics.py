"""An Italian verb keeps its stress and its vowel before an enclitic pronoun.

Bertinetto & Loporcaro, "The sound pattern of Standard Italian", JIPA 35(2),
2005, p. 142: stress before the antepenult "is found when the verb hosts one or
more clitics, as these do not alter the stress position: mandaglielo".

The other readings are headwords of Canepari, DìPIn (2026).
"""
import pytest

from orthography2ipa import G2P


@pytest.fixture(scope="module")
def it():
    return G2P("it-IT")


@pytest.mark.parametrize("word, ipa", [
    # imperative
    # second person plural and first person plural
    ("aiutatemi", "ajuˈtatemi"),
    ("andiamocene", "anˈdjamotʃene"),
    # gerund
    ("facendolo", "faˈtʃɛndolo"), ("trovandola", "troˈvandola"),
    ("dicendoglielo", "diˈtʃɛndoʎʎelo"), ("guardandosela", "ɡwarˈdandosela"),
    # infinitive
    ("smetterla", "ˈzmetːerla"),
    ("andarmene", "anˈdarmene"),
    ("averla", "aˈverla"),
])
def test_the_verb_keeps_its_stress(it, word, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("legami", "leˈɡami"),
])
def test_a_noun_or_an_adjective_is_not_a_verb_form(it, word, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("trovandosi", "troˈvandosi"),
])
def test_the_enclitic_si_is_voiceless(it, word, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("azalea", "addzaˈlɛa"),
    # the plural of a noun in -zio, and the exceptions of the source
    ("lazo", "ˈlattso"),
])
def test_one_z_between_vowels(it, word, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("neutro", "ˈnɛwtro"), ("feudo", "ˈfɛwdo"),
    ("ebrei", "eˈbrɛj"),
    ("asincrono", "aˈsiŋkrono"),
])
def test_dipin_headwords(it, word, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    # an agent noun in -trici and a noun in -ificio have the penult stress of their singular
    ("scrittrici", "skriˈtːritʃi"), ("programmatrici", "proɡramːaˈtritʃi"),
    ("panifici", "paniˈfitʃi"), ("chilometrici", "kiloˈmetritʃi"), ("altimetrici", "altiˈmetritʃi"),
    # these only look like a verb and a pronoun
    ("lucerne", "luˈtʃerne"),
    ("quartili", "kwarˈtili"), ("versaci", "verˈsatʃi"),
    ("emocromatosi", "emokromaˈtozi"), ("edematosi", "edemaˈtozi"), ("toxoplasmatosi", "toksoplazmaˈtozi"),
    ("vellutosi", "velːuˈtozi"),
])
def test_a_general_ending_leaves_the_other_nouns_alone(it, word, ipa):
    assert it.transcribe_word(word) == ipa
