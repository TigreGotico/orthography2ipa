"""Word readings of Belgian Dutch (nl-BE): INT phonemes with Belgian sounds, and the readings that a source gives for Belgium."""
import pytest

from orthography2ipa import G2P


@pytest.mark.parametrize("word, ipa", [
    # Hiligsmann & Rasier 2007: 170, the column «België»
    ("tram", "ˈtrɑm"), ("flat", "ˈflɑt"), ("handicap", "ˈɦɑndikɑp"), ("snack", "ˈsnɑk"), ("dossier", "dɔˈsiːr̥"),
    ("energie", "eːnɛrˈɣi"), ("controle", "kɔnˈtroːlə"), ("douche", "ˈduʃə"), ("expert", "ɛkˈspɛr̥t"),
    ("bijna", "bɛiˈnaː"), ("onderzoek", "ɔndərˈzuk"), ("stadhuis", "ˈstɑtɦœys"),
    # pp. 142-149, the stress marked (Belg.)
    ("tunnel", "tʏˈnɛl"), ("robot", "roːˈbɔt"), ("alcohol", "ɑlkoːˈɦɔl"), ("tabak", "ˈtaːbɑk"),
    # taaladvies.net, therapeut and politie
    ("therapeut", "teːraːˈpøːt"), ("politie", "poːˈlisi"),
])
def test_the_reading_of_belgium(word, ipa):
    assert G2P("nl-BE").transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    # INT (ipa-dict nl), with the Belgian sounds of Verhoeven 2005
    ("team", "ˈtim"), ("cake", "ˈkeːk"), ("weekend", "ˈwikɛnt"), ("computer", "kɔmˈpjutər̥"),
    ("journalist", "ʒurnaːˈlɪst"), ("manager", "ˈmɛnədʒər̥"), ("restaurant", "rɛstoːˈrɑnt"), ("baby", "ˈbeːbi"),
    ("show", "ˈʃoː"), ("plastic", "ˈplɛstɪk"),
    # a compound, and words that the rules read
    ("flatgebouw", "ˈflɑtɣəbɑu"), ("ladingcontrole", "ˈlaːdɪŋkɔntroːlə"), ("gevarenzone", "ɣəˈvaːrənzɔːnə"),
    ("huis", "ˈɦœys"), ("water", "ˈwaːtər̥"),
])
def test_a_loan_has_the_phonemes_of_int(word, ipa):
    assert G2P("nl-BE").transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("tram", "ˈtɾɑm"), ("team", "ˈtiːm"), ("restaurant", "ɾɛstoːˈɾɑnt"), ("computer", "kɔmˈpjuːtər̥"),
])
def test_antwerp_has_its_own_sounds_in_these_words(word, ipa):
    assert G2P("nl-BE-x-antwerp").transcribe_word(word) == ipa
