"""Italian stress: cited proparoxytone classes and the cited words no class covers.

DìPIn (Canepari 2026, §3.10.1 p. 94, suffix lists pp. 96-103) and Gili Fivela
(2010, Treccani ENI "Accento", §3.1) state the classes. Every word below is a
headword of DìPIn or has a stress in the Italian FESTIVAL lexicon IFD (Cosi et
al., ISTC-CNR), which gives the stressed syllable independently of this spec.
A class test checks the place of the stress mark, not the segments: the mark
must fall before the third vowel nucleus from the end. A glide ([j w], or a
vowel with the non-syllabic diacritic) is not a nucleus. The exact-value tests
hold the DìPIn transcription of the stressed syllable and the spec's own
segments, where the spec writes a close vowel for an unmarked ⟨e o⟩.
"""
from __future__ import annotations

import unicodedata

import pytest

from orthography2ipa import G2P

_VOWELS = set("aeiouɛɔ")
_NON_SYLLABIC = "\u032f"
LECTS = ("it-IT-x-toscana", "it-IT-x-marche", "it-IT-x-roma", "it-IT-x-umbria")


def _nuclei_after_stressed_vowel(ipa: str) -> int:
    assert ipa.count("ˈ") == 1, ipa
    tail = unicodedata.normalize("NFD", ipa.split("ˈ")[1])
    return sum(1 for i, c in enumerate(tail)
               if c in _VOWELS and tail[i + 1:i + 2] != _NON_SYLLABIC) - 1


# word, stress in DìPIn (page in the comment), standard Italian spec output
PROBES = [
    ("tavola", "ˈtavola"),            # p. 905
    ("albero", "ˈalbero"),            # p. 246
    ("pagina", "ˈpadʒina"),           # p. 716
    ("medico", "ˈmɛdiko"),            # p. 645, open ɛ printed
    ("telefono", "teˈlɛfono"),        # -fono class; DìPIn p. 907 teˈlɛfono
    ("stomaco", "ˈstɔmako"),          # p. 889, open ɔ printed
    ("fegato", "ˈfeɡato"),            # p. 495
    ("glicine", "ˈɡlitʃine"),         # p. 534
    ("farmacia", "farmaˈtʃia"),       # p. 493
    ("terapia", "teraˈpia"),          # p. 910
    ("emorragia", "emorraˈdʒia"),     # p. 475
    ("ecografia", "ekoɡraˈfia"),      # -grafia p. 99 /-gra'fia/
    ("anestesia", "anesteˈzia"),      # p. 261
    ("diagnosi", "diˈaɲɲozi"),        # p. 450
    ("dialisi", "diˈalizi"),          # p. 450
    ("analisi", "aˈnalizi"),          # p. 259
    ("paralisi", "paˈralizi"),        # p. 725
    ("prognosi", "ˈprɔɲɲozi"),        # p. 776, open ɔ printed
    ("genesi", "ˈdʒɛnezi"),           # p. 522, open ɛ printed
    ("sciare", "ʃiˈare"),             # pp. 164, 843
    ("mollica", "moˈlːika"),          # p. 664 /mol'lika/
    ("molliche", "moˈlːike"),
    ("ombelico", "ombeˈliko"),        # p. 702
    ("storico", "ˈstɔriko"),          # p. 889
    ("teorico", "teˈɔriko"),          # p. 910
    ("fabbrica", "ˈfabːrika"),        # p. 491
    ("fabbriche", "ˈfabːrike"),
    ("africa", "ˈafrika"),            # p. 240
    ("america", "aˈmɛrika"),          # p. 256
    ("formica", "forˈmika"),          # p. 505, insect
    ("formiche", "forˈmike"),
    ("tagico", "taˈdʒiko"),           # p. 900
    ("tagica", "taˈdʒika"),
    ("tagici", "taˈdʒitʃi"),
    ("tagiche", "taˈdʒike"),
    ("nemico", "neˈmiko"),            # it.wiktionary /neˈmiko/
    ("nemica", "neˈmika"),
    ("nemiche", "neˈmike"),
    ("ortica", "orˈtika"),            # it.wiktionary /orˈtiːka/
    ("ortiche", "orˈtike"),
    ("vernici", "verˈnitʃi"),         # it.wiktionary vernice /verˈnit͡ʃe/
    ("affatica", "afːaˈtika"),        # follows fatica, p. 494
    ("affatico", "afːaˈtiko"),
    ("elettrico", "eˈletːriko"),      # -trico class; DìPIn p. 472 /e'lEttriko/ has open ɛ
    ("elettrica", "eˈletːrika"),
    ("storica", "ˈstɔrika"),          # -orica class; follows storico, DìPIn p. 889
    ("storici", "ˈstɔritʃi"),
    ("storiche", "ˈstɔrike"),
    ("tavole", "ˈtavole"),
    ("alberi", "ˈalberi"),
    ("pagine", "ˈpadʒine"),
    ("medici", "ˈmɛditʃi"),
    ("lavabile", "laˈvabile"),        # p. 96 /la'vabile/
    ("discutibile", "diskuˈtibile"),  # p. 99 /disku'tibile/
]

# the regional specs write intervocalic ⟨s⟩ voiceless, as the spec of each lect
LECT_PROBES = [(w, v.replace("z", "s")) for w, v in PROBES if "z" in v] + [
    ("tavola", "ˈtavola"), ("medico", "ˈmɛdiko"), ("farmacia", "farmaˈtʃia"),
    ("telefono", "teˈlɛfono"), ("sciare", "ʃiˈare"),
]

# words that keep the value they had before the classes were added
UNCHANGED = [
    ("amico", "aˈmiko"),              # p. 256
    ("amica", "aˈmika"),
    ("amiche", "aˈmike"),
    ("antico", "anˈtiko"),            # p. 264
    ("fatica", "faˈtika"),            # p. 494
    ("emicrania", "emiˈkranja"),
    ("famiglia", "faˈmiʎʎa"),         # p. 492
    ("italiano", "itaˈljano"),
    ("montano", "monˈtano"),
    ("polmonite", "polmoˈnite"),
    ("chirurgo", "kiˈrurɡo"),
    ("mandorla", "manˈdorla"),        # ENI §3.1 exception to the closed-penult rule
    ("polizza", "poˈlitːsa"),         # ENI §3.1 exception
    ("amici", "aˈmitʃi"),
    ("antichi", "anˈtiki"),
    ("fatiche", "faˈtike"),
    ("lombrico", "lomˈbriko"),        # p. 612
    ("lombrichi", "lomˈbriki"),
    ("vescica", "veˈʃika"),           # p. 959
    ("lumaca", "luˈmaka"),            # p. 617
    ("domenica", "doˈmenika"),        # p. 460
    ("federica", "fedeˈrika"),
    ("federico", "fedeˈriko"),        # p. 495
    ("enrico", "enˈriko"),            # p. 477
    ("musica", "ˈmuzika"),            # p. 678
    ("repubblica", "reˈpubːlika"),    # p. 802
    ("stabile", "ˈstabile"),
    ("mica", "ˈmika"),
    ("bici", "ˈbitʃi"),
    ("rubrica", "ruˈbrika"),          # p. 822
    ("rubriche", "ruˈbrike"),
    ("vernice", "verˈnitʃe"),
    ("pudico", "puˈdiko"),            # p. 781
    ("mendico", "menˈdiko"),          # p. 649
]

# ending, words with the stress on the third syllable from the end in IFD
CLASSES = [
    ("abile", ("lavabile", "accettabile", "stabile")),
    ("abili", ("lavabili", "stabili", "amabili")),
    ("ibile", ("discutibile", "possibile", "credibile")),
    ("ibili", ("possibili", "credibili", "sensibili")),
    ("evole", ("piacevole", "amichevole", "servizievole")),
    ("evoli", ("piacevoli", "amichevoli", "favorevoli")),
    ("aceo", ("erbaceo", "cretaceo", "farinaceo")),
    ("acea", ("erbacea", "cretacea", "violacea")),
    ("acee", ("erbacee", "violacee", "rosacee")),
    ("aggine", ("balordaggine", "cafonaggine", "bolsaggine")),
    ("aggini", ("balordaggini", "cafonaggini", "caponaggini")),
    ("logo", ("biologo", "psicologo", "teologo")),
    ("loga", ("biologa", "psicologa", "teologa")),
    ("grafo", ("autografo", "fotografo", "geografo")),
    ("grafa", ("fotografa", "geografa", "stenografa")),
    ("grafi", ("fotografi", "geografi", "autografi")),
    ("metro", ("termometro", "chilometro", "barometro")),
    ("metri", ("termometri", "chilometri", "barometri")),
    ("fono", ("telefono", "microfono", "saxofono")),
    ("ifero", ("calorifero", "carbonifero", "aurifero")),
    ("ifera", ("acquifera", "aurifera", "calcifera")),
    ("ifere", ("conifere", "aurifere", "acquifere")),
    ("iferi", ("mammiferi", "fruttiferi", "carboniferi")),
    ("issimo", ("altissimo", "bellissimo", "grandissimo")),
    ("issima", ("altissima", "bellissima", "grandissima")),
    ("issimi", ("altissimi", "bellissimi", "grandissimi")),
    ("issime", ("altissime", "bellissime", "grandissime")),
    ("bici", ("forbici", "arabici", "cherubici")),
    ("bica", ("arabica", "lesbica", "aerobica")),
    ("fico", ("magnifico", "pacifico", "terrifico")),
    ("fica", ("magnifica", "pacifica", "specifica")),
    ("fiche", ("magnifiche", "specifiche", "grafiche")),
    ("gico", ("magico", "logico", "tragico")),
    ("gica", ("magica", "logica", "tragica")),
    ("gici", ("magici", "logici", "tragici")),
    ("giche", ("magiche", "logiche", "tragiche")),
    ("lico", ("pubblico", "biblico", "simbolico")),
    ("lica", ("pubblica", "biblica", "simbolica")),
    ("liche", ("pubbliche", "bibliche", "simboliche")),
    ("mico", ("economico", "anatomico", "comico")),
    ("mica", ("economica", "anatomica", "comica")),
    ("miche", ("economiche", "anatomiche", "comiche")),
    ("nico", ("tecnico", "unico", "organico")),
    ("nica", ("tecnica", "unica", "organica")),
    ("nici", ("tecnici", "unici", "organici")),
    ("niche", ("tecniche", "uniche", "organiche")),
    ("pico", ("antropico", "atipico", "ciclopico")),
    ("pica", ("antropica", "atipica", "etiopica")),
    ("pici", ("antropici", "atipici", "ciclopici")),
    ("piche", ("antropiche", "atipiche", "ciclopiche")),
    ("sico", ("fisico", "classico", "musico")),
    ("sica", ("fisica", "classica", "musica")),
    ("sici", ("caucasici", "astrofisici", "biofisici")),
    ("siche", ("classiche", "astrofisiche", "biofisiche")),
    ("tico", ("pratico", "politico", "automatico")),
    ("tica", ("pratica", "politica", "automatica")),
    ("tici", ("pratici", "politici", "automatici")),
    ("tiche", ("pratiche", "politiche", "automatiche")),
    ("arica", ("discarica", "prevarica", "rammarica")),
    ("eriche", ("atmosferiche", "difteriche", "emisferiche")),
    ("orica", ("allegorica", "categorica", "metaforica")),
    ("oriche", ("allegoriche", "categoriche", "metaforiche")),
    ("orici", ("allegorici", "categorici", "metaforici")),
    ("trica", ("altimetrica", "concentrica", "chilometrica")),
    ("trico", ("altimetrico", "concentrico", "chilometrico")),
    ("triche", ("altimetriche", "concentriche", "chilometriche")),
]


@pytest.mark.parametrize("word,expected", PROBES)
def test_probe_word(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word,expected", LECT_PROBES)
def test_lect_probe_word(lect, word, expected):
    assert G2P(lect).transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", UNCHANGED)
def test_unchanged_word(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


@pytest.mark.parametrize(
    "ending,word",
    [(e, w) for e, ws in CLASSES for w in ws],
)
def test_class_is_proparoxytone(ending, word):
    assert word.endswith(ending)
    ipa = G2P("it-IT").transcribe_word(word)
    assert _nuclei_after_stressed_vowel(ipa) == 2, ipa


@pytest.mark.parametrize("ending,words", CLASSES)
def test_class_has_three_words(ending, words):
    assert len(words) >= 3


# Known wrong: DìPIn p. 99 stresses the vowel before the a of these endings.
# The stress keys cannot make an unaccented ⟨ia⟩ a hiatus (issue 3013).
@pytest.mark.xfail(strict=True, reason="TigreGotico/orthography2ipa#3013")
@pytest.mark.parametrize("word,expected", [
    ("anemia", "aneˈmia"),              # p. 261
    ("fonologia", "fonoloˈdʒia"),       # p. 100
    ("cardiopatia", "kardjopaˈtia"),    # p. 101
    ("idrofobia", "idrofoˈbia"),        # p. 99
])
def test_stressed_ia_hiatus(word, expected):
    assert G2P("it-IT").transcribe_word(word) == expected


# Known wrong: DìPIn gives antepenult stress to nobile (p. 691) and periodico
# (p. 739); no listed class covers them (issue 3013).
@pytest.mark.xfail(strict=True, reason="TigreGotico/orthography2ipa#3013")
@pytest.mark.parametrize("word", ["nobile", "periodico"])
def test_unlisted_proparoxytone(word):
    ipa = G2P("it-IT").transcribe_word(word)
    assert _nuclei_after_stressed_vowel(ipa) == 2, ipa
