"""it-IT words against the entries of DìPIn (Canepari 2026). The page is the page of the headword."""
import re

import pytest

from orthography2ipa import G2P

WORDS = [
    ("deciso", 442, "deˈtʃizo"),
    ("preciso", 770, "preˈtʃizo"),
    ("ucciso", 939, "uˈtːʃizo"),
    ("verosimile", 958, "veroˈsimile"),
    # the vowel of ⟨ci gi sci gli⟩ counts for the consonant after it
    ("cigno", 395, "ˈtʃiɲɲo"), ("ciglio", 395, "ˈtʃiʎʎo"), ("giglio", 528, "ˈdʒiʎʎo"),
    ("amicizia", 256, "amiˈtʃittsja"), ("esercizio", 484, "ezerˈtʃittsjo"),
    # voiced ⟨z⟩
    # voiceless ⟨s⟩ between vowels
    ("risiede", 811, "riˈsjɛde"),
    # stress
    # vowel height
    ("poi", 758, "ˈpɔj"), ("colonia", 407, "koˈlɔnja"),
    # loans
]


@pytest.mark.parametrize("word,page,ipa", WORDS)
def test_headword(word, page, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    ("stronzo", "ˈstrontso"), ("ragazzino", "raɡaˈtːsino"), ("arroganza", "arːoˈɡantsa"),
    ("risorgimento", "rizordʒiˈmento"), ("spargisale", "spardʒiˈsale"),
    ("reggiseno", "redːʒiˈseno"), ("negromante", "neɡroˈmante"), ("arcisicuro", "artʃisiˈkuro"),
])
def test_contrast_word_keeps_its_consonant(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    ("uccisione", "utːʃiˈzjone"),
    ("cigni", "ˈtʃiɲɲi"), ("farcisci", "farˈtʃiʃʃi"),
])
def test_form_keeps_the_consonant_of_its_headword(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,page", [("chiromanzia", 391), ("negromanzia", 685), ("piromanzia", 752)])
def test_manzia_has_voiceless_z(word, page):
    ipa = G2P("it-IT").transcribe_word(word)
    assert "ts" in ipa and "dz" not in ipa


# the page and the position of the stressed nucleus from the end, as the headword prints them
ENDINGS = [
    ("buzzico", 340, 3),
    ("fulgido", 510, 3),
    ("acerrimo", 233, 3),
    ("acefalo", 233, 3),
    ("encefalo", 475, 3),
    ("molteplice", 664, 3),
    ("periptero", 739, 3),
    ("settemplice", 857, 3),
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
    ("pudichi", 781, "puˈdiki"), ("perfora", 738, "perˈfora"),
    ("svolazzare", 897, "zvolaˈtːsare"), ("indolenzimento", 566, "indolentsiˈmento"), ("garzía", 518, "ɡarˈtsia"),
    ("vestfalia", 960, "vestˈfalja"), ("westfalia", 974, "vestˈfalja"), ("microcefalia", 656, "mikrotʃefaˈlia"),
    ("tesprozia", 913, "teˈsprottsja"),
    ("cereseto", 383, "tʃereˈzeto"),
])
def test_ending_or_stem_does_not_reach_another_word(word, page, ipa):
    assert re.sub("[eɛ]", "e", G2P("it-IT").transcribe_word(word)) == re.sub("[eɛ]", "e", ipa)


@pytest.mark.parametrize("lect", ["marche", "roma", "toscana", "umbria"])
def test_central_lects_keep_a_voiceless_s_after_ci(lect):
    g = G2P(f"it-IT-x-{lect}")
    assert [g.transcribe_word(w) for w in ("deciso", "precisione")] == ["deˈtʃiso", "pretʃiˈsjone"]


@pytest.mark.parametrize("lect, word, page, ipa", [
    ("marche", "pranzo", 769, "ˈprantso"), ("roma", "pranzo", 769, "ˈprantso"), ("umbria", "pranzo", 769, "ˈprantso"),
    ("toscana", "menzogna", 650, "menˈtsoɲɲa"),
    ("toscana", "sbronzo", 838, "ˈzbrontso"), ("umbria", "razzi", 797, "ˈratːsi"), ("marche", "ruzzo", 823, "ˈrutːso"),
    ("toscana", "azzecco", 289, "aˈtːsekːo"), ("toscana", "ginepro", 529, "dʒiˈnepro"), ("marche", "ginepro", 529, "dʒiˈnepro"),
    ("toscana", "lebbra", 599, "ˈlebːra"), ("marche", "gotta", 538, "ˈɡotːa"),
    ("umbria", "tagliere", 900, "taʎˈʎere"), ("roma", "seggio", 850, "ˈsedːʒo"), ("umbria", "cordoglio", 418, "korˈdoʎʎo"),
])
def test_region_has_its_first_mark(lect, word, page, ipa):
    """DìPIn prints regional marks after the headword: t (Toscana), u (Umbria), m (Marche), r (Roma)."""
    assert G2P(f"it-IT-x-{lect}").transcribe(word) == ipa


@pytest.mark.parametrize("lect, word, ipa", [
    ("toscana", "inzuppare", "intsuˈpːare"),
    *((lect, word, ipa) for lect in ("marche", "roma", "umbria")
      for word, ipa in (("pranzi", "ˈprantsi"), )),
    ("toscana", "marzapani", "martsaˈpani"), ("toscana", "sbronzarsi", "zbronˈtsarsi"),
    ("toscana", "prozii", "protˈtsii"),
    ("umbria", "penzolare", "pentsoˈlare"),
    *((lect, word, ipa) for lect in ("marche", "roma")
      for word, ipa in (("bazza", "ˈbatːsa"), ("bazze", "ˈbatːse"), )),
])
def test_regional_form_keeps_the_consonant_of_its_headword(lect, word, ipa):
    assert G2P(f"it-IT-x-{lect}").transcribe(word) == ipa


@pytest.mark.parametrize("word,page,ipa", [
    ("udine", 939, "ˈudine"),
    ("roma", 816, "ˈroma"),
    ("zeus", 986, "ˈdzɛws"),
])
def test_name_learned_noun_or_loan(word, page, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    ("sicari", "siˈkari"), ("sciamano", "ʃaˈmano"), ("sciamani", "ʃaˈmani"), ("legnano", "leɲˈɲano"), ("arrotino", "arːoˈtino"), ("provvide", "proˈvvide"),
    ("montale", "monˈtale"), ("murano", "muˈrano"), ("graziano", "ɡratˈtsjano"), ("parodi", "paˈrɔdi"),
    ("cassano", "kaˈsːano"), ("conversano", "koɱverˈsano"), ("orino", "oˈrino"),
    ("spezzino", "speˈtːsino"), ("prestino", "preˈstino"), ("concita", "konʲˈtʃita"),
])
def test_common_noun_keeps_its_reading_beside_a_name_or_a_verb_form(word, ipa):
    """DìPIn has the surname Sicari and the verb forms sciamano and legnano with another stress."""
    assert G2P("it-IT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    ("aerobiche", "aeˈrɔbike"),
    ("cubiche", "ˈkubike"), ("giambiche", "ˈdʒambike"), ("rubriche", "ruˈbrike"),
])
def test_forms_of_an_adjective_in_bico(word, ipa):
    assert G2P("it-IT").transcribe_word(word) == ipa
