"""Stress and vowel height of common Italian words, as DìPIn (Canepari 2026) prints them.

Each value is the headword on the page in the comment, or an inflected form with the
same stem, in the notation of the spec (ː for a geminate).
"""
import re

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


# (word, the DìPIn transcription, page). E O are the open vowels and the apostrophe is the stress.
PRINTED = [
    ("dipendere", "di'pEndere", 454),
    ("intendere", "in'tEndere", 569),
    ("sospendere", "sos'pEndere", 876),
    ("stendere", "s'tEndere", 886),
    ("appendere", "ap'pEndere", 268),
    ("fraintendere", "frain'tEndere", 507),
    ("correggere", "kor'rEGGere", 421),
    ("emergere", "e'mErGere", 474),
    ("espellere", "es'pEllere", 484),
    ("tessere", "'tEssere", 913),
    ("celebre", "'cElebre", 379),
    ("scheletro", "s'kEletro", 841),
    ("catetere", "ka'tEtere", 375),
    ("parentesi", "pa'rEntezi", 725),
    ("zenzero", "*'QEnQero", 985),
    ("stereo", "s'tEreo", 887),
    ("costola", "'kOstola", 424),
    ("botola", "'bOtola", 328),
    ("rotolo", "'rOtolo", 820),
    ("suocera", "'swOcera", 895),
    ("suocero", "'swOcero", 895),
    ("cuocere", "'kwOcere", 432),
    ("mordere", "'mOrdere", 672),
    ("porgere", "'pOrGere", 764),
    ("sporgere", "s'pOrGere", 882),
    ("svolgere", "z'vOlGere", 897),
    ("sciogliere", "*'SOLLere", 844),
    ("riscuotere", "ris'kwOtere", 810),
    ("ricovero", "ri'kOvero", 806),
    ("femore", "'fEmore", 495),
    ("lucertola", "lu'cErtola", 616),
    ("sorprendere", "sor'prEndere", 875),
    ("tendere", "'tEndere", 909),
    ("vendere", "'vendere", 955),
    ("scendere", "*'Sendere", 841),
    ("proteggere", "pro'tEGGere", 778),
    ("femmina", "'femmina", 495),
    ("sedici", "'sedici", 850),
    ("tredici", "'tredici", 929),
    ("vergine", "'verGine", 958),
    ("individuo", "indi'viduo", 566),
    ("ingenuo", "in'GEnuo", 567),
    ("cardiaco", "kar'diako", 363),
    ("olimpiadi", "olim'piadi", 701),
    ("veicolo", "ve'ikolo", 954),
    ("estraneo", "es'traneo", 486),
    ("riesco", "ri'Esko", 807),
    ("chiunque", "ki'unkwe", 392),
    ("viaggio", "vi'aGGo", 961),
    ("cliente", "kli'Ente", 401),
    ("manuale", "manu'ale", 632),
    ("dialogo", "di'alogo", 450),
    ("trionfo", "tri'onfo", 932),
    ("albergo", "al'bErgo", 246),
    ("temo", "'tEmo", 908),
    ("decimo", "'dEcimo", 442),
    ("cinema", "'cinema", 396),
    ("euro", "'Euro", 488),
    ("alloggio", "al'lOGGo", 252),
    ("morbido", "'mOrbido", 672),
    ("vortice", "'vOrtice", 970),
    ("impersono", "imper'sono", 563),
    ("bastono", "bas'tono", 301),
    ("regola", "'rEgola", 800),
    ("simbolo", "'simbolo", 864),
    ("pantofola", "pan'tOfola", 722),
    ("spettacolo", "spet'takolo", 880),
    ("miracolo", "mi'rakolo", 660),
    ("pellicola", "pel'likola", 735),
    ("matricola", "ma'trikola", 642),
    ("angolo", "'angolo", 262),
    ("uccidere", "uc'cidere", 939),
    ("dirigere", "di'riGere", 454),
    ("esprimere", "es'primere", 485),
    ("rispondere", "ris'pondere", 811),
    ("piangere", "'pjanGere", 745),
    ("trappola", "'trappola", 928),
    ("carcere", "'karcere", 363),
    ("spargere", "s'parGere", 878),
    ("correre", "'korrere", 421),
    ("muscolo", "'muskolo", 678),
    ("bussola", "'bussola", 340),
    ("pallottola", "pal'lOttola", 719),
    ("giocattolo", "Go'kattolo", 529),
    ("succedere", "suc'cEdere", 893),
    ("pendolo", "'pEndolo", 735),
    ("ammettere", "am'mettere", 257),
    ("escludere", "es'kludere", 483),
    ("pericolo", "pe'rikolo", 738),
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
    ("vendono", "ˈvendono"), ("scendono", "ˈʃendono"), ("trascendono", "traʃˈʃendono"),
    ("proteggono", "proˈtɛɡːono"), ("tengono", "ˈtɛŋɡono"), ("offrono", "ˈɔfːrono"),
    ("seguono", "ˈseɡwono"), ("piacciono", "ˈpjatːʃono"), ("risuono", "riˈswɔno"),
    ("estranei", "eˈstranej"), ("aerea", "aˈɛrea"),
])
def test_inflected_forms(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,toscana,umbria,marche,roma", [
    ("chiesto", "ɛ", "e", "e", "ɛ"), ("bosco", "ɔ", "o", "o", "ɔ"),      # 390, 327
    ("crosta", "ɔ", "o", "ɔ", "ɔ"), ("orco", "ɔ", "o", "ɔ", "o"),        # 430, 707
    ("sincero", "ɛ", "ɛ", "e", "ɛ"), ("remo", "ɛ", "ɛ", "e", "e"),       # 865, 801
    ("gregge", "ɛ", "ɛ", "e", "ɛ"), ("esempio", "ɛ", "e", "e", "e"),     # 541, 483
    ("cieca", "ɛ", "ɛ", "e", "ɛ"), ("sedia", "ɛ", "ɛ", "ɛ", "e"),        # 394, 850
    ("richiedere", "ɛ", "e", "e", "ɛ"), ("bestia", "e", "ɛ", "ɛ", "ɛ"),  # 806, 312
    ("intero", "e", "ɛ", "ɛ", "ɛ"), ("enorme", "o", "ɔ", "ɔ", "ɔ"),      # 570, 477
])
def test_regional_height_follows_the_printed_mark(word, toscana, umbria, marche, roma):
    for lect, vowel in zip(("toscana", "umbria", "marche", "roma"), (toscana, umbria, marche, roma)):
        ipa = G2P(f"it-IT-x-{lect}").transcribe_word(word)
        assert re.search("[aeiouɛɔ]", ipa.split("ˈ")[1]).group() == vowel, (lect, ipa)


@pytest.mark.parametrize("word,ipa", [
    # DìPIn headwords with a stressed [i] before the last vowel: ferro'via p. 497, fol'lia p. 503,
    # pulit'zia p. 782, in'vio, ron'dzio, amnis'tia p. 257
    ("ferrovia", "ferːoˈvia"), ("follia", "foˈlːia"), ("pulizia", "pulitˈtsia"), ("pizzeria", "pitːseˈria"),
    ("energia", "enerˈdʒia"), ("energie", "enerˈdʒie"), ("invio", "iɱˈvio"), ("ronzio", "ronˈdzio"),
    ("amnistia", "amniˈstia"),
    # [uo] in two syllables: indi'viduo p. 566, in'genuo p. 567, 'mutuo p. 679
    ("individuo", "indiˈviduo"), ("ingenuo", "inʲˈdʒɛnuo"), ("mutuo", "ˈmutuo"),
    # homographs: the common reading is the noun; the other entry is a rare word or a verb form
    ("panico", "ˈpaniko"), ("secondino", "sekonˈdino"), ("cinema", "ˈtʃinema"),
    ("code", "ˈkode"),
    # [dz] first, 'Qia p. 986, 'Qio p. 987
    ("zia", "ˈdzia"), ("zio", "ˈdzio"),
    # an ending of the stress lists inside a word with another stress
    ("mongolia", "moŋˈɡɔlja"), ("immola", "iˈmːɔla"), ("chimere", "kiˈmɛre"), ("sottogola", "sotːoˈɡola"),
    # open and close vowels of an antepenult stress
    ("evito", "ˈɛvito"), ("lievito", "ˈljɛvito"), ("vertebra", "ˈvɛrtebra"), ("fosforo", "ˈfɔsforo"),
    ("discepolo", "diʃˈʃepolo"), ("arcivescovo", "artʃiˈveskovo"), ("seggono", "ˈsɛɡːono"),
    # the ending keeps its glide
    ("materia", "maˈtɛrja"), ("storia", "ˈstɔrja"), ("famiglia", "faˈmiʎʎa"), ("serie", "ˈsɛrje"),
    # e'redito p. 480, ne'cessito p. 685
    ("eredita", "eˈrɛdita"), ("necessita", "neˈtʃɛsːita"),
])
def test_stressed_hiatus_and_glide(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa
