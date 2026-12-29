"""Italian stressed -ìa words and the -oide diphthong.

Most rows are headwords of DìPIn (Canepari 2026) at the page named; a row with
the word "entry" in its comment is an example of a suffix entry, and the IFD
rows (Cosi et al., ISTC-CNR) have no DìPIn headword. Stress, hiatus and vowel
quality follow the source; the geminates follow the notation of the spec. The
unmarked ⟨-ia⟩ of ⟨magia, polizia, teoria⟩ is a stressed hiatus there, and the
glide of ⟨colonia, miseria⟩ stays. DìPIn does not tell a hiatus of ⟨oi⟩ from a
diphthong; the ⟨oi⟩ of -oide is a diphthong by the division of De Mauro
(ti | ròi | de), and tests/test_it_oide_plurals.py pins it. DìPIn headwords print
a broad n before a consonant; the place of the nasal follows Bertinetto &
Loporcaro (2005) p. 134.
"""
import pytest

from orthography2ipa import G2P

LECTS = ("it-IT-x-toscana", "it-IT-x-marche", "it-IT-x-roma", "it-IT-x-umbria")

# ending, word, DìPIn page of the word, expected form
ENDINGS = [
    ("nomia", "astronomia", 281, "astronoˈmia"),
    ("nomia", "agronomia", 244, "aɡronoˈmia"),
    ("nomia", "economia", 469, "ekonoˈmia"),
    ("nomia", "autonomia", 286, "awtonoˈmia"),
    ("iatria", "pediatria", 733, "pedjaˈtria"),
    ("iatria", "psichiatria", 780, "psikjaˈtria"),
    ("iatria", "geriatria", 523, "dʒerjaˈtria"),
    ("iatria", "foniatria", 504, "fonjaˈtria"),
    ("metria", "geometria", 523, "dʒeomeˈtria"),
    ("metria", "altimetria", 253, "altimeˈtria"),
    ("metria", "simmetria", 865, "simːeˈtria"),
    ("gogia", "pedagogia", 733, "pedaɡoˈdʒia"),
    ("gogia", "demagogia", 445, "demaɡoˈdʒia"),
    ("tesia", "cortesia", 422, "korteˈzia"),
    ("tesia", "sinestesia", 866, "sinesteˈzia"),
    ("tipia", "linotipia", 608, "linotiˈpia"),
    ("tipia", "stereotipia", 887, "stereotiˈpia"),
    ("stenia", "astenia", 281, "asteˈnia"),
    ("stenia", "neurastenia", 688, "newrasteˈnia"),
    ("plegia", "paraplegia", 725, "parapleˈdʒia"),
    ("plegia", "emiplegia", 475, "emipleˈdʒia"),
    ("rurgia", "chirurgia", 391, "kirurˈdʒia"),
    ("rurgia", "siderurgia", 862, "siderurˈdʒia"),
    ("rurgia", "cardiochirurgia", 363, "kardjokirurˈdʒia"),
    ("turgia", "liturgia", 610, "liturˈdʒia"),
    ("turgia", "drammaturgia", 463, "dramːaturˈdʒia"),
    ("llurgia", "metallurgia", 653, "metalːurˈdʒia"),
    ("nergia", "energia", 476, "enerˈdʒia"),
    ("nergia", "sinergia", 866, "sinerˈdʒia"),
    ("llergia", "allergia", 251, "alːerˈdʒia"),
    ("rragia", "colporragia", 408, "kolporːaˈdʒia"),
    ("rragia", "blenorragia", 319, "blenorːaˈdʒia"),
]

# ending, word, DìPIn page, expected end of the form: the entry has a stressed
# secondary vowel (&lEukope'nia, k&sErosto'mia) that the spec does not read
TAILS = [
    ("penia", "leucopenia", 102, "peˈnia"),  # example of the entry -penia
    ("penia", "trombocitopenia", 102, "peˈnia"),  # entry -penia, IFD word
    ("stomia", "xerostomia", 977, "stoˈmia"),
    ("rragia", "metrorragia", 654, "ːaˈdʒia"),
    ("iatria", "neuropsichiatria", 688, "psikjaˈtria"),
    ("tipia", "monotipia", 667, "tiˈpia"),
]

# word, DìPIn page, expected form: headwords that no listed ending reaches
WORDS = [
    ("pizzeria", 754, "pitːseˈria"),
    ("galleria", 515, "ɡalːeˈria"),
    ("ironia", 576, "iroˈnia"),
    ("democrazia", 445, "demokratˈtsia"),
    ("burocrazia", 339, "burokratˈtsia"), ("aristocrazia", 274, "aristokratˈtsia"),
    ("batteria", 302, "batːeˈria"),
    ("libreria", 606, "libreˈria"),
    ("categoria", 375, "kateɡoˈria"),
    ("mania", 631, "maˈnia"),
    ("zia", 986, "ˈdzia"), ("via", 961, "ˈvia"),
    # already read as a hiatus before the change
    ("anatomia", 259, "anatoˈmia"),
    ("emorragia", 475, "emorːaˈdʒia"), ("anestesia", 261, "anesteˈzia"),
    ("nostalgia", 694, "nostalˈdʒia"), ("lombalgia", 612, "lombalˈdʒia"),
    ("cardiopatia", 363, "kardjopaˈtia"), ("ecografia", 99, "ekoɡraˈfia"),  # entry -grafia, no headword
    ("endoscopia", 476, "endoskoˈpia"),
]

# the glide is the DìPIn reading
GLIDE = [
    ("colonia", 407, "koˈlɔnja"),
    ("storia", 889, "ˈstɔrja"), ("gloria", 534, "ˈɡlɔrja"),
    ("memoria", 648, "meˈmɔrja"), ("vittoria", 967, "viˈtːɔrja"),
]

# word, DìPIn page, expected form: -oide, a diphthong with the open stressed vowel
OIDE = [
    ("tiroide", 917, "tiˈrɔjde"), ("asteroide", 281, "asteˈrɔjde"),
    ("mastoide", 641, "maˈstɔjde"), ("alcaloide", 248, "alkaˈlɔjde"),
    ("steroide", 887, "steˈrɔjde"), ("tabloide", 899, "taˈblɔjde"),
    ("androide", 260, "anˈdrɔjde"), ("romboide", 816, "romˈbɔjde"),
    ("trapezoide", 928, "trapetˈtsɔjde"), ("ellissoide", 473, "elːiˈsːɔjde"),
    ("deltoide", 445, "delˈtɔjde"), ("schizoide", 842, "skidˈdzɔjde"),
    ("celluloide", 380, "tʃelːuˈlɔjde"), ("emorroidi", 475, "emoˈrːɔjdi"),
]

# the unstressed ⟨oi⟩ is the closing diphthong of B&L p. 138; the IFD splits these words
OID_IFD = [
    ("mastoidite", "mastojˈdite"), ("etmoidite", "etmojˈdite"),
    ("sigmoidite", "siɡmojˈdite"), ("adenoidismo", "adenojˈdizmo"),
    ("ipertiroidismo", "ipertirojˈdizmo"),
    ("adenoidectomia", "adenojdektoˈmia"), ("tiroidectomia", "tirojdektoˈmia"),
    ("oroidrografia", "orojdroɡraˈfia"),
]

# the closing diphthong before no ⟨d⟩ stays a glide
OI_KEPT = [("poi", "ˈpɔj"), ("noi", "ˈnoj"), ("voi", "ˈvoj")]


@pytest.mark.parametrize("suffix,word,page,expected", ENDINGS)
def test_ending(suffix, word, page, expected):
    assert word.endswith(suffix)
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("suffix,word,page,tail", TAILS)
def test_ending_tail(suffix, word, page, tail):
    assert word.endswith(suffix)
    assert G2P("it-IT").transcribe_word(word).endswith(tail)


@pytest.mark.parametrize("word,page,expected", WORDS)
def test_word(word, page, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,page,expected", GLIDE)
def test_glide_kept(word, page, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,page,expected", OIDE)
def test_oide(word, page, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", OID_IFD)
def test_oid_unstressed_diphthong(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", OI_KEPT)
def test_oi_diphthong_kept(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected
