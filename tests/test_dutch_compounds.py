"""Dutch compounds: the readings are those of the INT pronunciation file."""
import pytest

from orthography2ipa import G2P


@pytest.fixture(scope="module")
def dutch():
    return G2P("nl-NL")


@pytest.mark.parametrize("word, expected", [
    ("uitkering", "ˈœytkeᵊrɪŋ"),    # /ˈœyt.keː.rɪŋ/
    ("meehelpen", "ˈmeiɦɛlpən"),    # /ˈmeː.hɛl.pə/
    ("slotvers", "ˈslɔtfɛɹs"),      # /ˈslɔt.fɛrs/
])
def test_the_first_vowel_of_the_second_part_keeps_its_value(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("telefoondraad", "teiləˈfoundraːt"),   # /teː.lə.ˈfoːn.draːt/
    ("fabrieksmuur", "faːˈbriksmyːɹ"),      # /fɑ.ˈbriːks.myːr/
])
def test_the_stress_of_a_compound_is_the_stress_of_its_first_part(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("inruilpremie", "ˈɪnrœylpreimi"),     # /ˈɪn.rœyl.preː.miː/
    ("handelsagent", "ˈɦɑndəlsaːχɛnt"),    # /ˈhɑn.dəls.aː.ɣɛnt/
    ("levenskwestie", "ˈleivənskʋɛsti"),   # /ˈleː.vəs.kʋɛs.tiː/
    ("bondsrepubliek", "ˈbɔntsreipyblik"),  # /ˈbɔnts.reː.py.bliːk/
])
def test_the_second_part_keeps_the_vowels_that_it_has_as_a_word(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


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
    ("misoffer", "ˈmɪsɔfəɹ"),              # /ˈmɪs.ɔ.fər/
    ("mispel", "ˈmɪspəl"),                 # /ˈmɪs.pəl/
    ("gelispel", "χəˈlɪspəl"),             # /xə.ˈlɪs.pəl/
    ("stoethaspel", "ˈstutɦɑspəl"),        # /ˈstut.hɑs.pəl/
    ("duizenden", "ˈdœyzəndən"),           # duizend /ˈdœy.zənt/
    ("basisstrategie", "ˈbaːzɪstraːteiχi"),
])
def test_a_word_that_only_looks_like_a_compound_keeps_its_reading(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    # ANS §1.6.5.1 names these compounds with the main stress on the last part
    ("boerendochter", "burənˈdɔχtəɹ"),
    ("rijksadvocaat", "rɛiksɑtfouˈkaːt"),
    ("rijksmuseum", "rɛiksmyˈseiʏm"),
    ("staatsdrukkerij", "staːdzdrʏkəˈrɛi"),
])
def test_a_compound_that_the_grammar_stresses_on_the_last_part(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("jubileum", "jybiˈleiʏm"),            # /jyː.biː.ˈleː.jʉm/
    ("petroleum", "peiˈtrouleiʏm"),        # /peː.ˈtroː.leː.jʉm/
    ("oorlogsmuseum", "ˈoᵊɹlɔχsmyseiʏm"),  # /ˈoːr.lɔxs.myː.seː.jʉm/
])
def test_the_ending_eum_is_two_syllables(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("kopers", "ˈkoupəɹs"),
    ("schrijvers", "ˈsχrɛivəɹs"),
    ("verkopers", "vəɹˈkoupəɹs"),
    ("revolvers", "reiˈvɔlvəɹs"),
    ("werkgevers", "ˈʋɛɹkχeivəɹs"),
    ("drukpers", "ˈdrʏkpɛɹs"),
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
    ("sigaren", "siˈχaːrən"),
    ("elkaars", "ɛlˈkaːɹs"),
    ("overtuig", "ouvəɹˈtœyχ"),
    ("onderhandel", "ɔndəɹˈɦɑndəl"),
    ("percelen", "pɛɹˈseilən"),
    ("muskaat", "mʏsˈkaːt"),
    ("internet", "ˈɪntəɹnɛt"),
    ("recursief", "reikʏɹˈsif"),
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
    ("zaktelefoontje", "ˈzɑkteiləfountjə"),
    ("onderzoeksresultaatje", "ˈɔndəɹzuksreisʏltaːtjə"),
])
def test_an_inflected_compound_keeps_the_vowels_of_its_second_part(dutch, word, expected):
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
    ("stereo", "ˈsteᵊreiou"),         # /ˈsteː.reː.joː/
    ("ganzeoog", "ˈχɑnzəouχ"),        # /ˈxɑn.zə.oːx/
])
def test_e_before_a_vowel_is_a_schwa_only_in_a_prefix_or_a_first_part(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, stressed", [
    # ANS §1.6.4.4, table 2, and INT for the infinitives.
    ("herkend", "kɛnt"), ("hersteld", "stɛlt"), ("misbruikt", "brœykt"), ("omringd", "rɪŋt"),
    ("ondertekend", "teikənt"), ("overhandigd", "ɦɑndəχt"), ("weerspiegelt", "spiχəlt"),
    ("mishandel", "ɦɑndəl"), ("erken", "kɛn"),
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
    ("bosbes", "ˈbɔzbɛs"), ("bosbesjes", "ˈbɔzbɛʃəs"), ("omgespen", "ˈɔmχɛspən"),
    ("schatkelder", "ˈsχɑtkɛldəɹ"), ("kantoorgebouwen", "kɑnˈtoᵊɹχəbɑuən"),
    ("kompassen", "kɔmˈpɑsən"), ("stadhuisje", "stɑtˈɦœyʃə"), ("bioptie", "biˈɔpsi"),
])
def test_second_parts_and_simple_words(dutch, word, expected):
    assert dutch.transcribe_word(word) == expected


@pytest.mark.parametrize("word, ipa", [
    # INT: overgroeien oː.vər.ˈɣruː.jə, volgroeien vɔl.ˈɣruː.jə, omvergooien ɔm.ˈvɛr.ɣoː.jə
    ("overgroei", "ouvəɹˈχrui"), ("overgroeid", "ouvəɹˈχruit"), ("overgroeide", "ouvəɹˈχruidə"),
    ("volgroeit", "vɔlˈχruit"), ("omvergooit", "ɔmˈvɛɹχoːit"), ("omvergooide", "ɔmˈvɛɹχoːidə"),
    ("omverwaait", "ɔmˈvɛɹʋaːit"), ("dooreengooit", "doᵊˈreiŋχoːit"),
])
def test_a_stem_in_oei_ooi_or_aai_counts_as_one_syllable(dutch, word, ipa):
    assert dutch.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("gospel", "ˈɡɔspəl"), ("gospelkoor", "ˈɡɔspəlkoᵊɹ"), ("gospelgroep", "ˈɡɔspəlχrup"),
    ("gospelachtige", "ˈɡɔspəlɑχtəχə"),
])
def test_the_gospel_family_has_the_plosive_of_the_loan(dutch, word, ipa):
    assert dutch.transcribe_word(word) == ipa


@pytest.mark.parametrize("code, word, ipa", [
    # INT ˈheː.rə.ɛŋ.kəl.spɛl, ˈhoː.təl.də.boː.təl, ˈroː.zə.ɣə.raː.niː.jʉm; Flemish has the same compound rules
    ("nl-BE", "herenenkelspel", "ˈɦeːrənɛŋkəlspɛl"), ("nl-BE", "hoteldebotel", "ˈɦoːtəldəboːtəl"),
    ("nl-BE", "rozegeranium", "ˈroːzəɣəraːniʏm"), ("nl-BE", "haspeltje", "ˈɦɑspəltjə"),
    ("nl-BE", "verkooplokaal", "vər̥ˈkoːploːkaːl"), ("nl-BE", "dooreengooien", "doːˈreːŋɣoːjən"),
    ("nl-BE-x-antwerp", "herenenkelspel", "ˈɦeːɾənɛŋkəlspɛl"), ("nl-BE-x-antwerp", "hoteldebotel", "ˈɦoːtəldəboːtəl"),
    ("nl-BE-x-antwerp", "rozegeranium", "ˈɾoːzəɣəɾaːniʏm"), ("nl-BE-x-antwerp", "haspeltje", "ˈɦɑspəltjə"),
])
def test_the_words_of_the_compound_repair_are_right_in_flemish(code, word, ipa):
    assert G2P(code).transcribe_word(word) == ipa
