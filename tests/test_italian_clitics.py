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
    ("guardami", "ˈɡwardami"), ("scusami", "ˈskuzami"), ("aiutami", "aˈjutami"),
    ("prendilo", "ˈprɛndilo"), ("mettila", "ˈmetːila"), ("dimmelo", "ˈdimːelo"),
    ("inviami", "iɱˈviami"), ("mandaglielo", "ˈmandaʎʎelo"),
    # second person plural and first person plural
    ("aiutatemi", "ajuˈtatemi"), ("prendetelo", "prenˈdetelo"),
    ("andiamocene", "anˈdjamotʃene"),
    # gerund
    ("facendolo", "faˈtʃɛndolo"), ("trovandola", "troˈvandola"),
    ("dicendoglielo", "diˈtʃɛndoʎʎelo"), ("guardandosela", "ɡwarˈdandosela"),
    # infinitive
    ("prenderlo", "ˈprɛnderlo"), ("smetterla", "ˈzmetːerla"),
    ("esserci", "ˈɛsːertʃi"), ("andarmene", "anˈdarmene"),
    ("averla", "aˈverla"), ("chiederglielo", "ˈkjɛderʎelo"),
    ("poter", "poˈter"), ("andar", "anˈdar"),
])
def test_the_verb_keeps_its_stress(it, word, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("catene", "kaˈtene"), ("diversi", "diˈvɛrsi"), ("amici", "aˈmitʃi"),
    ("europa", "ewˈrɔpa"), ("legami", "leˈɡami"),
])
def test_a_noun_or_an_adjective_is_not_a_verb_form(it, word, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("trovandosi", "troˈvandosi"), ("cercasi", "ˈtʃerkasi"), ("vendesi", "ˈvendesi"),
])
def test_the_enclitic_si_is_voiceless(it, word, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("ozono", "odˈdzɔno"), ("azalea", "addzaˈlɛa"), ("bazar", "badˈdzar"),
    # the plural of a noun in -zio, and the exceptions of the source
    ("negozi", "neˈɡɔttsi"), ("lazo", "ˈlattso"),
])
def test_one_z_between_vowels(it, word, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("neutro", "ˈnɛwtro"), ("feudo", "ˈfɛwdo"), ("duetto", "duˈetːo"),
    ("contemporanei", "kontempoˈranej"), ("idonei", "iˈdɔnej"),
    ("ebrei", "eˈbrɛj"), ("triumviro", "triˈumviro"), ("elixir", "eliɡˈzir"),
    ("fluente", "fluˈɛnte"), ("altresì", "altreˈsi"), ("asincrono", "aˈsiŋkrono"),
])
def test_dipin_headwords(it, word, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    # an agent noun in -trici and a noun in -ificio have the penult stress of their singular
    ("scrittrici", "skriˈtːritʃi"), ("programmatrici", "proɡramːaˈtritʃi"),
    ("panifici", "paniˈfitʃi"), ("chilometrici", "kiloˈmetritʃi"), ("altimetrici", "altiˈmetritʃi"),
    # these only look like a verb and a pronoun
    ("lucerne", "luˈtʃerne"), ("lamberti", "lamˈberti"), ("epiteli", "epiˈteli"),
    ("miceli", "miˈtʃeli"), ("quartili", "kwarˈtili"), ("versaci", "verˈsatʃi"),
    ("emocromatosi", "emokromaˈtozi"), ("edematosi", "edemaˈtozi"), ("toxoplasmatosi", "toksoplazmaˈtozi"),
    ("vellutosi", "velːuˈtozi"), ("adenomatosi", "adenomaˈtɔzi"),
])
def test_a_general_ending_leaves_the_other_nouns_alone(it, word, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("psoriasi", "psoˈriazi"), ("celiaco", "tʃeˈliako"), ("celiaci", "tʃeˈliatʃi"), ("iliaco", "iˈliako"),
])
def test_a_stressed_i_before_a_is_a_nucleus(it, word, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    # the verb form alone: ˈmesːo, ˈdetːo, akˈkɔrto, ˈzveʎʎa, iɱˈvia, ˈnaviɡa
    ("fermatosi", "ferˈmatosi"), ("trasformatosi", "trasforˈmatosi"),
    ("messosi", "ˈmesːosi"), ("dettomi", "ˈdetːomi"), ("accortosi", "aˈkːɔrtosi"),
    ("svegliami", "ˈzveʎʎami"), ("inviagli", "iɱˈviaʎʎi"), ("navigalo", "ˈnaviɡalo"),
])
def test_an_imperative_keeps_the_stress_of_the_verb(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa
