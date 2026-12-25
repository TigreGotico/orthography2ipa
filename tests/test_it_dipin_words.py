"""it-IT words against the entries of DìPIn (Canepari 2026). The page is the page of the headword."""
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
