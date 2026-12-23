"""Stress and vowel height of common Italian words, as DìPIn (Canepari 2026) prints them.

Each value is the headword on the page in the comment, or an inflected form with the
same stem, in the notation of the spec (ː for a geminate).
"""
import pytest

from orthography2ipa import G2P

HEADWORDS = {
    "tempo": "ˈtɛmpo", "leggere": "ˈlɛdːʒere",       # 508, 471
    "voglio": "ˈvɔʎʎo", "posso": "ˈpɔsːo",           # 968, 767
    "subito": "ˈsubito", "macchina": "ˈmakːina",     # 893, 621
    "dollari": "ˈdɔlːari", "numero": "ˈnumero",      # 459, 696
    "problema": "proˈblɛma", "occhio": "ˈɔkːjo",     # 775, 698
    "idiota": "iˈdjɔta", "telecamera": "teleˈkamera",  # 559, 907
    "credere": "ˈkredere", "giovane": "ˈdʒovane",    # 426, 530
    "conoscere": "koˈnoʃʃere", "gomito": "ˈɡomito",  # 413, 537
    "vendere": "ˈvendere", "attendere": "aˈtːɛndere",  # 955, 285
    "perdono": "perˈdono", "abbandono": "abːanˈdono",  # 738, 228
    "patrono": "paˈtrɔno", "frastuono": "fraˈstwɔno",  # 730, 508
    "organo": "ˈɔrɡano", "corretto": "koˈrːɛtːo",      # 707, 421
    "maria": "maˈria", "aereo": "aˈɛreo",            # 287, 238
    # a stressed ⟨ui⟩ in hiatus, and the diphthong of ⟨-uito⟩
    "contribuire": "kontribuˈire", "costruire": "kostruˈire", "costruisce": "kostruˈiʃʃe",
    "genuino": "dʒenuˈino", "ruina": "ruˈina", "gratuito": "ɡraˈtujto",  # 522, 822, 541
    "seguire": "seˈɡwire", "guida": "ˈɡwida", "altrui": "alˈtruj",
    # -reo adjectives
    "ferreo": "ˈfɛrːeo", "ferrei": "ˈfɛrːej", "aurei": "ˈawrej", "sulfurea": "sulˈfurea",
}
# §3.12.6 p. 109: -ono is atonic, -osero, -esero, -essero (strong past)
PLURALS = {
    "vivono": "ˈvivono", "prendono": "ˈprɛndono", "possono": "ˈpɔsːono",
    "vedono": "ˈvedono", "presero": "ˈprezero", "risposero": "riˈspozero",
    "lessero": "ˈlɛsːero", "potessero": "poˈtesːero", "stettero": "ˈstetːero",
}
# {T ɛ, UMLR e}, pp. 109-110
CONDITIONAL = {"avrebbe": "aˈvr{}bːe", "avrebbero": "aˈvr{}bːero",
               "sarebbe": "saˈr{}bːe", "ebbe": "ˈ{}bːe", "ebbi": "ˈ{}bːi"}
VOWEL = {"it-IT": "ɛ", "it-IT-x-toscana": "ɛ", "it-IT-x-umbria": "e",
         "it-IT-x-marche": "e", "it-IT-x-roma": "e"}
ROWS = {**HEADWORDS, **PLURALS}


@pytest.mark.parametrize("word", ROWS)
def test_headword(word):
    assert G2P("it-IT").transcribe_word(word) == ROWS[word]


@pytest.mark.parametrize("code", VOWEL)
@pytest.mark.parametrize("word", CONDITIONAL)
def test_regional_conditional(code, word):
    assert G2P(code).transcribe_word(word) == CONDITIONAL[word].format(VOWEL[code])
