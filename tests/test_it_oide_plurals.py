"""Italian -oide as a diphthong, plurals in -ìe, eroe and eroi, amebico.

Sources, by file in the papers library (Languages/Romance/Italian):
 DìPIn      canepari2026_dipin_dizionario_pronuncia_italiana_neutra.pdf, page as named
 De Mauro   demauro_<word>.html (the syllable division of the entry)
 Treccani   treccani_vocabolario_<word>.html and treccani_grammatica_cia_gia_scia_plurale.html
 B&L        bertinetto_loporcaro2005_jipa_standard_italian.pdf (pronunciation/)
 Fornaciari fornaciari1882_grammatica_cap2_vocali_wikisource.html
A row with source "IFD" or "WikiPron" has no printed dictionary entry.
"""
import pytest

from orthography2ipa import G2P

LECTS = ("it-IT-x-toscana", "it-IT-x-marche", "it-IT-x-roma", "it-IT-x-umbria")

# word, source, expected: the stressed ⟨oi⟩ of -oide and -oidi is one syllable with open ɔ
OIDE = [
    ("tiroide", "De Mauro ti | ròi | de; Treccani tiròide; DìPIn p. 87, p. 917", "tiˈrɔjde"),
    ("asteroide", "De Mauro a | ste | ròi | de; DìPIn p. 281", "asteˈrɔjde"),
    ("androide", "DìPIn p. 260 an'drOide", "anˈdrɔjde"),
    ("vocoide", "DìPIn p. 101 vo'kOide", "voˈkɔjde"),
    ("tabloide", "DìPIn p. 899 ta'blOide", "taˈblɔjde"),
    ("tabloid", "DìPIn p. 899 ta'blOid", "taˈblɔjd"),
    ("schizoide", "DìPIn p. 842 skiQ'QOide", "skidˈdzɔjde"),
    ("trapezoide", "DìPIn p. 928 &trapeq'qOide", "trapetˈtsɔjde"),
    ("romboide", "DìPIn p. 816", "romˈbɔjde"),
]

# the plural: DìPIn p. 87 vocoidi, p. 475 emorroidi, p. 482 Eroidi; the others by the same ending
OIDI = [
    ("vocoidi", "DìPIn p. 87 /-'Oid-/", "voˈkɔjdi"),
    ("emorroidi", "DìPIn p. 475 &emor'rOidi", "emoˈrːɔjdi"),
    ("tiroidi", "by the ending of tiroide", "tiˈrɔjdi"),
    ("androidi", "by the ending of androide", "anˈdrɔjdi"),
    ("Eroidi", "DìPIn p. 482 e'rOidi", "eˈrɔjdi"),
]

# DìPIn p. 87 /-'Oid-/: pazzoide; the geminate of ⟨zz⟩ is not part of this check
OIDE_TAIL = [("pazzoide", "ɔjde"), ("pazzoidi", "ɔjdi")]

# the ⟨oi⟩ before ⟨d⟩ with a syllable after the ending stays an unstressed diphthong
OI_UNSTRESSED = [
    ("tiroidite", "IFD ti-ro-i-ˈdi-te splits it; no printed entry", "tirojˈdite"),
    ("mastoidite", "IFD ma-sto-i-ˈdi-te splits it; no printed entry", "mastojˈdite"),
    ("tiroideo", "DìPIn p. 917 &tiroi'dEo (stress on dE)", "tirojˈdeo"),
    ("adenoidectomia", "IFD; stress on -ìa", "adenojdektoˈmia"),
    ("tiroidectomia", "IFD; stress on -ìa", "tirojdektoˈmia"),
    ("oroidrografia", "IFD; stress on -ìa", "orojdroɡraˈfia"),
    ("oidi", "IFD o-ˈi-di, a row", "oˈidi"),
]

# closing diphthong of a word that has no ⟨d⟩ after it (B&L p. 139 poi, voi)
OI_KEPT = [("poi", "ˈpɔj"), ("noi", "ˈnoj"), ("voi", "ˈvoj")]
UOI_KEPT = [("suoi", "ˈswɔi"), ("tuoi", "ˈtwɔi"), ("buoi", "ˈbwɔi"), ("vuoi", "ˈvwɔi"), ("puoi", "ˈpwɔi")]

# the plural of a stressed -ìa keeps the vowel: Treccani «farmacìa ▶ farmacìe, strategìa ▶ strategìe, scìa ▶ scìe»
PLURAL_TRECCANI = [
    ("farmacie", "farmaˈtʃie"), ("strategie", "strateˈdʒie"), ("scie", "ˈʃie"),
    ("magie", "maˈdʒie"), ("bugie", "buˈdʒie"), ("letargie", "letarˈdʒie"),
    ("sinergie", "sinerˈdʒie"), ("chirurgie", "kirurˈdʒie"), ("allergie", "alːerˈdʒie"),
    ("liturgie", "liturˈdʒie"), ("anestesie", "anesteˈzie"),
]

# DìPIn p. 143 prints «poche energie /ˈpɔkee nerˈdʒie/»
PLURAL_DIPIN = [("energie", "enerˈdʒie")]

# no printed plural; the -ìa headword of DìPIn (page in the spec notes) and the IFD syllables decide
PLURAL_ANALOGY = [
    ("malattie", "malaˈtːie"), ("epidemie", "epideˈmie"), ("pandemie", "pandeˈmie"),
    ("polizie", "politˈtsie"), ("compagnie", "kompaɲˈɲie"), ("armonie", "armoˈnie"),
    ("ironie", "iroˈnie"), ("agonie", "aɡoˈnie"), ("poesie", "poeˈzie"),
    ("democrazie", "demokratˈtsie"), ("batterie", "batːeˈrie"), ("gallerie", "ɡalːeˈrie"),
    ("categorie", "kateɡoˈrie"), ("teorie", "teoˈrie"), ("cardiopatie", "kardjopaˈtie"),
    ("ecografie", "ekoɡraˈfie"), ("anatomie", "anatoˈmie"),
    ("biologie", "bioloˈdʒie"),  # by analogy with biologia, DìPIn p. 316 ˌbioloˈdʒia
    ("economie", "ekonoˈmie"), ("geometrie", "dʒeomeˈtrie"), ("fotografie", "fotoɡraˈfie"),
]

# plurals of an unstressed -ia, -ìo or -cia keep the glide or the plain ending
PLURAL_GLIDE = [
    ("storie", "ˈstɔrje"),  # by analogy with storia, DìPIn p. 889 ˈstɔrja
    ("ciliegie", "tʃiˈljɛdʒe"), ("valigie", "vaˈlidʒe"),
    ("camicie", "kaˈmitʃe"), ("province", "proˈvinʲtʃe"), ("spiagge", "ˈspjadːʒe"),
    ("colonie", "koˈlonje"), ("miserie", "miˈzɛrje"), ("materie", "maˈtɛrje"),
]

# eroe: DìPIn p. 87 and p. 482 e'rOe, De Mauro e | rò | e; eroi: Fornaciari «eròi», B&L p. 139 poi
EROE = [("eroe", "eˈrɔe"), ("eroi", "eˈrɔj")]

# Treccani amèbico, De Mauro a | mè | bi | co; the open è follows DìPIn p. 256 ameba a'mEba
AMEBICO = [("amebico", "aˈmɛbiko"), ("amebica", "aˈmɛbika"), ("amebici", "aˈmɛbitʃi"), ("amebiche", "aˈmɛbike")]


@pytest.mark.parametrize("word,source,expected", OIDE + OIDI + OI_UNSTRESSED)
def test_oide(word, source, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,tail", OIDE_TAIL)
def test_oide_tail(word, tail):
    out = G2P("it-IT").transcribe_word(word)
    assert out.endswith("ˈtːs" + tail) or out.endswith("ˈts" + tail), out


@pytest.mark.parametrize("word,expected", OI_KEPT + UOI_KEPT)
def test_oi_without_d_unchanged(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", PLURAL_TRECCANI + PLURAL_DIPIN + PLURAL_ANALOGY)
def test_plural_in_stressed_ie(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", PLURAL_GLIDE)
def test_plural_glide_kept(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", EROE)
def test_eroe(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", AMEBICO)
def test_amebico(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("lect", LECTS)
def test_lect_voiceless_s_plurals(lect):
    g = G2P(lect)
    assert g.transcribe_word("fantasie") == "fantaˈsie"
    assert g.transcribe_word("poesie") == "poeˈsie"
    assert g.transcribe_word("eresie") == "ereˈsie"
    assert g.transcribe_word("ipocrisie") == "ipokriˈsie"
    assert g.transcribe_word("tiroide") == "tiˈrɔjde"
