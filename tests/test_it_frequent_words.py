"""Frequent Italian words whose stress or vowel height the spelling does not show.

Each page is that of the headword in DìPIn (Canepari 2026). An inflected form gives the page of its headword.
"""
import pytest

from orthography2ipa import G2P, get

HEIGHT = [
    ("volta", 479, "ˈvɔlta"), ("donna", 461, "ˈdɔnːa"), ("guerra", 546, "ˈɡwɛrːa"), ("corpo", 420, "ˈkɔrpo"),
    ("adesso", 237, "aˈdɛsːo"), ("tesoro", 913, "teˈzɔro"), ("forza", 505, "ˈfɔrtsa"), ("gioco", 529, "ˈdʒɔko"),
    ("verso", 959, "ˈvɛrso"), ("resta", 803, "ˈrɛsta"), ("restano", 803, "ˈrɛstano"), ("porta", 765, "ˈpɔrta"),
    ("vangelo", 951, "vanʲˈdʒɛlo"), ("credito", 426, "ˈkredito"),
]
STRESS = [
    ("difficile", 452, "diˈfːitʃile"), ("epoca", 479, "ˈɛpoka"), ("secolo", 849, "ˈsɛkolo"),
    ("zucchero", 989, "ˈdzukːero"), ("filosofo", 499, "fiˈlɔzofo"), ("scientifico", 844, "ʃenˈtifiko"),
    ("sifilide", 863, "siˈfilide"), ("amano", 108, "ˈamano"), ("parlino", 109, "ˈparlino"),
]
HIATUS = [
    ("periodo", 739, "peˈriodo"), ("borghesia", 326, "borɡeˈzia"), ("zodiaco", 988, "dzoˈdiako"),
    ("triade", 931, "ˈtriade"), ("pendio", 735, "penˈdio"), ("diluito", 452, "diluˈito"),
    ("sceicco", 841, "ʃeˈikːo"), ("ungheria", 942, "uŋɡeˈria"), ("diocesi", 453, "diˈɔtʃezi"),
    ("pituita", 754, "piˈtujta"),
    # DìPIn prints the frequent word first where a spelling has two readings
    ("esercito", 484, "eˈzɛrtʃito"), ("compito", 410, "ˈkompito"), ("fascino", 493, "ˈfaʃʃino"),
    ("ipotesi", 575, "iˈpɔtezi"), ("collo", 407, "ˈkɔlːo"),
]
# The third person plural keeps the stress and the vowel of the first person, whose page this is.
PLURALS = [
    ("significano", 863, "siɲˈɲifikano"), ("provocano", 779, "ˈprɔvokano"), ("ordinano", 707, "ˈordinano"),
    ("celebrano", 379, "ˈtʃɛlebrano"), ("meritino", 651, "ˈmɛritino"), ("credano", 426, "ˈkredano"),
    ("mettano", 654, "ˈmetːano"), ("tengano", 909, "ˈtɛŋɡano"), ("osservano", 711, "oˈsːɛrvano"),
    ("diano", 450, "ˈdiano"),
]
INFLECTED = [
    ("prende", 771, "ˈprɛnde"), ("perdi", 738, "ˈpɛrdi"), ("succede", 893, "suˈtːʃɛde"), ("dipende", 454, "diˈpɛnde"),
    ("occhi", 698, "ˈɔkːi"), ("orologi", 709, "oroˈlɔdʒi"), ("toglie", 919, "ˈtɔʎʎe"), ("begli", 306, "ˈbɛʎʎi"),
]
# An exception or a stress row for a word that no rule reads correctly
WORDS = [
    ("regia", 800, "reˈdʒia"), ("psicologi", 780, "psiˈkɔlodʒi"), ("poliestere", 759, "poliˈɛstere"),
    ("lettone", 603, "ˈlɛtːone"), ("hacienda", 549, "aˈsjɛnda"), ("neutro", 688, "ˈnɛwtro"),
    ("terapeutico", 910, "teraˈpɛwtiko"), ("consueto", 414, "konsuˈɛto"), ("affluenza", 240, "afːluˈɛntsa"),
    ("influenzano", 567, "iɱfluˈɛntsano"), ("eureka", 488, "ˈɛwreka"), ("introiti", 571, "inˈtrɔjti"),
    ("curriculum", 433, "kuˈrːikulum"),
    ("consueti", 414, "konsuˈɛti"), ("cruente", 431, "kruˈɛnte"), ("terapeutiche", 910, "teraˈpɛwtike"),
    ("reuma", 804, "ˈrɛwma"), ("acciaieria", 231, "atːʃajeˈria"),
]
# The first pages of the dictionary
LETTER_A = [
    ("abbattere", 228, "aˈbːatːere"), ("aborto", 230, "aˈbɔrto"), ("accento", 231, "aˈtːʃɛnto"),
    ("accordo", 232, "aˈkːɔrdo"), ("accolgo", 232, "aˈkːɔlɡo"), ("accorrere", 232, "aˈkːorːere"),
    ("accrescere", 233, "aˈkːreʃʃere"), ("accumulo", 233, "aˈkːumulo"),
]
# DìPIn prints the other reading first (I slice, hatchet); this is the frequent word (I accept, affection, accepts).
SECOND_HEADWORD = [
    ("accetto", 231, "aˈtːʃɛtːo"), ("accetta", 231, "aˈtːʃɛtːa"), ("affetto", 239, "aˈfːɛtːo"),
]
UOSO = [
    ("affettuoso", 239, "afːetːuˈozo"), ("lussuosa", 618, "lusːuˈoza"), ("mostruosi", 675, "mostruˈozi"),
    ("virtuose", 966, "virtuˈoze"),
]
# DìPIn has no headword for these; the CLIPS lexicon gives the vowel or the stress.
CLIPS = [
    ("purtroppo", "purˈtrɔpːo"), ("dorme", "ˈdɔrme"), ("coinvolto", "kojɱˈvɔlto"),
    ("inguine", "ˈiŋɡwine"), ("inguini", "ˈiŋɡwini"), ("rispettuoso", "rispetːuˈozo"),
]
DOUBLE_F = [
    ("offerta", 699, "oˈfːɛrta"), ("effetto", 470, "eˈfːɛtːo"), ("offro", 700, "ˈɔfːro"), ("stoffa", 889, "ˈstɔfːa"),
]


@pytest.fixture(scope="module")
def italian():
    return G2P("it-IT")


@pytest.mark.parametrize(("word", "page", "ipa"), [*HEIGHT, *STRESS, *HIATUS, *PLURALS, *INFLECTED, *WORDS, *LETTER_A, *SECOND_HEADWORD, *UOSO, *DOUBLE_F])
def test_word(italian, word, page, ipa):
    assert italian.transcribe_word(word) == ipa, f"DìPIn p. {page}"


@pytest.mark.parametrize(("word", "ipa"), CLIPS)
def test_word_with_no_headword(italian, word, ipa):
    assert italian.transcribe_word(word) == ipa


@pytest.mark.parametrize(("word", "ipa"), [("tavolino", "tavoˈlino"), ("regalino", "reɡaˈlino")])
def test_a_diminutive_with_the_spelling_of_a_verb_plural(italian, word, ipa):
    """Tavolino, not *tàvolino*: DìPIn has no page for these words."""
    assert italian.transcribe_word(word) == ipa


@pytest.mark.parametrize("lect", ["toscana", "umbria", "marche", "roma"])
@pytest.mark.parametrize("letter", ["E", "O"])
def test_a_lect_keeps_the_close_words_of_the_parent(lect, letter):
    """The list of a lect replaces the list of it-IT, so a word is close there too, or DìPIn marks it open."""
    def words(code, rule):
        return {word for r in get(code).allophone_rules if r.id == rule for word in r.word or ()}

    close = f"IT_{letter}_CLOSE_HEADWORD"
    lost = words("it-IT", close) - words(f"it-IT-x-{lect}", close)
    assert lost <= words(f"it-IT-x-{lect}", f"IT_{letter}_OPEN_HEADWORD_REGIONAL")


@pytest.mark.parametrize(("lect", "word", "ipa"), [
    ("roma", "credito", "ˈkredito"), ("marche", "stelle", "ˈstelːe"), ("umbria", "lavorano", "laˈvorano"),
    ("marche", "svelto", "ˈzvelto"), ("toscana", "svelto", "ˈzvɛlto"), ("toscana", "coppia", "ˈkopːja"),
    ("roma", "coppia", "ˈkɔpːja"),
])
def test_a_lect_follows_the_mark_of_the_headword(lect, word, ipa):
    assert G2P(f"it-IT-x-{lect}").transcribe_word(word) == ipa
