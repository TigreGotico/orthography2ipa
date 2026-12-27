"""Dutch ⟨qu⟩ reads [kʋ], and [k] in the French loans the guide lists.

Source:

- P.C. Paardekooper, *ABN-uitspraakgids*, 2nd rev. ed., 1987. Latin
  loans have kw: quota kwota, quantum kwɑntəm (p. 164), equator e'kwatɔr
  (p. 59), aquarel akwa'rɛl (p. 12), eloquent elo'kwɛnt (p. 57). The w is
  labiodental: "De w is in het ABN een liptandklank" (p. XVIII). French
  loans have k: queue kø, quarantaine kɑrɑn'tɛ.nə (p. 164), equipe e'kip
  (p. 59), etiquette eti'kɛtə (p. 60).

nl-BE writes [kw], because its ⟨w⟩ is [w] (Verhoeven 2005, p. 245).
"""
import pytest

from orthography2ipa import G2P

LATIN = ["quota", "quantum"]
FRENCH = ["quotiënt", "etiquette", "croquet",
          "communiqué", "quatre-mains"]
DIALECTS = ["nl-NL", "nl-NL-x-polder", "nl-NL-x-groninge", "nl-NL-x-limburg"]


@pytest.mark.parametrize("lang", DIALECTS + ["nl-BE", "nl-BE-x-antwerp"])
@pytest.mark.parametrize("word", LATIN)
def test_latin_qu_reads_as_kw_spelling(lang, word):
    """The guide writes kw, so ⟨qu⟩ must read like a written ⟨kw⟩."""
    g2p = G2P(lang)
    assert g2p.transcribe(word) == g2p.transcribe(word.replace("qu", "kw"))


@pytest.mark.parametrize("lang", DIALECTS + ["nl-BE", "nl-BE-x-antwerp"])
@pytest.mark.parametrize("word", FRENCH)
def test_listed_french_qu_reads_as_k_spelling(lang, word):
    """The guide writes k, so ⟨qu⟩ must read like a written ⟨k⟩."""
    g2p = G2P(lang)
    assert g2p.transcribe(word) == g2p.transcribe(word.replace("qu", "k"))


# INT gives the vowels and the stress of these words, which a kw or k spelling
# does not show: ˈreː.kʋiː.jɛm, kɔ.ˈloː.kʋiː.jʉm, ˈkøː.
@pytest.mark.parametrize("word, ipa", [
    ("requiem", "ˈreikʋiɛm"), ("colloquium", "kɔˈloukʋiʏm"), ("queue", "ˈkøy"),
])
def test_qu_in_words_with_an_int_reading(word, ipa):
    assert G2P("nl-NL").transcribe_word(word) == ipa


# Paardekooper p. 12: akwa'rɛl; ipadict nl: /aː.kʋaː.ˈrɛl/. A kw spelling is no
# listed word, so it hides the stress.
def test_aquarel_is_stressed_on_the_last_syllable():
    assert G2P("nl-NL").transcribe("aquarel") == "aːkʋaːˈrɛl"
    assert G2P("nl-BE").transcribe("aquarel") == "aːkwaːˈrɛl"


# The written ending -quent carries the stress, and a kw spelling hides it.
# Paardekooper p. 57: elo'kwɛnt; ipadict nl: /eː.loː.ˈkʋɛnt/.
@pytest.mark.parametrize("lang, ipa", [
    ("nl-NL", "eilouˈkʋɛnt"),
    ("nl-NL-x-polder", "eilouˈkʋɛnt"),
    ("nl-NL-x-groninge", "eilouˈkʋɛnt"),
    ("nl-NL-x-limburg", "eilouˈkʋɛnt"),
    ("nl-BE", "eːloːˈkwɛnt"),
    ("nl-BE-x-antwerp", "eːloːˈkwɛnt"),
])
def test_eloquent_is_stressed_on_the_ending(lang, ipa):
    assert G2P(lang).transcribe("eloquent") == ipa


# An invented kw or k spelling closes the first syllable of these words, so it
# reads another vowel there: each has an explicit value. The e of equator and
# frequent is tense in an open syllable (ipadict nl equator /eː.ˈkʋaː.tɔr/,
# frequent /frə.ˈkʋɛnt/ with the reduced form; Gussenhoven 1992, p. 46, for
# [ei]). calqueren is stressed on -que- (ipadict nl /kɑl.ˈkeː.rə/).
@pytest.mark.parametrize("lang, equator, frequent, calqueren", [
    ("nl-NL", "eiˈkʋaːtɔɹ", "freiˈkʋɛnt", "kɑlˈkeᵊrən"),
    ("nl-NL-x-polder", "eiˈkʋaːtɔɹ", "freiˈkʋɛnt", "kɑlˈkeᵊrən"),
    ("nl-NL-x-groninge", "eiˈkʋaːtɔɹ", "freiˈkʋɛnt", "kɑlˈkeᵊrən"),
    ("nl-NL-x-limburg", "eiˈkʋaːtɔr", "freiˈkʋɛnt", "kɑlˈkeᵊrən"),
    ("nl-BE", "eːˈkwaːtɔr̥", "freːˈkwɛnt", "kɑlˈkeːrən"),
    ("nl-BE-x-antwerp", "eːˈkwaːtɔr̥", "fɾeːˈkwɛnt", "kɑlˈkeːɾən"),
])
def test_qu_after_an_open_first_syllable(lang, equator, frequent, calqueren):
    g2p = G2P(lang)
    assert g2p.transcribe("equator") == equator
    assert g2p.transcribe("frequent") == frequent
    assert g2p.transcribe("calqueren") == calqueren


@pytest.mark.parametrize("lang, word, ipa", [
    ("nl-NL", "quiz", "ˈkʋɪs"),
    ("nl-NL", "quota", "ˈkʋoutaː"),
    ("nl-BE", "quota", "ˈkwoːtaː"),
])
def test_qu_whole_word(lang, word, ipa):
    assert G2P(lang).transcribe(word) == ipa


@pytest.mark.parametrize("lang", DIALECTS + ["nl-BE", "nl-BE-x-antwerp"])
@pytest.mark.parametrize("word", ["huurquote", "spaarquote", "pubquiz", "dragqueen"])
def test_coda_rules_see_the_k_of_qu(lang, word):
    """A coda consonant before ⟨qu⟩ takes the same value as before a written ⟨kw⟩.

    The voiced obstruent devoices before the [k] (Gussenhoven 1992, p. 46), and
    the nl-BE [r] devoices before it.
    """
    g2p = G2P(lang)
    assert g2p.transcribe(word) == g2p.transcribe(word.replace("qu", "kw"))


def test_enquete_qu_is_plain_k():
    """Paardekooper p. 58 has ɑŋ'kɛ.tə and INT ɑŋ.ˈkɛː.tə."""
    assert G2P("nl-NL").transcribe("enquête") == "ɑŋˈkɛːtə"


def test_unlisted_inflection_keeps_k_labiodental():
    """A stated gap: the rule lists headwords, so a plural is not reached."""
    assert "kʋ" in G2P("nl-NL").transcribe("etiquettes")


@pytest.mark.parametrize("lang, ipa", [("nl-NL", "eiˈkip"), ("nl-NL-x-limburg", "eiˈkip"), ("nl-BE", "eːˈkip")])
def test_equipe_has_no_final_vowel(lang, ipa):
    """Paardekooper 1987, p. 59: e'kip. INT pronunciation data: eː.ˈkiːp."""
    assert G2P(lang).transcribe("equipe") == ipa
