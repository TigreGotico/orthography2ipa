"""Italian learned endings: -eo, -eina, bio-, zoo-, -osi, -orio, proparoxytones, word-initial gli.

Sources, by file in the papers library (Languages/Romance/Italian):
 DìPIn     canepari2026_dipin_dizionario_pronuncia_italiana_neutra.pdf, page as named
 De Mauro  demauro_<word>.html (the syllable division of the entry)
A row with source "IFD" has no printed dictionary entry. The geminates follow
the notation of the spec.
"""
import pytest

from orthography2ipa import G2P

# word, source, expected
ROWS = [
    # unstressed -eo after a consonant
    ("corporeo", "DìPIn p. 420 kor'pOreo; De Mauro cor | pò | re | o", "korˈpɔreo"),
    ("incorporeo", "DìPIn p. 565 &inkor'pOreo, broad n; [ŋ] by B&L 2005 p. 134", "iŋkorˈpɔreo"),
    ("etereo", "DìPIn p. 486 e'tEreo", "eˈtɛreo"),
    ("osseo", "DìPIn p. 711 'Osseo", "ˈɔsːeo"),
    ("endosseo", "DìPIn p. 476 en'dOsseo", "enˈdɔsːeo"),
    ("aureo", "DìPIn p. 285 'aureo, p. 98 -eo entry", "ˈawreo"),
    ("cutaneo", "DìPIn p. 434 ku'taneo", "kuˈtaneo"),
    ("sottocutaneo", "DìPIn p. 876 &sottoku'taneo", "sotːokuˈtaneo"),
    ("istantaneo", "DìPIn p. 578, p. 97 -aneo entry", "istanˈtaneo"),
    ("mediterraneo", "DìPIn p. 645 &mediter'raneo", "mediteˈrːaneo"),
    ("femmineo", "DìPIn p. 100 -ineo entry fem'mineo", "feˈmːineo"),
    ("mineo", "DìPIn p. 659 mi'nEo", "miˈnɛo"),
    ("proteine", "DìPIn p. 778 &prote'ine", "proteˈine"),
    ("amniotico", "DìPIn p. 257 am'njOtiko", "amˈnjɔtiko"),
    ("perineo", "DìPIn p. 739 &peri'nEo", "periˈnɛo"),
    # -eina, -oina: stressed i in a hiatus
    ("proteina", "De Mauro pro | te | ì | na", "proteˈina"),
    ("caffeina", "De Mauro caf | fe | ì | na", "kafːeˈina"),
    ("cisteina", "De Mauro ci | ste | ì | na", "tʃisteˈina"),
    ("codeina", "DìPIn p. 403 &kode'ina", "kodeˈina"),
    ("cocaina", "DìPIn p. 403 &koka'ina", "kokaˈina"),
    ("eroina", "DìPIn p. 482 &ero'ina", "eroˈina"),
    # bio-, zoo-
    ("biologia", "DìPIn p. 97 &biolo'Gia; De Mauro bi | o | lo | gì | a", "bioloˈdʒia"),
    ("biologo", "DìPIn p. 97 bi'Ologo", "biˈɔloɡo"),
    ("biopsia", "DìPIn p. 316 biop'sia", "biopˈsia"),
    ("antibiotici", "DìPIn p. 264 &anti'bjOtici", "antiˈbjɔtitʃi"),
    ("diuretico", "DìPIn p. 457 diu'rEtiko; De Mauro di | u | rè | ti | co", "diuˈrɛtiko"),
    ("protozoo", "DìPIn p. 779 &protoQ'QOo, p. 103 -zoo entry", "protodˈdzɔo"),
    ("zoologia", "DìPIn p. 988 *&Qoolo'Gia", "dzooloˈdʒia"),
    ("azoospermia", "De Mauro a | ẓo | o | sper | mì | a", "addzoosperˈmia"),
    ("aspermia", "DìPIn p. 279 &asper'mia", "asperˈmia"),
    # -osi nouns, -orio
    ("acidosi", "DìPIn p. 234 &aci'dOzi", "atʃiˈdɔzi"),
    ("nevrosi", "DìPIn p. 688 ne'vrOzi", "neˈvrɔzi"),
    ("cirrosi", "DìPIn p. 398 cir'rOzi", "tʃiˈrːɔzi"),
    ("tubercolosi", "DìPIn p. 935 tu&berko'lOzi", "tuberkoˈlɔzi"),
    ("scoliosi", "DìPIn p. 845 sko'ljOzi", "skoˈljɔzi"),
    ("provvisorio", "DìPIn p. 780 &provvi'zOrjo", "provviˈzɔrjo"),
    ("oratorio", "DìPIn p. 706 &ora'tOrjo", "oraˈtɔrjo"),
    ("storia", "DìPIn p. 889 s'tOrja", "ˈstɔrja"),
    ("logorio", "DìPIn p. 85 -orio entry /-o'rio/", "loɡoˈrio"),
    # proparoxytones
    ("epiglottide", "DìPIn p. 478 &epi'glOttide; De Mauro e | pi | glòt | ti | de", "epiˈɡlɔtːide"),
    ("carotide", "DìPIn p. 366 ka'rOtide", "kaˈrɔtide"),
    ("foruncolo", "DìPIn p. 505 fo'runkolo prints a broad n; IT_N_ASSIMIL_VELAR (B&L 2005 p. 134) gives [ŋ]; De Mauro fo | rùn | co | lo", "foˈruŋkolo"),
    ("ventricolo", "DìPIn p. 956 ven'trikolo", "venˈtrikolo"),
    ("ridicolo", "DìPIn p. 807 ri'dikolo", "riˈdikolo"),
    # gli
    ("glia", "DìPIn p. 533 'glia", "ˈɡlia"),
    ("glittica", "DìPIn p. 534 'glittika", "ˈɡlitːika"),
    ("ganglio", "DìPIn p. 517 'gangljo, broad n; [ŋ] by B&L 2005 p. 134", "ˈɡaŋɡljo"),
    ("gliommero", "DìPIn p. 534 *'LOmmero, p. 44", "ˈʎɔmːero"),
]

# word, source, expected: forms that the changes must not reach
KEPT = [
    ("liceo", "stressed -èo: DìPIn p. 606", "liˈtʃɛo"),
    ("museo", "stressed -èo: DìPIn p. 678", "muˈzɛo"),
    ("europeo", "stressed -èo", "ewroˈpɛo"),
    ("famosi", "plural of -oso, DìPIn p. 101 /-'ozi/", "faˈmozi"),
    # DìPIn prints both: the adjective plural with /o/ and the noun la pollinosi, la gommosi with /ɔ/; the spec keeps /o/
    ("pollinosi", "DìPIn p. 761 (-o) &polli'nozi; (la) &polli'nOzi", "polːiˈnozi"),
    ("gommosi", "DìPIn p. 537 (-o) gom'mozi; (la) gom'mOzi", "ɡoˈmːozi"),
    ("biondo", "IFD 'bjon.do: the glide stays", "ˈbjondo"),
    ("lavoratori", "DìPIn p. 85 /-'ori, ↓ɔ/", "lavoraˈtori"),
    ("gli", "DìPIn p. 44: word-initial [ʎ] in function words", "ˈʎi"),
    ("glielo", "IFD 'Le.lo", "ˈʎelo"),
    ("gliene", "IFD 'Le.ne", "ˈʎene"),
    ("figlio", "medial gli", "ˈfiʎʎo"),
]


@pytest.mark.parametrize("word,source,expected", ROWS)
def test_learned_form(word, source, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,source,expected", KEPT)
def test_form_kept(word, source, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


# status partial: the plural and feminine of corporeo follow the headword by analogy
@pytest.mark.parametrize("word,expected", [
    ("corporea", "korˈpɔrea"), ("corporei", "korˈpɔrei"), ("negligente", "neɡliˈdʒɛnte"),
])
def test_partial_rows(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


# word, DìPIn page, expected: -ìa after ⟨o r⟩, the stress on the ⟨i⟩
ORIA_HIATUS = [
    ("goria", 538, "ɡoˈria"), ("allegoria", 251, "alːeɡoˈria"), ("caloria", 350, "kaloˈria"),
    ("categoria", 375, "kateɡoˈria"), ("editoria", 469, "editoˈria"), ("euforia", 487, "ewfoˈria"),
    ("fattoria", 494, "fatːoˈria"), ("friggitoria", 509, "fridːʒitoˈria"),
    ("frigoria", 509, "friɡoˈria"), ("imprenditoria", 563, "imprenditoˈria"),
    ("legatoria", 600, "leɡatoˈria"), ("moria", 672, "moˈria"),
    ("ricevitoria", 806, "ritʃevitoˈria"), ("sartoria", 835, "sartoˈria"),
    ("signoria", 863, "siɲɲoˈria"), ("teoria", 910, "teoˈria"), ("trattoria", 928, "tratːoˈria"),
    ("vossignoria", 970, "vosːiɲɲoˈria"), ("zoocoria", 988, "dzookoˈria"),
    ("collettoria", 406, "kolːetːoˈria"), ("conservatoria", 414, "konservatoˈria"),
    ("disforia", 456, "disfoˈria"), ("esattoria", 483, "ezatːoˈria"),
    ("fantasmagoria", 493, "fantazmaɡoˈria"), ("miglioria", 657, "miʎʎoˈria"),
    ("migliorie", 657, "miʎʎoˈrie"), ("poria", 765, "poˈria"), ("tintoria", 917, "tintoˈria"),
    ("vigoria", 963, "viɡoˈria"),
]

# status partial: the plural follows the printed singular by analogy
ORIE_HIATUS = [
    ("allegorie", "alːeɡoˈrie"), ("calorie", "kaloˈrie"), ("categorie", "kateɡoˈrie"),
    ("editorie", "editoˈrie"), ("euforie", "ewfoˈrie"), ("fattorie", "fatːoˈrie"),
    ("friggitorie", "fridːʒitoˈrie"), ("legatorie", "leɡatoˈrie"), ("morie", "moˈrie"),
    ("ricevitorie", "ritʃevitoˈrie"), ("sartorie", "sartoˈrie"), ("signorie", "siɲɲoˈrie"),
    ("teorie", "teoˈrie"), ("zoocorie", "dzookoˈrie"),
    ("collettorie", "kolːetːoˈrie"), ("conservatorie", "konservatoˈrie"), ("disforie", "disfoˈrie"),
    ("esattorie", "ezatːoˈrie"), ("fantasmagorie", "fantazmaɡoˈrie"), ("tintorie", "tintoˈrie"),
    ("vigorie", "viɡoˈrie"),
]

# word, DìPIn page, expected: the same ending with the stress on the open ⟨o⟩
ORIA_OPEN = [
    ("storia", 889, "ˈstɔrja"), ("memoria", 648, "meˈmɔrja"), ("baldoria", 294, "balˈdɔrja"),
    ("gloria", 534, "ˈɡlɔrja"), ("vittoria", 967, "viˈtːɔrja"),
]


@pytest.mark.parametrize("word,expected", [("autocoria", "awtokoˈria")])
def test_oria_demauro(word, expected):
    # De Mauro au | to | co | rì | a: the stress only
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,page,expected", ORIA_HIATUS + ORIA_OPEN)
def test_oria_printed(word, page, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", ORIE_HIATUS)
def test_orie_plural_partial(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


# word, DìPIn page, expected: the stress on the ⟨i⟩ of -ìa, -ìo, a close ⟨o⟩ before it
STRESS_ON_I = [
    ("rettoria", 804, "retːoˈria"), ("idrocoria", 559, "idrokoˈria"), ("prioria", 775, "prjoˈria"),
    ("fragorio", 507, "fraɡoˈrio"), ("lavorio", 598, "lavoˈrio"), ("logorio", 612, "loɡoˈrio"),
    ("mormorio", 673, "mormoˈrio"), ("rumorio", 822, "rumoˈrio"), ("sfolgorio", 859, "sfolɡoˈrio"),
]

# word, DìPIn page, expected: /ˈɔrja/
ORIA_OPEN_MORE = [
    ("istruttoria", 579, "istruˈtːɔrja"), ("traiettoria", 926, "trajeˈtːɔrja"),
    ("sanatoria", 831, "sanaˈtɔrja"), ("moratoria", 671, "moraˈtɔrja"),
]

# word, DìPIn page, expected: bio- with the stress on the ⟨o⟩ is /biˈɔ-/ (p. 97)
BIO_STRESSED = [("bioma", 316, "biˈɔma"), ("biossido", 316, "biˈɔsːido")]

# word, DìPIn page, expected: -osi by the first reading without a field label
OSI_FIRST = [
    ("arteriosclerosi", 277, "arterjoskleˈrɔzi"), ("aterosclerosi", 282, "ateroskleˈrɔzi"),
    ("cardiosclerosi", 363, "kardjoskleˈrɔzi"), ("cosi", 423, "ˈkɔzi"),
]


@pytest.mark.parametrize("word,page,expected", STRESS_ON_I + ORIA_OPEN_MORE + BIO_STRESSED + OSI_FIRST)
def test_dipin_first_reading(word, page, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


# status partial: no headword; the plural of rettoria, and bio- by the p. 97 entry /biˈɔ-/
@pytest.mark.parametrize("word,expected", [
    ("rettorie", "retːoˈrie"), ("biotico", "biˈɔtiko"), ("abiotico", "abiˈɔtiko"),
])
def test_partial_stress_rows(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


def test_callosi_adjective_kept():
    # DìPIn p. 350 prints (-ò-, chim.) /kalˈlɔzi/ first and the adjective /kalˈlozi/ second
    assert G2P("it-IT").transcribe_word("callosi") == "kaˈlːozi"
