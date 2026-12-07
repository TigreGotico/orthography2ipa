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
    ("incorporeo", "DìPIn p. 565 &inkor'pOreo", "inkorˈpɔreo"),
    ("etereo", "DìPIn p. 486 e'tEreo", "eˈtɛreo"),
    ("osseo", "DìPIn p. 711 'Osseo", "ˈɔsːeo"),
    ("endosseo", "DìPIn p. 476 en'dOsseo", "enˈdɔsːeo"),
    ("aureo", "DìPIn p. 285 'aureo, p. 98 -eo entry", "ˈawreo"),
    ("cutaneo", "DìPIn p. 434 ku'taneo", "kuˈtaneo"),
    ("sottocutaneo", "DìPIn p. 876 &sottoku'taneo", "sotːokuˈtaneo"),
    ("istantaneo", "DìPIn p. 578, p. 97 -aneo entry", "istanˈtaneo"),
    ("mediterraneo", "DìPIn p. 645 &mediter'raneo", "mediteˈrːaneo"),
    ("femmineo", "DìPIn p. 100 -ineo entry fem'mineo", "feˈmːineo"),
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
    ("foruncolo", "DìPIn p. 505 fo'runkolo; De Mauro fo | rùn | co | lo", "foˈrunkolo"),
    ("ventricolo", "DìPIn p. 956 ven'trikolo", "venˈtrikolo"),
    ("ridicolo", "DìPIn p. 807 ri'dikolo", "riˈdikolo"),
    # gli
    ("glia", "DìPIn p. 533 'glia", "ˈɡlia"),
    ("glittica", "DìPIn p. 534 'glittika", "ˈɡlitːika"),
    ("ganglio", "DìPIn p. 517 'gangljo", "ˈɡanɡljo"),
    ("gliommero", "DìPIn p. 534 *'LOmmero, p. 44", "ˈʎɔmːero"),
]

# word, source, expected: forms that the changes must not reach
KEPT = [
    ("liceo", "stressed -èo: DìPIn p. 98 -eo entry", "liˈtʃeo"),
    ("museo", "stressed -èo", "muˈzeo"),
    ("europeo", "stressed -èo", "ewroˈpeo"),
    ("famosi", "plural of -oso, DìPIn p. 101 /-'ozi/", "faˈmozi"),
    ("pollinosi", "DìPIn p. 761 &polli'nozi", "polːiˈnozi"),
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
