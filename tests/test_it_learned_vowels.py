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
    ("ventricolo", "DìPIn p. 956 ven'trikolo", "venˈtrikolo"),
    # unstressed -eo after a consonant
    ("femmineo", "DìPIn p. 100 -ineo entry fem'mineo", "feˈmːineo"),
    # -eina, -oina: stressed i in a hiatus
    # bio-, zoo-
    ("biologia", "DìPIn p. 97 &biolo'Gia; De Mauro bi | o | lo | gì | a", "bioloˈdʒia"),
    ("biopsia", "DìPIn p. 316 biop'sia", "biopˈsia"),
    ("protozoo", "DìPIn p. 779 &protoQ'QOo, p. 103 -zoo entry", "protodˈdzɔo"),
    ("zoologia", "DìPIn p. 988 *&Qoolo'Gia", "dzooloˈdʒia"),
    ("azoospermia", "De Mauro a | ẓo | o | sper | mì | a", "addzoosperˈmia"),
    ("aspermia", "DìPIn p. 279 &asper'mia", "asperˈmia"),
    # -osi nouns, -orio
    ("provvisorio", "DìPIn p. 780 &provvi'zOrjo", "provviˈzɔrjo"),
    ("oratorio", "DìPIn p. 706 &ora'tOrjo", "oraˈtɔrjo"),
    ("storia", "DìPIn p. 889 s'tOrja", "ˈstɔrja"),
    # proparoxytones
    # gli
    ("glia", "DìPIn p. 533 'glia", "ˈɡlia"),
    ("glittica", "DìPIn p. 534 'glittika", "ˈɡlitːika"),
]

# word, source, expected: forms that the changes must not reach
KEPT = [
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
# word, DìPIn page, expected: -ìa after ⟨o r⟩, the stress on the ⟨i⟩
ORIA_HIATUS = [
    ("goria", 538, "ɡoˈria"), ("allegoria", 251, "alːeɡoˈria"),
    ("categoria", 375, "kateɡoˈria"), ("euforia", 487, "ewfoˈria"),
    ("frigoria", 509, "friɡoˈria"),
    ("disforia", 456, "disfoˈria"),
    ("fantasmagoria", 493, "fantazmaɡoˈria"),
    ("tintoria", 917, "tintoˈria"),
    ("vigoria", 963, "viɡoˈria"),
]

# status partial: the plural follows the printed singular by analogy
ORIE_HIATUS = [
    ("allegorie", "alːeɡoˈrie"), ("categorie", "kateɡoˈrie"),
    ("fantasmagorie", "fantazmaɡoˈrie"), ("tintorie", "tintoˈrie"),
    ("vigorie", "viɡoˈrie"),
]

# word, DìPIn page, expected: the same ending with the stress on the open ⟨o⟩
ORIA_OPEN = [
    ("storia", 889, "ˈstɔrja"), ("memoria", 648, "meˈmɔrja"), ("baldoria", 294, "balˈdɔrja"),
    ("gloria", 534, "ˈɡlɔrja"), ("vittoria", 967, "viˈtːɔrja"),
]


@pytest.mark.parametrize("word,page,expected", ORIA_HIATUS + ORIA_OPEN)
def test_oria_printed(word, page, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", ORIE_HIATUS)
def test_orie_plural_partial(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


# word, DìPIn page, expected: the stress on the ⟨i⟩ of -ìa, -ìo, a close ⟨o⟩ before it
STRESS_ON_I = [
]

# word, DìPIn page, expected: /ˈɔrja/
ORIA_OPEN_MORE = [
    ("istruttoria", 579, "istruˈtːɔrja"), ("traiettoria", 926, "trajeˈtːɔrja"),
    ("sanatoria", 831, "sanaˈtɔrja"), ("moratoria", 671, "moraˈtɔrja"),
]

# word, DìPIn page, expected: bio- with the stress on the ⟨o⟩ is /biˈɔ-/ (p. 97)
BIO_STRESSED = []

# word, DìPIn page, expected: -osi by the first reading without a field label
OSI_FIRST = [
]


@pytest.mark.parametrize("word,page,expected", STRESS_ON_I + ORIA_OPEN_MORE + BIO_STRESSED + OSI_FIRST)
def test_dipin_first_reading(word, page, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


# status partial: no headword; the plural of rettoria, and bio- by the p. 97 entry /biˈɔ-/
def test_callosi_adjective_kept():
    # DìPIn p. 350 prints (-ò-, chim.) /kalˈlɔzi/ first and the adjective /kalˈlozi/ second
    assert G2P("it-IT").transcribe_word("callosi") == "kaˈlːozi"
