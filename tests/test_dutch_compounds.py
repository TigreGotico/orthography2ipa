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
