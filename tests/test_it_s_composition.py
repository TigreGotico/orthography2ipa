"""Italian ⟨s⟩ at the start of the second part of a compound or prefixed word is /s/, not /z/.

DìPIn (Canepari 2026) §3.5.1, p. 88: «La pronuncia neutra e moderna tende a usare /s/ (non-sonora)
«tra vocali» solo nei casi di composizione (sia tra lessemi, che con grammemi), in cui il secondo
elemento cominci per -sV- e mantenga un valore semantico autonomo.» The page claims one thing: the
consonant that begins the second element. Each row of ``BOUNDARY_S`` holds a word that DìPIn prints with
/s/ there, its first element, and the page of the print (the lists of pp. 90 and 161-162, or the entry
page). The test reads the grapheme slot that starts at the end of the first element and asserts the best
reading of that one slot. It asserts nothing about stress, vowel quality or gemination, which the page does
not claim. ``S_STAYS`` holds words in which DìPIn prints /z/ for the first ⟨s⟩ (not a compound), or ⟨s⟩ before a
consonant; the table must leave that slot as it is. ``NO_CHANGE_PINS`` holds readings of other words that
the table must not move. They are the readings of the engine before the table, a pin and not a gold.
"""
import pytest

from orthography2ipa import G2P

BOUNDARY_S = [
    ("aerosiluro", "aero", 161),
    ("aerosol", "aero", 239),
    ("ambisessuale", "ambi", 161),
    ("angiosarcoma", "angio", 262),
    ("anterosuperiore", "antero", 161),
    ("antesignano", "ante", 161),
    ("antisemita", "anti", 265),
    ("antisettico", "anti", 161),
    ("antisismico", "anti", 265),
    ("archeosub", "archeo", 161),
    ("archisinagogo", "archi", 161),
    ("arcisemema", "arci", 271),
    ("arcisicuro", "arci", 161),
    ("arcoseno", "arco", 161),
    ("arcosolio", "arco", 161),
    ("asettico", "a", 279),
    ("asialia", "a", 161),
    ("asigmatico", "a", 161),
    ("asociale", "a", 279),
    ("astrosonda", "astro", 161),
    ("autosalone", "auto", 161),
    ("autosufficiente", "auto", 90),
    ("biosatellite", "bio", 161),
    ("biosistema", "bio", 316),
    ("bisecante", "bi", 317),
    ("biseco", "bi", 161),
    ("bisenso", "bi", 161),
    ("bisessuale", "bi", 161),
    ("bisettimanale", "bi", 90),
    ("bisettrice", "bi", 317),
    ("bisillabo", "bi", 161),
    ("caposala", "capo", 360),
    ("cariosoma", "cario", 161),
    ("centosedici", "cento", 90),
    ("cinesocio", "cine", 161),
    ("controsenso", "contro", 416),
    ("coprisella", "copri", 90),
    ("cosecante", "co", 161),
    ("cosegretario", "co", 161),
    ("criosonda", "crio", 161),
    ("criptosocialista", "cripto", 161),
    ("crittosocialista", "critto", 161),
    ("cromosoma", "cromo", 430),
    ("demosensibile", "demo", 161),
    ("dermosifilopata", "dermo", 161),
    ("desalare", "de", 90),
    ("deselezionare", "de", 161),
    ("diasistema", "dia", 161),
    ("disolfuro", "di", 161),
    ("disotto", "di", 161),
    ("ecosistema", "eco", 161),
    ("ecosonda", "eco", 469),
    ("elisocio", "eli", 161),
    ("emisaturo", "emi", 475),
    ("episema", "epi", 161),
    ("equiseto", "equi", 161),
    ("equisono", "equi", 161),
    ("extrasistole", "extra", 161),
    ("filosovietico", "filo", 161),
    ("fitosanitario", "fito", 161),
    ("fonosimbolo", "fono", 161),
    ("fotosintesi", "foto", 506),
    ("geosolare", "geo", 162),
    ("girasole", "gira", 531),
    ("idiosincrasia", "idio", 162),
    ("idrosalino", "idro", 162),
    ("infrasonoro", "infra", 162),
    ("infrasuoni", "infra", 567),
    ("intrasentire", "intra", 162),
    ("introsospinto", "intro", 162),
    ("ipnosintesi", "ipno", 162),
    ("iposolfito", "ipo", 90),
    ("iposomia", "ipo", 162),
    ("isosillabico", "iso", 162),
    ("macrosomia", "macro", 622),
    ("maxisomia", "maxi", 162),
    ("megasala", "mega", 162),
    ("metasemia", "meta", 162),
    ("microsolco", "micro", 656),
    ("microsomia", "micro", 656),
    ("microsonda", "micro", 656),
    ("miniserie", "mini", 162),
    ("monosemico", "mono", 162),
    ("monosillabo", "mono", 667),
    ("multisala", "multi", 162),
    ("multisecolare", "multi", 677),
    ("neosemia", "neo", 162),
    ("neurosecreto", "neuro", 162),
    ("omosessuale", "omo", 162),
    ("orosolubile", "oro", 162),
    ("ortosonante", "orto", 162),
    ("parasole", "para", 725),
    ("pirosolfato", "piro", 162),
    ("plurisecolare", "pluri", 162),
    ("polisemia", "poli", 760),
    ("polisillabo", "poli", 760),
    ("polisindeto", "poli", 162),
    ("portasapone", "porta", 765),
    ("presalario", "pre", 772),
    ("presapere", "pre", 772),
    ("preselezione", "pre", 90),
    ("presenile", "pre", 162),
    ("presentire", "pre", 162),
    ("preside", "pre", 772),
    ("presidenza", "pre", 772),
    ("presidio", "pre", 772),
    ("presiedere", "pre", 772),
    ("presocratico", "pre", 162),
    ("prosecco", "pro", 162),
    ("proseguire", "pro", 162),
    ("prosindaco", "pro", 778),
    ("pseudosoluzione", "pseudo", 162),
    ("psicosomatico", "psico", 780),
    ("radiosegnale", "radio", 162),
    ("radiosonda", "radio", 792),
    ("risale", "ri", 810),
    ("risalita", "ri", 810),
    ("risaluto", "ri", 810),
    ("risanare", "ri", 162),
    ("risano", "ri", 810),
    ("semiserio", "semi", 852),
    ("soprasottana", "sopra", 162),
    ("sottosegretario", "sotto", 162),
    ("sottosopra", "sotto", 876),
    ("sottosuolo", "sotto", 877),
    ("sovrasegmentale", "sovra", 162),
    ("spargisale", "spargi", 90),
    ("strasapere", "stra", 162),
    ("tachisintografo", "tachi", 162),
    ("tecnosintesi", "tecno", 162),
    ("teleselezione", "tele", 162),
    ("termosifone", "termo", 911),
    ("trasecolare", "tra", 162),
    ("trasentire", "tra", 162),
    ("trasudare", "tra", 90),
    ("trentasei", "trenta", 930),
    ("trisillabo", "tri", 933),
    ("ultrasonico", "ultra", 941),
    ("ultrasottile", "ultra", 162),
    ("ventisette", "venti", 956),
    ("vicesegretario", "vice", 962),
    ("vocosintesi", "voco", 162),
]

S_STAYS = [
    ("asilo", "z", 279),
    ("basilico", "z", 301),
    ("biasimo", "z", 313),
    ("biosfera", "s", 316),
    ("bisello", "z", 161),
    ("bisestile", "z", 161),
    ("bisogno", "z", 161),
    ("bisonte", "z", 317),
    ("bisunto", "z", 90),
    ("casa", "z", 161),
    ("casale", "z", 369),
    ("chiesa", "z", 390),
    ("cosa", "z", 422),
    ("desiderio", "z", 447),
    ("disegno", "z", 152),
    ("disonesto", "z", 456),
    ("misogino", "z", 90),
    ("museo", "z", 678),
    ("musica", "z", 90),
    ("poesia", "z", 758),
    ("presentare", "z", 162),
    ("presenza", "z", 772),
    ("prosa", "z", 778),
    ("prosapia", "z", 162),
    ("proselito", "z", 162),
    ("prosopopea", "z", 162),
    ("radioso", "z", 792),
    ("radiosveglia", "z", 792),
    ("residente", "z", 162),
    ("residuo", "z", 162),
    ("resiliente", "z", 162),
    ("resistere", "z", 803),
    ("risaltare", "z", 162),
    ("risalto", "z", 810),
    ("risanamento", "z", 810),
    ("risanato", "z", 810),
    ("riservato", "z", 162),
    ("risolvere", "z", 162),
    ("risorgimento", "z", 162),
    ("risorsa", "z", 161),
    ("risultato", "z", 811),
    ("rosa", "z", 368),
    ("trasandato", "z", 90),
    ("trisavolo", "z", 90),
    ("visita", "z", 966),
]

NO_CHANGE_PINS = {
    "asilo": "aˈzilo",
    "autista": "awˈtista",
    "basilico": "baˈziliko",
    "bisogno": "biˈzoɲɲo",
    "bisonte": "biˈzonte",
    "casale": "kaˈzale",
    "fisica": "ˈfizika",
    "radioso": "raˈdjozo",
    "residuo": "reˈzidwo",
    "risanamento": "rizanaˈmento",
    "risanato": "rizaˈnato",
    "risata": "riˈzata",
    "risultato": "rizulˈtato",
    "rosolare": "rozoˈlare",
    "trasandato": "trazanˈdato",
}


@pytest.fixture(scope="module")
def g2p():
    return G2P("it-IT")


def _slot_reading(g2p, word, start):
    slot = next(s for s in g2p.ipa_lattice(word) if s.span[0] == start)
    assert slot.grapheme == "s"
    return slot.candidates[0].ipa


@pytest.mark.parametrize("word,element,page", BOUNDARY_S)
def test_s_after_the_first_element_is_voiceless(g2p, word, element, page):
    assert _slot_reading(g2p, word, len(element)) == "s"


@pytest.mark.parametrize("word,consonant,page", S_STAYS)
def test_the_first_s_of_a_word_that_dipin_prints_otherwise_does_not_change(g2p, word, consonant, page):
    assert _slot_reading(g2p, word, word.index("s")) == consonant


@pytest.mark.parametrize("word", sorted(NO_CHANGE_PINS))
def test_words_without_a_boundary_keep_their_reading(g2p, word):
    assert g2p.transcribe(word) == NO_CHANGE_PINS[word]
