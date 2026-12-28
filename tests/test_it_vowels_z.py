"""Italian open/close mid vowels, [dz] for z and hard gli.

Headword rows quote DìPIn (Canepari 2026) at the printed page. Class rows quote
a word of the it wikipron gold (ita_latn_broad.tsv) that agrees with the rule.
"""
import pytest

from orthography2ipa.g2p import G2P

LECTS = ["it-IT-x-toscana", "it-IT-x-marche", "it-IT-x-roma", "it-IT-x-umbria"]

# DìPIn headwords: word, form, page
HEADWORDS = [
    ("bene", "ˈbɛne"),            # p. 307
    ("cosa", "ˈkɔza"),            # p. 422
    ("otto", "ˈɔtːo"),            # p. 713
    ("rosa", "ˈrɔza"),            # p. 818
    ("chiesa", "ˈkjɛza"),         # p. 390
    ("cielo", "ˈtʃɛlo"),          # p. 394
    ("zero", "ˈdzɛro"),           # p. 986
    ("telefono", "teˈlɛfono"),    # p. 907
    ("chilometro", "kiˈlɔmetro"), # p. 390
    ("mezzo", "ˈmɛdːzo"),         # p. 655
    ("razzo", "ˈradːzo"),         # p. 797
    ("rozzo", "ˈrodːzo"),         # p. 821
    ("grezzo", "ˈɡredːzo"),       # p. 542
    ("gazza", "ˈɡadːza"),         # p. 520
    ("bazza", "ˈbadːza"),         # p. 303
    ("zanzara", "dzanˈdzara"),    # p. 983
    ("zebra", "ˈdzɛbra"),         # p. 984
    ("zona", "ˈdzɔna"),           # p. 988
    ("azalea", "addzaˈlɛa"),      # p. 289
    ("azoto", "adˈdzɔto"),        # p. 289
    ("glicerina", "ɡlitʃeˈrina"), # p. 534
    ("glicemia", "ɡlitʃeˈmia"),   # p. 533
    ("glifo", "ˈɡlifo"),          # p. 534
    ("scendo", "ˈʃendo"),         # p. 81, close first
    ("rammendo", "raˈmːendo"),    # p. 81, close first
]

# DìPIn p. 92 '-zz- (non suff.) /-tts-/' stems and their forms keep [tːs]
NON_SUFFIX_Z = [
    ("indirizzi", "indiˈritːsi"),
    ("pizzo", "ˈpitːso"), ("schizzo", "ˈskitːso"),
    ("scugnizzo", "skuɲˈɲitːso"),
]

# DìPIn p. 92 '-zz-' gives '/tsts. dzdz/: (un) frizzo, sizza, (s)ghiribizzo' and
# '/tsts, dzdz/: rubizzo': [tːs] first
TS_FIRST_Z = [
]

# compounds of pizza and names read [tːs] on the it wikipron gold
GOLD_TS_Z = [
    ("tagliapizza", "taʎʎaˈpitːsa"),
]

# DìPIn p. 92 '/QQ/: analizzo, realizzo, organizzano'
SUFFIX_Z = [
    ("analizzare", "analiˈdːzare"), ("analizzo", "anaˈlidːzo"),
    ("analizza", "anaˈlidːza"), ("realizzo", "reaˈlidːzo"),
]

# gold words, three per kept class
CLASS_WORDS = [
    ("fratello", "fraˈtɛlːo"), ("sorella", "soˈrɛlːa"), ("anello", "aˈnɛlːo"),            # -ell-
    ("partenza", "parˈtɛntsa"), ("firenze", "fiˈrɛntse"), ("sapienza", "saˈpjɛntsa"),    # -enz-
    ("gente", "ˈdʒɛnte"), ("intelligente", "intelːiˈdʒɛnte"), ("incidente", "inʲtʃiˈdɛnte"),  # -ent-
    ("correndo", "koˈrːɛndo"), ("assumendo", "asːuˈmɛndo"), ("aprendo", "aˈprɛndo"),    # -endo
    ("niente", "ˈnjɛnte"), ("tiene", "ˈtjɛne"), ("gioiello", "dʒoˈjɛlːo"),             # ie
    ("buono", "ˈbwɔno"), ("suono", "ˈswɔno"), ("puoi", "ˈpwɔi"),                       # uo
    ("polemiche", "poˈlɛmike"), ("genica", "ˈdʒɛnika"),          # antepenult e
    ("economico", "ekoˈnɔmiko"), ("nomico", "ˈnɔmiko"),        # antepenult o
]

# words that keep the value they had before
CONTROLS = [
    ("quello", "ˈkwelːo"), ("capello", "kaˈpelːo"), ("stella", "ˈstelːa"),
    ("sotto", "ˈsotːo"), ("rotto", "ˈrotːo"), ("pesca", "ˈpeska"),
    ("razza", "ˈratːsa"), ("pizza", "ˈpitːsa"), ("azione", "atˈtsjone"),
    ("zio", "ˈdzio"), ("gli", "ˈʎi"), ("famiglia", "faˈmiʎʎa"),
    ("figlio", "ˈfiʎʎo"), ("sbaglio", "ˈzbaʎʎo"), ("casa", "ˈkaza"), ("naso", "ˈnazo"),
]


@pytest.mark.parametrize(
    "word,expected", HEADWORDS + CLASS_WORDS + CONTROLS + NON_SUFFIX_Z + TS_FIRST_Z + GOLD_TS_Z
    + SUFFIX_Z)
def test_it_word(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


# the regional specs write s and initial z voiceless; the vowel rules are shared
LECT_WORDS = [
    ("bene", "ˈbɛne"), ("cosa", "ˈkɔsa"), ("otto", "ˈɔtːo"), ("zero", "ˈtsɛro"),
    ("telefono", "teˈlɛfono"), ("mezzo", "ˈmɛdːzo"), ("fratello", "fraˈtɛlːo"),
    ("quello", "ˈkwelːo"), ("glifo", "ˈɡlifo"), ("pizza", "ˈpitːsa"),
]


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word,expected", LECT_WORDS)
def test_lect_word(lect, word, expected):
    assert G2P(lect).transcribe_word(word) == expected


# DìPIn marks these first values for the Marche, Rome and Umbria
@pytest.mark.parametrize("lect,word,expected", [
    ("it-IT-x-marche", "razzo", "ˈratːso"), ("it-IT-x-marche", "bazza", "ˈbatːsa"),
    ("it-IT-x-marche", "cielo", "ˈtʃelo"), ("it-IT-x-marche", "chiesa", "ˈkjesa"),
    ("it-IT-x-roma", "bazza", "ˈbatːsa"), ("it-IT-x-roma", "razzo", "ˈradːzo"),
    ("it-IT-x-umbria", "razzo", "ˈratːso"), ("it-IT-x-umbria", "bazza", "ˈbadːza"),
    ("it-IT-x-umbria", "chiesa", "ˈkjesa"),
])
def test_lect_override(lect, word, expected):
    assert G2P(lect).transcribe_word(word) == expected


# DìPIn p. 907
