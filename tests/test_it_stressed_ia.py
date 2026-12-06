"""Italian stressed -ìa words and the -oide hiatus.

Most rows are headwords of DìPIn (Canepari 2026) at the page named; a row with
the word "entry" in its comment is an example of a suffix entry, and the IFD
rows (Cosi et al., ISTC-CNR) have no DìPIn headword. Stress, hiatus and vowel
quality follow the source; the geminates follow the notation of the spec. The
unmarked ⟨-ia⟩ of ⟨magia, polizia, teoria⟩ is a stressed hiatus there, and the
glide of ⟨colonia, miseria⟩ stays. DìPIn does not tell a hiatus of ⟨oi⟩ from a
diphthong, so the hiatus of -oide comes from the IFD syllables.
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
    ("magia", 624, "maˈdʒia"), ("bugia", 337, "buˈdʒia"),
    ("strategia", 890, "strateˈdʒia"), ("letargia", 603, "letarˈdʒia"),
    ("malattia", 627, "malaˈtːia"), ("epidemia", 478, "epideˈmia"),
    ("pandemia", 721, "pandeˈmia"), ("endemia", 476, "endeˈmia"),
    ("uremia", 943, "ureˈmia"), ("bulimia", 337, "buliˈmia"),
    ("polizia", 760, "politˈtsia"), ("compagnia", 410, "kompaɲˈɲia"),
    ("malinconia", 628, "malinkoˈnia"), ("armonia", 275, "armoˈnia"),
    ("sinfonia", 866, "sinfoˈnia"), ("ironia", 576, "iroˈnia"),
    ("agonia", 243, "aɡoˈnia"), ("fantasia", 493, "fantaˈzia"),
    ("poesia", 758, "poeˈzia"), ("eresia", 480, "ereˈzia"),
    ("ipocrisia", 574, "ipokriˈzia"), ("democrazia", 445, "demokratˈtsia"),
    ("burocrazia", 339, "burokratˈtsia"), ("aristocrazia", 274, "aristokratˈtsia"),
    ("batteria", 302, "batːeˈria"), ("galleria", 515, "ɡalːeˈria"),
    ("osteria", 712, "osteˈria"), ("pizzeria", 754, "pitːseˈria"),
    ("libreria", 606, "libreˈria"), ("segreteria", 851, "seɡreteˈria"),
    ("periferia", 738, "perifeˈria"), ("categoria", 375, "kateɡoˈria"),
    ("teoria", 910, "teoˈria"), ("mania", 631, "maˈnia"),
    ("lombardia", 612, "lombarˈdia"), ("normandia", 693, "normanˈdia"),
    ("turchia", 936, "turˈkia"), ("albania", 246, "albaˈnia"),
    ("scia", 843, "ˈʃia"), ("zia", 986, "ˈdzia"), ("via", 961, "ˈvia"),
    # already read as a hiatus before the change
    ("anatomia", 259, "anatoˈmia"), ("farmacia", 493, "farmaˈtʃia"),
    ("emorragia", 475, "emorraˈdʒia"), ("anestesia", 261, "anesteˈzia"),
    ("nostalgia", 694, "nostalˈdʒia"), ("lombalgia", 612, "lombalˈdʒia"),
    ("cardiopatia", 363, "kardjopaˈtia"), ("ecografia", 99, "ekoɡraˈfia"),  # entry -grafia, no headword
    ("endoscopia", 476, "endoskoˈpia"),
]

# the glide is the DìPIn reading
GLIDE = [
    ("colonia", 407, "koˈlonja"), ("arteria", 277, "arˈterja"),
    ("miseria", 661, "miˈzerja"), ("materia", 641, "maˈterja"),
    ("storia", 889, "ˈstorja"), ("gloria", 534, "ˈɡlorja"),
    ("memoria", 648, "meˈmorja"), ("vittoria", 967, "viˈtːorja"),
]

# word, DìPIn page, expected form: -oide, with the open stressed vowel
OIDE = [
    ("tabloid", 899, "taˈblɔid"), ("tiroide", 917, "tiˈrɔide"), ("asteroide", 281, "asteˈrɔide"),
    ("mastoide", 641, "maˈstɔide"), ("alcaloide", 248, "alkaˈlɔide"),
    ("steroide", 887, "steˈrɔide"), ("tabloide", 899, "taˈblɔide"),
    ("androide", 260, "anˈdrɔide"), ("romboide", 816, "romˈbɔide"),
    ("trapezoide", 928, "trapetˈtsɔide"), ("ellissoide", 473, "elːiˈsːɔide"),
    ("deltoide", 445, "delˈtɔide"), ("schizoide", 842, "skidˈdzɔide"),
    ("celluloide", 380, "tʃelːuˈlɔide"), ("emorroidi", 475, "emoˈrːɔidi"),
]

# IFD syllables: o and i are two nuclei, the stress on the syllable shown
OID_IFD = [
    ("mastoidite", "mastoiˈdite"), ("etmoidite", "etmoiˈdite"),
    ("sigmoidite", "siɡmoiˈdite"), ("adenoidismo", "adenoiˈdizmo"),
    ("ipertiroidismo", "ipertiroiˈdizmo"),
    ("adenoidectomia", "adenoidektoˈmia"), ("tiroidectomia", "tiroidektoˈmia"),
    ("oroidrografia", "oroidroɡraˈfia"),
]

# the closing diphthong before no ⟨d⟩ stays a glide
OI_KEPT = [("poi", "ˈpoj"), ("noi", "ˈnoj"), ("voi", "ˈvoj")]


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
def test_oid_hiatus_ifd(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", OI_KEPT)
def test_oi_diphthong_kept(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("lect", LECTS)
def test_lect_voiceless_s_rows(lect):
    g = G2P(lect)
    assert g.transcribe_word("fantasia") == "fantaˈsia"
    assert g.transcribe_word("poesia") == "poeˈsia"
    assert g.transcribe_word("eresia") == "ereˈsia"
    assert g.transcribe_word("ipocrisia") == "ipokriˈsia"
    assert g.transcribe_word("magia") == "maˈdʒia"
    assert g.transcribe_word("tiroide") == "tiˈrɔide"
