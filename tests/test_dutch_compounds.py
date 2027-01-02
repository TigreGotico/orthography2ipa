"""Dutch compounds: the readings are those of the INT pronunciation file."""
import pytest

from orthography2ipa import G2P


@pytest.fixture(scope="module")
def dutch():
    return G2P("nl-NL")


@pytest.mark.parametrize("word, expected", [
    ("minachtend", "ˈmɪnɑχtənt"),   # /ˈmɪn.ɑx.tənt/
    ("vetoog", "ˈvɛtouχ"),          # /ˈvɛt.oːx/
    ("toplicht", "ˈtɔplɪχt"),       # /ˈtɔp.lɪxt/
])
def test_a_syllable_ends_where_the_first_part_ends(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("uitkering", "ˈœytkərəŋ"), ("telefoondraad", "ˈtɛləfuəndrɑːt"),
])
def test_afrikaans_does_not_take_the_dutch_data(word, expected):
    assert G2P("af").transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("misschien", "mɪˈsχin"),              # /mɪ.ˈsxiːn/
    ("mispel", "ˈmɪspəl"),                 # /ˈmɪs.pəl/
    ("gelispel", "χəˈlɪspəl"),             # /xə.ˈlɪs.pəl/
    ("duizenden", "ˈdœyzəndən"),           # duizend /ˈdœy.zənt/
])
def test_a_word_that_only_looks_like_a_compound_keeps_its_reading(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    # ANS §1.6.5.1 names these compounds with the main stress on the last part
    ("rijksadvocaat", "rɛiksɑtfouˈkaːt"),
    ("staatsdrukkerij", "staːdzdrʏkəˈrɛi"),
])
def test_a_compound_that_the_grammar_stresses_on_the_last_part(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("kopers", "ˈkoupəɹs"),
    ("schrijvers", "ˈsχrɛivəɹs"),
    ("verkopers", "vəɹˈkoupəɹs"),
    ("werkgevers", "ˈʋɛɹkχeivəɹs"),
])
def test_a_plural_in_pers_or_vers_is_no_compound(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("gesproken", "χəˈsproukən"),
    ("verdwijn", "vəɹˈdʋɛin"),
    ("besproken", "bəˈsproukən"),
    ("bestanden", "bəˈstɑndən"),
    ("vermoorde", "vəɹˈmoᵊɹdə"),
    ("gevlucht", "χəˈvlʏχt"),
    ("gestoorde", "χəˈstoᵊɹdə"),
    ("verbroken", "vəɹˈbroukən"),
    ("bespreek", "bəˈspreik"),
    ("verzwegen", "vəɹˈzʋeiχən"),
    ("behoorde", "bəˈɦoᵊɹdə"),
    ("verwelkom", "vəɹˈʋɛlkɔm"),
    ("ervaart", "ɛɹˈvaːɹt"),
    ("gestrest", "χəˈstrɛst"),
    ("geschrevene", "χəˈsχreivənə"),
    ("benadruk", "bəˈnaːdrʏk"),
    ("ontslagen", "ɔntˈslaːχən"),
])
def test_a_word_with_an_unstressed_prefix_is_no_compound(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("reserveer", "reisəɹˈveᵊɹ"),
    ("serveer", "sɛɹˈveᵊɹ"),
    ("informeer", "ɪnfɔɹˈmeᵊɹ"),
    ("elkaars", "ɛlˈkaːɹs"),
    ("overtuig", "ouvəɹˈtœyχ"),
    ("onderhandel", "ɔndəɹˈɦɑndəl"),
    ("muskaat", "mʏsˈkaːt"),
    ("internet", "ˈɪntəɹnɛt"),
    ("boekdrukkerij", "buɡdrʏkəˈrɛi"),
])
def test_a_word_that_ends_by_chance_in_a_second_part_keeps_its_stress(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("oud-directeur", "ɑudiːrɛkˈtøᵊɹ"),
    ("oud-gevangene", "ɑutχəˈvɑŋənə"),
    ("oud-leerling", "ɑudˈleᵊɹlɪŋ"),
    ("assistent-directeur", "ɑsistɛndiːrɛkˈtøᵊɹ"),
])
def test_a_title_before_a_hyphen_leaves_the_stress_on_the_last_part(dutch, word, expected):
    """ANS §1.6.5.1, example 6: oud-directéur, oud-gevángene, oud-léérling."""
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("verzamelen", "vəɹˈzaːmələn"),   # /vər.ˈzaː.mə.lə/
    ("rommelen", "ˈrɔmələn"),         # /ˈrɔ.mə.lə/
    ("lispelen", "ˈlɪspələn"),        # /ˈlɪs.pə.lə/
])
def test_a_verb_in_elen_has_no_second_part(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("geologie", "χeioulouˈχi"),      # /xeː.joː.loː.ˈɣiː/
    ("geografie", "χeiouχraːˈfi"),    # /xeː.joː.ɣraː.ˈfiː/
    ("geopend", "χəˈoupənt"),         # the prefix ge-
    ("ganzeoog", "ˈχɑnzəouχ"),        # /ˈxɑn.zə.oːx/
])
def test_e_before_a_vowel_is_a_schwa_only_in_a_prefix_or_a_first_part(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, stressed", [
    # ANS §1.6.4.4, table 2, and INT for the infinitives.
    ("mishandel", "ɦɑndəl"),
])
def test_prefix_verbs_have_the_stress_on_the_stem(dutch, word, stressed):
    assert dutch.transcribe_word(word).endswith("ˈ" + stressed)


@pytest.mark.parametrize("word", ["herbouw", "misbruik", "omblazen"])
def test_nouns_and_separable_verbs_keep_the_first_part(dutch, word):
    """ANS §1.6.4.4, tables 3 and 5."""
    assert dutch.transcribe_word(word).startswith("ˈ")


@pytest.mark.parametrize("word, part", [
    ("omgesproken", "χəsp"), ("losgespeld", "χəsp"), ("koffiebestelling", "bəst"),
    ("ingewikkelder", "kəld"), ("achtduizender", "zənd"), ("haspeltje", "spəl"),
    ("kerkgebruik", "χəb"), ("hardwareaanbieder", "rəa"),
])
def test_a_schwa_is_not_a_second_part(dutch, word, part):
    assert part in dutch.transcribe_word(word)


@pytest.mark.parametrize("word, expected", [
    ("bosbesjes", "ˈbɔzbɛʃəs"),
    ("bioptie", "biˈɔpsi"),
])
def test_second_parts_and_simple_words(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("code, word, ipa", [
    # INT ˈheː.rə.ɛŋ.kəl.spɛl, ˈhoː.təl.də.boː.təl, ˈroː.zə.ɣə.raː.niː.jʉm; Flemish has the same compound rules
    ("nl-BE", "herenenkelspel", "ˈɦeːrənɛŋkəlspɛl"), ("nl-BE", "hoteldebotel", "ˈɦoːtəldəboːtəl"),
    ("nl-BE", "haspeltje", "ˈɦɑspəltjə"),
    ("nl-BE-x-antwerp", "herenenkelspel", "ˈɦeːɾənɛŋkəlspɛl"), ("nl-BE-x-antwerp", "hoteldebotel", "ˈɦoːtəldəboːtəl"),
    ("nl-BE-x-antwerp", "haspeltje", "ˈɦɑspəltjə"),
])
def test_the_words_of_the_compound_repair_are_right_in_flemish(code, word, ipa):
    assert G2P(code).transcribe_word(word) == ipa
