"""Italian stress of learned Greek and Latin suffixes.

Every row is a headword of DìPIn (Canepari 2026) at its page, or has a stress
in the Italian FESTIVAL lexicon IFD (Cosi et al., ISTC-CNR). The suffix lists
are on DìPIn p. 99 (-algìa, -ectomìa, -emìa, -fobìa, -logìa, -patìa, -terapìa,
-tomìa, -graﬁa, -geno, -fago, -gono, -cico) and p. 102 (-scopìa). The units
rows follow DìPIn p. 658 (millilitro /mil'lilitro/); -trofia follows Treccani.
"""
import unicodedata

import pytest

from orthography2ipa import G2P

_VOWELS = set("aeiouɛɔ")
_NON_SYLLABIC = "̯"


def _nuclei_after_stressed_vowel(ipa: str) -> int:
    tail = unicodedata.normalize("NFD", ipa.split("ˈ")[1])
    return sum(1 for i, c in enumerate(tail)
               if c in _VOWELS and tail[i + 1:i + 2] != _NON_SYLLABIC) - 1


# suffix, word, form, DìPIn page of the word (stress placed as the entry has it)
HIATUS = [
    ("ologia", "fonologia", "fonoloˈdʒia", 100),
    ("ologia", "cardiologia", "kardjoloˈdʒia", 363),
    ("alogia", "analogia", "analoˈdʒia", 259),
    ("algia", "nevralgia", "nevralˈdʒia", 688),
    ("tomia", "anatomia", "anatoˈmia", 259),
    ("ectomia", "cistectomia", "tʃistektoˈmia", 398),
    ("patia", "cardiopatia", "kardjopaˈtia", 363),
    ("scopia", "endoscopia", "endoskoˈpia", 476),
    ("terapia", "crioterapia", "krjoteraˈpia", 428),
    ("grafia", "ortografia", "ortoɡraˈfia", 99),
    ("grafia", "ecografia", "ekoɡraˈfia", 468),
    ("fobia", "idrofobia", "idrofoˈbia", 559),
    ("plasia", "displasia", "displaˈzia", 456),
    ("trofia", "ipertrofia", "ipertroˈfia", "Treccani"),
    ("trofia", "atrofia", "atroˈfia", "Treccani"),
    ("cemia", "calcemia", "kaltʃeˈmia", 347),
    ("nemia", "anemia", "aneˈmia", 261),
    ("lemia", "alcolemia", "alkoleˈmia", 248),
    ("hemia", "ischemia", "iskeˈmia", 576),
    ("semia", "talassemia", "talasːeˈmia", 901),
]

ANTEPENULT = [
    ("cico", "mucico", "ˈmutʃiko", 676),
    ("cico", "silicico", "siˈlitʃiko", 864),
    ("geno", "lacrimogeno", "lakriˈmɔdʒeno", 592),
    ("geno", "patogeno", "paˈtɔdʒeno", 730),
    ("fago", "esofago", "eˈzɔfaɡo", 484),
    ("gono", "poligono", "poˈliɡono", 759),
    ("gono", "pentagono", "penˈtaɡono", 736),
    ("litro", "millilitro", "miˈlːilitro", 658),
    ("litri", "millilitri", "miˈlːilitri", 658),
]

# IFD words with the stress on the third vowel from the end
IFD_ANTEPENULT = [
    ("cica", "toracica"), ("cici", "eutocici"), ("ciche", "eutociche"),
    ("gena", "alienigena"), ("fagi", "antropofagi"),
]

# Words that end like a listed suffix and keep another stress
COUNTER = [
    ("gloria", "ˈɡlorja", 534), ("bestia", "ˈbestja", 312), ("furia", "ˈfurja", 511),
    ("aria", "ˈarja", 273), ("materia", "maˈterja", 641), ("premia", "ˈpremja", 771),
    ("ingiuria", "inˈdʒurja", 567), ("penuria", "peˈnurja", 736),
    ("antico", "anˈtiko", 264), ("ombelico", "ombeˈliko", 702),
    ("lombrico", "lomˈbriko", 612), ("pudico", "puˈdiko", 781),
    ("perimetro", "peˈrimetro", 739), ("sereno", "seˈreno", 855),
    ("ematuria", "emaˈturja", 474), ("storia", "ˈstorja", "Treccani"),
    ("vescica", "veˈʃika", 959), ("venegono", "veneˈɡɔno", 955),
    ("cartagena", "kartaˈdʒɛna", 367),
]


@pytest.mark.parametrize("suffix,word,expected,page", HIATUS)
def test_stressed_ia_hiatus(suffix, word, expected, page):
    assert word.endswith(suffix)
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("suffix,word,expected,page", ANTEPENULT)
def test_antepenult_suffix(suffix, word, expected, page):
    assert word.endswith(suffix)
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("suffix,word", IFD_ANTEPENULT)
def test_antepenult_suffix_ifd(suffix, word):
    assert word.endswith(suffix)
    ipa = G2P("it-IT").transcribe_word(word)
    assert _nuclei_after_stressed_vowel(ipa) == 2, ipa


@pytest.mark.parametrize("word,expected,page", COUNTER)
def test_counter_example(word, expected, page):
    assert G2P("it-IT").transcribe_word(word) == expected


def test_accademia_keeps_glide():
    assert G2P("it-IT").transcribe_word("accademia").endswith("ˈdemja")


@pytest.mark.parametrize("lect", ["it-IT-x-toscana", "it-IT-x-marche", "it-IT-x-roma", "it-IT-x-umbria"])
def test_lects_inherit_suffix_stress(lect):
    g = G2P(lect)
    assert g.transcribe_word("anatomia").endswith("toˈmia")
    assert g.transcribe_word("patogeno").endswith("dʒeno")
    assert g.transcribe_word("vescica").endswith("ˈʃika")
