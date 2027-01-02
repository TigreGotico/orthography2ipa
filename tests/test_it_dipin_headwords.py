"""Stress and vowel height of common Italian words, as DìPIn (Canepari 2026) prints them.

Each value is the headword on the page in the comment, or an inflected form with the
same stem, in the notation of the spec (ː for a geminate).
"""
import re

import pytest

from orthography2ipa import G2P

HEADWORDS = {
    "posso": "ˈpɔsːo",           # 968, 767
    "subito": "ˈsubito",# 893, 621
    "vendere": "ˈvendere", "attendere": "aˈtːɛndere",  # 955, 285
    "perdono": "perˈdono",# 738, 228
    # a stressed ⟨ui⟩ in hiatus, and the diphthong of ⟨-uito⟩
    "contribuire": "kontribuˈire", "costruire": "kostruˈire", "costruisce": "kostruˈiʃʃe",
    "genuino": "dʒenuˈino", "ruina": "ruˈina",# 522, 822, 541
    "seguire": "seˈɡwire", "guida": "ˈɡwida",
    # -reo adjectives
}
# §3.12.6 p. 109: -ono is atonic, -osero, -esero, -essero (strong past)
PLURALS = {
    "vivono": "ˈvivono", "prendono": "ˈprɛndono", "possono": "ˈpɔsːono",
    "vedono": "ˈvedono",
    "lessero": "ˈlɛsːero", "potessero": "poˈtesːero", "stettero": "ˈstetːero",
}
# {T ɛ, UMLR e}, pp. 109-110
CONDITIONAL = {"avrebbe": "aˈvr{}bːe", "avrebbero": "aˈvr{}bːero",
               "sarebbe": "saˈr{}bːe", "ebbe": "ˈ{}bːe"}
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


# (word, the DìPIn transcription, page). E O are the open vowels and the apostrophe is the stress.
PRINTED = [
    ("simbolo", "'simbolo", 864),
    ("sciogliere", "*'SOLLere", 844),
    ("giocattolo", "Go'kattolo", 529),
    ("trappola", "'trappola", 928),
    ("angolo", "'angolo", 262),
    ("pericolo", "pe'rikolo", 738),
    ("pantofola", "pan'tOfola", 722),
    ("bussola", "'bussola", 340),
    ("muscolo", "'muskolo", 678),
    ("espellere", "es'pEllere", 484),
    ("regola", "'rEgola", 800),
    ("pallottola", "pal'lOttola", 719),
    ("dipendere", "di'pEndere", 454),
    ("intendere", "in'tEndere", 569),
    ("sospendere", "sos'pEndere", 876),
    ("stendere", "s'tEndere", 886),
    ("appendere", "ap'pEndere", 268),
    ("fraintendere", "frain'tEndere", 507),
    ("sorprendere", "sor'prEndere", 875),
    ("tendere", "'tEndere", 909),
    ("vendere", "'vendere", 955),
    ("scendere", "*'Sendere", 841),
    ("individuo", "indi'viduo", 566),
    ("cardiaco", "kar'diako", 363),
    ("olimpiadi", "olim'piadi", 701),
    ("riesco", "ri'Esko", 807),
    ("chiunque", "ki'unkwe", 392),
    ("euro", "'Euro", 488),
    ("spettacolo", "spet'takolo", 880),
    ("miracolo", "mi'rakolo", 660),
    ("pellicola", "pel'likola", 735),
    ("matricola", "ma'trikola", 642),
    ("uccidere", "uc'cidere", 939),
    ("dirigere", "di'riGere", 454),
    ("esprimere", "es'primere", 485),
    ("rispondere", "ris'pondere", 811),
    ("piangere", "'pjanGere", 745),
    ("carcere", "'karcere", 363),
    ("spargere", "s'parGere", 878),
    ("succedere", "suc'cEdere", 893),
    ("pendolo", "'pEndolo", 735),
    ("escludere", "es'kludere", 483),
    ("articolo", "ar'tikolo", 277),
]


def _stressed_part(text):
    """The vowels before the stress and from the stress on, with the height of the stressed one."""
    before, after = text.split("'", 1)
    vowels = [c for c in after if c in "aeiouEO"]
    return ("".join(c for c in before if c in "aeiouEO").lower(),
            vowels[0] + "".join(vowels[1:]).lower())


def _in_dipin_letters(ipa):
    """The glides count as vowels: DìPIn prints some of them as a vowel of its own."""
    for a, b in ("ɛE", "ɔO", "ˈ'", "ji", "wu"):
        ipa = ipa.replace(a, b)
    return ipa


@pytest.mark.parametrize("word,printed,page", PRINTED)
def test_stress_and_height_are_those_of_the_printed_headword(word, printed, page):
    got = _in_dipin_letters(G2P("it-IT").transcribe_word(word))
    assert _stressed_part(got) == _stressed_part(_in_dipin_letters(printed)), f"DìPIn p. {page}"


@pytest.mark.parametrize("word,ipa", [
    ("tengono", "ˈtɛŋɡono"),
    ("seguono", "ˈseɡwono"), ("piacciono", "ˈpjatːʃono"),
    ("aerea", "aˈɛrea"),
])
def test_inflected_forms(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,toscana,umbria,marche,roma", [
    ("remo", "ɛ", "ɛ", "e", "e"),       # 865, 801
])
def test_regional_height_follows_the_printed_mark(word, toscana, umbria, marche, roma):
    for lect, vowel in zip(("toscana", "umbria", "marche", "roma"), (toscana, umbria, marche, roma)):
        ipa = G2P(f"it-IT-x-{lect}").transcribe_word(word)
        assert re.search("[aeiouɛɔ]", ipa.split("ˈ")[1]).group() == vowel, (lect, ipa)


@pytest.mark.parametrize("word,ipa", [
    ("pizzeria", "pitːseˈria"),
    # DìPIn headwords with a stressed [i] before the last vowel: ferro'via p. 497, fol'lia p. 503,
    # pulit'zia p. 782, in'vio, ron'dzio, amnis'tia p. 257
    ("follia", "foˈlːia"),
    ("energia", "enerˈdʒia"), ("energie", "enerˈdʒie"),
    ("amnistia", "amniˈstia"),
    # [uo] in two syllables: indi'viduo p. 566, in'genuo p. 567, 'mutuo p. 679
    # homographs: the common reading is the noun; the other entry is a rare word or a verb form
    ("panico", "ˈpaniko"), ("secondino", "sekonˈdino"),
    ("code", "ˈkode"),
    # [dz] first, 'Qia p. 986, 'Qio p. 987
    ("zia", "ˈdzia"), ("zio", "ˈdzio"),
    # an ending of the stress lists inside a word with another stress
    # open and close vowels of an antepenult stress
    # the ending keeps its glide
    ("storia", "ˈstɔrja"), ("famiglia", "faˈmiʎʎa"),
    # e'redito p. 480, ne'cessito p. 685
])
def test_stressed_hiatus_and_glide(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa
