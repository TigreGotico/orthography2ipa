"""it-IT words against the entries of DìPIn (Canepari 2026). The page is the page of the headword."""
import re

import pytest

from orthography2ipa import G2P

WORDS = [
    # the vowel of ⟨ci gi sci gli⟩ counts for the consonant after it
    ("deciso", 442, "deˈtʃizo"), ("preciso", 770, "preˈtʃizo"), ("ucciso", 939, "uˈtːʃizo"),
    ("cigno", 395, "ˈtʃiɲɲo"), ("ciglio", 395, "ˈtʃiʎʎo"), ("giglio", 528, "ˈdʒiʎʎo"),
    ("amicizia", 256, "amiˈtʃittsja"), ("esercizio", 484, "ezerˈtʃittsjo"),
    # voiced ⟨z⟩
    ("pranzo", 769, "ˈprandzo"), ("azienda", 289, "adˈdzjɛnda"), ("magazzino", 624, "maɡaˈdːzino"),
    ("mezzanotte", 654, "medːzaˈnɔtːe"), ("benzina", 309, "benˈdzina"), ("romanzo", 816, "roˈmandzo"),
    ("azzurro", 290, "aˈdːzurːo"), ("orizzonte", 708, "oriˈdːzonte"), ("orzo", 710, "ˈɔrdzo"),
    ("gazebo", 520, "ɡadˈdzɛbo"), ("zenzero", 985, "ˈdzɛndzero"), ("prozio", 780, "prodˈdzio"),
    # voiceless ⟨s⟩ between vowels
    ("stasera", 885, "staˈsera"), ("dinosauro", 453, "dinoˈsawro"), ("musulmano", 678, "musulˈmano"),
    ("risiede", 811, "riˈsjɛde"), ("ventisei", 956, "ventiˈsɛj"), ("verosimile", 958, "veroˈsimile"),
    # stress
    ("resistere", 803, "reˈzistere"), ("assistere", 280, "aˈsːistere"), ("evolvere", 489, "eˈvɔlvere"),
    ("presiedere", 772, "preˈsjɛdere"), ("console", 414, "ˈkɔnsole"),
    # vowel height
    ("poi", 758, "ˈpɔj"), ("lettera", 603, "ˈletːera"), ("colonia", 407, "koˈlɔnja"),
    ("scoglio", 845, "ˈskɔʎʎo"), ("ginepro", 529, "dʒiˈnɛpro"),
    # loans
    ("hotel", 554, "oˈtɛl"), ("weekend", 974, "wiˈkɛnd"), ("computer", 411, "komˈpjuter"),
    ("show", 861, "ˈʃo"), ("stress", 891, "ˈstrɛs"), ("jeans", 582, "ˈdʒins"),
]


@pytest.mark.parametrize("word,page,ipa", WORDS)
def test_headword(word, page, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    ("stronzo", "ˈstrontso"), ("sforzo", "ˈsfɔrtso"), ("ragazzino", "raɡaˈtːsino"), ("arroganza", "arːoˈɡantsa"),
    ("risolvere", "riˈzɔlvere"), ("risorgimento", "rizordʒiˈmento"), ("spargisale", "spardʒiˈsale"),
    ("reggiseno", "redːʒiˈseno"), ("negromante", "neɡroˈmante"), ("arcisicuro", "artʃisiˈkuro"),
])
def test_contrast_word_keeps_its_consonant(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    ("mezzi", "ˈmɛdːzi"), ("mezzore", "meˈdːzore"), ("aziendale", "addzjenˈdale"), ("pranzare", "pranˈdzare"),
    ("orizzontale", "oridːzonˈtale"), ("uccisione", "utːʃiˈzjone"), ("cigni", "ˈtʃiɲɲi"), ("farcisci", "farˈtʃiʃʃi"),
])
def test_form_keeps_the_consonant_of_its_headword(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,page", [("chiromanzia", 391), ("negromanzia", 685), ("piromanzia", 752)])
def test_manzia_has_voiceless_z(word, page):
    ipa = G2P("it-IT").transcribe_word(word)
    assert "ts" in ipa and "dz" not in ipa


# the page and the position of the stressed nucleus from the end, as the headword prints them
ENDINGS = [
    ("glottide", 534, 3),
    ("quadrupede", 785, 3),
    ("acerrimo", 233, 3),
    ("acefalo", 233, 3),
    ("accadico", 231, 3),
    ("quadrilatero", 785, 3),
    ("cinofilo", 396, 3),
    ("fulgido", 510, 3),
    ("abbrustolo", 229, 3),
    ("apofisi", 267, 3),
    ("buzzico", 340, 3),
    ("cottimo", 425, 3),
    ("encefalo", 475, 3),
    ("galbulo", 515, 3),
    ("isonomo", 577, 3),
    ("molteplice", 664, 3),
    ("periptero", 739, 3),
    ("quadricipite", 785, 3),
    ("settemplice", 857, 3),
    ("tepido", 910, 3),
    ("sinonimia", 866, 2),
    ("cartomanzia", 368, 2),
    ("emofilia", 475, 2),
    ("leggiadria", 600, 2),
    ("peripezia", 739, 2),
    ("telefonia", 907, 2),
    ("misoginia", 661, 2),
    ("funivia", 511, 2),
]


@pytest.mark.parametrize("word,page,position", ENDINGS)
def test_stress_of_an_ending(word, page, position):
    after = G2P("it-IT").transcribe_word(word).split("ˈ")[1]
    assert sum(c in "aeiouɛɔ" for c in after) == position


@pytest.mark.parametrize("word", [
    "risparmia", "imbroglia", "etiopia", "anastasia", "eugenia", "conia", "cardia", "progenie", "ingaggia",
])
def test_a_word_outside_the_class_keeps_its_glide(word):
    assert not re.search("ˈ[^aeiouɛɔ]*i[ae]$", G2P("it-IT").transcribe_word(word))


# names and inflected forms that end like a listed ending and have another stress or consonant
@pytest.mark.parametrize("word,page,ipa", [
    ("olimpiade", 701, "olimˈpjade"), ("vezzano", 961, "veˈtːsano"), ("talarico", 901, "talaˈriko"),
    ("polinesia", 760, "poliˈnɛzja"), ("tripolitania", 932, "tripoliˈtanja"), ("temperie", 908, "temˈpɛrje"),
    ("pudichi", 781, "puˈdiki"), ("perfora", 738, "perˈfɔra"), ("litania", 609, "litaˈnia"),
    ("svolazzare", 897, "zvolaˈtːsare"), ("indolenzimento", 566, "indolentsiˈmento"), ("garzia", 518, "ɡarˈtsia"), ("garzía", 518, "ɡarˈtsia"),
    ("vestfalia", 960, "vestˈfalja"), ("westfalia", 974, "vestˈfalja"), ("microcefalia", 656, "mikrotʃefaˈlia"),
    ("liberaci", 605, "ˈliberatʃi"), ("prozia", 780, "prodˈdzia"), ("tesprozia", 913, "teˈsprottsja"),
    ("cereseto", 383, "tʃereˈzeto"),
])
def test_ending_or_stem_does_not_reach_another_word(word, page, ipa):
    assert re.sub("[eɛ]", "e", G2P("it-IT").transcribe_word(word)) == re.sub("[eɛ]", "e", ipa)


@pytest.mark.parametrize("lect", ["marche", "roma", "toscana", "umbria"])
def test_central_lects_keep_a_voiceless_s_after_ci(lect):
    g = G2P(f"it-IT-x-{lect}")
    assert [g.transcribe_word(w) for w in ("deciso", "precisione")] == ["deˈtʃiso", "pretʃiˈsjone"]


def test_tuscan_lettera_is_open():
    """DìPIn p. 603 gives the open vowel for Tuscany."""
    assert G2P("it-IT-x-toscana").transcribe_word("lettera") == "ˈlɛtːera"


@pytest.mark.parametrize("lect, word, page, ipa", [
    ("marche", "pranzo", 769, "ˈprantso"), ("roma", "pranzo", 769, "ˈprantso"), ("umbria", "pranzo", 769, "ˈprantso"),
    ("toscana", "pranzo", 769, "ˈprandzo"), ("toscana", "menzogna", 650, "menˈtsoɲɲa"),
    ("toscana", "sbronzo", 838, "ˈzbrontso"), ("toscana", "prozio", 780, "protˈtsio"), ("umbria", "razzi", 797, "ˈratːsi"), ("marche", "ruzzo", 823, "ˈrutːso"),
    ("toscana", "azzecco", 289, "aˈtːsekːo"), ("toscana", "ginepro", 529, "dʒiˈnepro"), ("marche", "ginepro", 529, "dʒiˈnepro"),
    ("toscana", "lebbra", 599, "ˈlebːra"), ("marche", "gotta", 538, "ˈɡotːa"), ("toscana", "verdognolo", 957, "verˈdoɲɲolo"),
    ("umbria", "tagliere", 900, "taʎˈʎere"), ("roma", "seggio", 850, "ˈsedːʒo"), ("umbria", "cordoglio", 418, "korˈdoʎʎo"),
])
def test_region_has_its_first_mark(lect, word, page, ipa):
    """DìPIn prints regional marks after the headword: t (Toscana), u (Umbria), m (Marche), r (Roma)."""
    assert G2P(f"it-IT-x-{lect}").transcribe(word) == ipa


@pytest.mark.parametrize("lect, word, ipa", [
    *((lect, word, ipa) for lect in ("marche", "roma", "umbria")
      for word, ipa in (("pranzi", "ˈprantsi"), ("pranzare", "pranˈtsare"), ("dopopranzo", "dopoˈprandzo"))),
    ("toscana", "pranzare", "pranˈdzare"), ("toscana", "inzuppare", "intsuˈpːare"),
    ("toscana", "marzapani", "martsaˈpani"), ("toscana", "sbronzarsi", "zbronˈtsarsi"),
    ("toscana", "prozii", "protˈtsii"), ("toscana", "bronzi", "ˈbrondzi"), ("umbria", "inzuppare", "indzuˈpːare"),
    ("umbria", "penzolo", "ˈpɛntsolo"), ("umbria", "penzolare", "pentsoˈlare"), ("umbria", "spenzolo", "ˈspɛndzolo"),
    *((lect, word, ipa) for lect in ("marche", "roma")
      for word, ipa in (("bazza", "ˈbatːsa"), ("bazze", "ˈbatːse"), ("gazze", "ˈɡadːze"))),
])
def test_regional_form_keeps_the_consonant_of_its_headword(lect, word, ipa):
    assert G2P(f"it-IT-x-{lect}").transcribe(word) == ipa


@pytest.mark.parametrize("word,page,ipa", [
    ("adenoma", 237, "adeˈnɔma"), ("sarcoma", 834, "sarˈkɔma"), ("roma", 816, "ˈroma"),
    ("tiroideo", 917, "tirojˈdɛo"), ("eroico", 482, "eˈrɔjko"), ("giambico", 527, "ˈdʒambiko"),
    ("testuggine", 913, "teˈstudːʒine"), ("pernici", 739, "perˈnitʃi"), ("panacea", 720, "panaˈtʃɛa"),
    ("pleurico", 756, "ˈplɛwriko"), ("miosi", 660, "miˈɔzi"), ("glioma", 534, "ɡliˈɔma"),
    ("rebus", 798, "ˈrɛbus"), ("deficit", 443, "ˈdɛfitʃit"), ("ameba", 256, "aˈmɛba"),
    ("napoli", 682, "ˈnapoli"), ("genova", 522, "ˈdʒɛnova"), ("stefano", 886, "ˈstɛfano"), ("davide", 439, "ˈdavide"),
    ("giuseppe", 532, "dʒuˈzɛpːe"), ("antonio", 266, "anˈtɔnjo"), ("europa", 488, "ewˈrɔpa"),
    ("venezia", 956, "veˈnɛttsja"), ("canada", 354, "ˈkanada"), ("everest", 489, "ˈɛverest"),
    ("padova", 716, "ˈpadova"), ("udine", 939, "ˈudine"), ("rimini", 808, "ˈrimini"), ("modena", 663, "ˈmɔdena"),
    ("teramo", 910, "ˈtɛramo"), ("cagliari", 345, "ˈkaʎʎari"), ("aosta", 267, "aˈɔsta"), ("bergamo", 309, "ˈbɛrɡamo"),
    ("cesare", 385, "ˈtʃezare"), ("kenya", 587, "ˈkɛnja"), ("zeus", 986, "ˈdzɛws"),
])
def test_name_learned_noun_or_loan(word, page, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    ("sicari", "siˈkari"), ("sciamano", "ʃaˈmano"), ("sciamani", "ʃaˈmani"), ("legnano", "leɲˈɲano"), ("arrotino", "arːoˈtino"), ("provvide", "proˈvvide"),
    ("montale", "monˈtale"), ("murano", "muˈrano"), ("graziano", "ɡratˈtsjano"), ("parodi", "paˈrɔdi"),
    ("canova", "kaˈnɔva"), ("cassano", "kaˈsːano"), ("conversano", "koɱverˈsano"), ("orino", "oˈrino"),
    ("spezzino", "speˈtːsino"), ("prestino", "preˈstino"), ("piccioli", "piˈtːʃɔli"), ("concita", "konʲˈtʃita"),
    ("adulteri", "aˈdulteri"),  # two nouns: DìPIn prints the plural of adultero first
])
def test_common_noun_keeps_its_reading_beside_a_name_or_a_verb_form(word, ipa):
    """DìPIn has the surname Sicari and the verb forms sciamano and legnano with another stress."""
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    ("ascorbico", "aˈskɔrbiko"), ("ascorbica", "aˈskɔrbika"), ("ascorbici", "aˈskɔrbitʃi"), ("ascorbiche", "aˈskɔrbike"),
    ("aerobico", "aeˈrɔbiko"), ("aerobici", "aeˈrɔbitʃi"), ("aerobiche", "aeˈrɔbike"),
    ("cubiche", "ˈkubike"), ("giambiche", "ˈdʒambike"), ("rubriche", "ruˈbrike"),
])
def test_forms_of_an_adjective_in_bico(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("lect,word,ipa", [
    ("roma", "condiscepolo", "kondiʃˈʃɛpolo"), ("roma", "vergogna", "verˈɡɔɲɲa"), ("roma", "vergognalo", "verˈɡɔɲɲalo"),
    ("roma", "svelala", "ˈzvɛlala"), ("roma", "sfogala", "ˈsfɔɡala"), ("marche", "sfogala", "ˈsfɔɡala"),
])
def test_a_verb_with_a_pronoun_has_the_regional_vowel_of_the_verb(lect, word, ipa):
    assert G2P(f"it-IT-x-{lect}").transcribe_word(word) == ipa


@pytest.mark.parametrize("lect,verb,vowel", [
    # The mark of the verb entry, not of a noun or participle: DìPIn im'pOsto (io), 'vOlgo (io), 'vOlto (io)
    ("toscana", "imposta", "ɔ"), ("umbria", "imposta", "ɔ"), ("umbria", "volga", "ɔ"), ("roma", "volga", "ɔ"),
    ("roma", "volta", "ɔ"), ("roma", "svela", "ɛ"), ("roma", "rivela", "ɛ"), ("toscana", "frena", "ɛ"),
    ("roma", "mescola", "ɛ"), ("marche", "mescola", "ɛ"), ("umbria", "mescola", "ɛ"),
    ("marche", "sfoga", "ɔ"), ("roma", "sfoga", "ɔ"), ("marche", "rema", "e"), ("roma", "rema", "e"),
    ("umbria", "impiega", "e"), ("marche", "impiega", "e"),
])
def test_each_pronoun_leaves_the_vowel_of_the_verb(lect, verb, vowel):
    engine = G2P(f"it-IT-x-{lect}")
    for pronoun in ("", "ci", "la", "li", "lo", "mi", "gli"):
        stressed = engine.transcribe_word(verb + pronoun).split("ˈ")[1]
        assert next(c for c in stressed if c in "aeɛioɔu") == vowel, verb + pronoun


@pytest.mark.parametrize("word,ipa", [
    # DìPIn p. 100 '-izz- (suff. verb.) /-ˈidzdz-/: analizzo': each form of the verb
    ("organizzi", "orɡaˈnidːzi"), ("utilizzava", "utiliˈdːzava"), ("analizzerebbe", "analidːzeˈrɛbːe"),
    ("pubblicizzare", "pubːlitʃiˈdːzare"), ("tipizzo", "tiˈpidːzo"), ("realizziamo", "realiˈdːzjamo"),
    ("umanizzare", "umaniˈdːzare"), ("rateizzo", "rateˈidːzo"),
    # stems and names with /tsts/ first
    ("indirizzi", "indiˈritːsi"), ("schizzava", "skiˈtːsava"), ("rizzarono", "riˈtːsarono"),
    ("pizzicare", "pitːsiˈkare"), ("stizzito", "stiˈtːsito"), ("capizzi", "kaˈpitːsi"), ("svizzera", "ˈzvitːsera"),
    # indicare: DìPIn 'indiko (io)
    ("indico", "ˈindiko"), ("indica", "ˈindika"), ("indicano", "ˈindikano"),
])
def test_the_verb_suffix_izz_is_voiced(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    # DìPIn p. 97 '-ano (3 pl.) /-ˈ-ano/', p. 100 '-ino (3 pl.) /-ˈ-ino/': the stressed vowel of the first person
    ("accennano", "aˈtːʃenːano"), ("accennino", "aˈtːʃenːino"), ("acidificano", "atʃiˈdifikano"),
    ("giustifichi", "dʒuˈstifiki"), ("soffochi", "ˈsɔfːoki"), ("moraleggiano", "moraˈledːʒano"),
    ("inaugurano", "iˈnawɡurano"), ("reiterano", "reˈiterano"), ("duellano", "duˈɛlːano"),
    # the noun, the diminutive and the name keep their reading
    ("tettino", "teˈtːino"), ("terzino", "terˈtsino"), ("mendico", "menˈdiko"), ("panino", "paˈnino"),
])
def test_present_forms_keep_the_stress_of_the_verb(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    ("arabe", "ˈarabe"), ("languidi", "ˈlaŋɡwidi"), ("postume", "ˈpɔstume"), ("setole", "ˈsetole"),
    ("abitacoli", "abiˈtakoli"), ("autografe", "awˈtɔɡrafe"), ("cinquantesima", "tʃiŋkwanˈtɛzima"),
    ("soprabito", "soˈprabito"), ("penultimo", "peˈnultimo"), ("lascito", "ˈlaʃʃito"),
    # DìPIn p. 100 '-ismo /-ˈizmo/: ateismo'
    ("ateismo", "ateˈizmo"), ("eroismo", "eroˈizmo"), ("cucchiaino", "kukːjaˈino"), ("spogliatoi", "spoʎʎaˈtoi"),
])
def test_inflected_forms_keep_the_stress_of_the_headword(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("lect", ["toscana", "umbria", "marche", "roma"])
@pytest.mark.parametrize("verb,forms", [("svelo", ("svelano", "svelino")), ("menomo", ("menomano", "menomino"))])
def test_a_lect_gives_the_plural_the_vowel_of_its_singular(lect, verb, forms):
    engine = G2P(f"it-IT-x-{lect}")
    vowel = engine.transcribe_word(verb).split("ˈ")[1]
    vowel = next(c for c in vowel if c in "eɛ")
    for form in forms:
        stressed = engine.transcribe_word(form).split("ˈ")[1]
        assert next(c for c in stressed if c in "aeɛioɔu") == vowel, form


@pytest.mark.parametrize("word,ipa", [
    # DìPIn: telescopio /telesˈkɔpjo/, boscaiolo /boskaˈjɔlo/ (p. 96); the other words follow an ending or a base
    ("tecnologici", "teknoˈlɔdʒitʃi"), ("biblioteche", "bibljoˈtɛke"), ("boscaioli", "boskaˈjɔli"),
    ("telescopi", "teleˈskɔpi"), ("raccolse", "raˈkːɔlse"), ("costruendo", "kostˈrwɛndo"),
    ("indiretto", "indiˈrɛtːo"), ("inesperto", "ineˈspɛrto"),
    # DìPIn p. 109 '-etti /-ˈetti. -E-/' (past tense), and mettere: the close vowel comes first
    ("credette", "kreˈdetːe"), ("mettere", "ˈmetːere"), ("averla", "aˈverla"),
])
def test_inflected_forms_keep_the_vowel_of_the_headword(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    # DìPIn prints [tts] first in the names Rizzoli, Vizzini, Capizzi and in pizza (p. 92 '-zz- (non suff.)')
    ("rizzoli", "riˈtːsɔli"), ("vizzini", "viˈtːsini"), ("capizzi", "kaˈpitːsi"), ("pizzina", "piˈtːsina"),
    ("portapizza", "portaˈpitːsa"), ("attizzare", "atːiˈtːsare"), ("indirizzano", "indiˈritːsano"),
    # DìPIn p. 100 '-izz- (suff. verb.) /-ˈidzdz-/'
    ("celebrizzare", "tʃelebriˈdːzare"), ("didattizzare", "didatːiˈdːzare"), ("organizzi", "orɡaˈnidːzi"),
    ("idrizzare", "idriˈdːzare"), ("zizzania", "dziˈdːzanja"),
    # every form of a verb whose headword has [tts]: indirizzo &indi'riqqo, raddrizzo rad'driqqo, schizzo s'kiqqo
    ("indirizzò", "indiriˈtːsɔ"), ("raddrizzerà", "radːritːseˈra"), ("schizzò", "skiˈtːsɔ"),
    ("sguizzava", "zɡwiˈtːsava"), ("indirizzamento", "indiritːsaˈmento"), ("indirizziamolo", "indiriˈtːsjamolo"),
    ("adizzerà", "aditːseˈra"), ("pizzino", "piˈtːsino"), ("pizzamiglio", "pitːsaˈmiʎʎo"), ("comunistizzare", "komunistiˈdːzare"),
    # azzero aQ'QEro, battezzo bat'teQQo; a verb form with a pronoun
    ("azzerò", "adːzeˈrɔ"), ("battezzò", "batːeˈdːzɔ"), ("azzerarlo", "adːzeˈrarlo"), ("azzimò", "adːziˈmɔ"),
    ("utilizzalo", "utiˈlidːzalo"), ("organizzami", "orɡaˈnidːzami"), ("ammazzerò", "amːatːseˈrɔ"),
])
def test_izz_is_voiced_in_the_verb_suffix_only(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


def test_one_verb_and_one_compound_have_one_z():
    italian = G2P("it-IT")
    assert [italian.transcribe_word(w) for w in ("rattizzo", "rattizza", "rattizzare", "derattizza")] == \
        ["raˈtːitːso", "raˈtːitːsa", "ratːiˈtːsare", "deraˈtːidːza"]
    for lect in ("umbria", "marche", "roma", "toscana"):
        assert G2P(f"it-IT-x-{lect}").transcribe_word("automezzo") == "awtoˈmɛdːzo", lect


@pytest.mark.parametrize("word,ipa", [
    # DìPIn headwords: valuto 'valuto, commuto 'kOmmuto, sollecito sol'lecito, trionfo tri'onfo, rievoco ri'Evoko
    ("valutano", "ˈvalutano"), ("commutano", "ˈkɔmːutano"), ("sollecitano", "soˈlːetʃitano"),
    ("commuto", "ˈkɔmːuto"), ("istigo", "ˈistiɡo"), ("appuri", "ˈapːuri"), ("desola", "ˈdɛzola"),
    ("espleto", "ˈɛspleto"), ("fagociti", "faˈɡɔtʃiti"), ("fagocito", "faˈɡɔtʃito"), ("fagocita", "faˈɡɔtʃita"), ("riesumo", "ˈrjɛzumo"), ("rubrico", "ˈrubriko"),
    ("intimano", "ˈintimano"), ("deificano", "deˈifikano"), ("resuscita", "reˈsuʃʃita"),
    ("valuta", "vaˈluta"), ("rubrica", "ruˈbrika"), ("costato", "koˈstato"),
    ("trionfano", "ˈtrjoɱfano"), ("rievoca", "ˈrjɛvoka"), ("rinvia", "riɱˈvia"),
    # the noun, the adjective and the name keep their reading
    ("isolano", "izoˈlano"), ("angolano", "aŋɡoˈlano"), ("trebbiano", "treˈbːjano"), ("salvino", "salˈvino"),
])
def test_the_plural_has_the_stress_of_the_dipin_singular(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,open_in", [
    # the regional marks of DìPIn: cetra '-e- (tumlr e/E)', redini '-E- (t E/e, umlr e/E)', pancera '-e- (tr E, uml e)',
    # decentro '-e- (t E, umlr e)', umanesimo '-Ez- (tr e, u E/e, ml e/E)', erbivendolo '-'vE- (tmlr)'
    ("cetra", ""), ("redini", "t"), ("pancera", "tr"), ("decentro", "t"), ("umanesimo", "u"),
])
def test_a_lect_has_the_vowel_of_its_dipin_mark(word, open_in):
    for letter, lect in (("t", "toscana"), ("u", "umbria"), ("m", "marche"), ("r", "roma")):
        stressed = G2P(f"it-IT-x-{lect}").transcribe_word(word).split("ˈ")[1]
        vowel = next(c for c in stressed if c in "eɛ")
        assert vowel == ("ɛ" if letter in open_in else "e"), lect
