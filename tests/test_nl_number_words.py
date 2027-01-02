"""Dutch number words read as unit, en and ten. Sounds: INT, en.wiktionary and nl.wiktionary, as the rules cite. Stress: INT; ANS §1.6.5.5 gives both above 100, and nl.wiktionary stresses the last part of honderdacht."""
import pytest

from orthography2ipa import G2P

NETHERLANDS = {
    "eenentwintig": "ˈeinəntʋɪntəχ", "achtentwintig": "ˈɑχtəntʋɪntəχ", "zesentwintigste": "ˈzɛsəntʋɪntəχstə",
    "drieëndertig": "ˈdriəndɛɹtəχ", "zesenzestig": "ˈzɛsənsɛstəχ", "achtentachtig": "ˈɑχtəntɑχtəχ",
    "tweeëntachtig": "ˈtʋeiəntɑχtəχ", "negenennegentig": "ˈneiχənəneiχəntəχ", "honderdacht": "ˈɦɔndəɹtɑχt", "achtennegentigste": "ˈɑχtəneiχəntəχstə",
   
    "honderdelfde": "ˈɦɔndəɹtɛlvdə", "honderdderde": "ˈɦɔndəɹdɛɹdə", "zevenhonderd": "ˈzeivənɦɔndəɹt",
    "tweehonderddrieëntwintig": "ˈtʋeiɦɔndəɹdriəntʋɪntəχ", "achtennegentigduizend": "ˈɑχtəneiχəntəχdœyzənt",
}
BELGIUM = {"achtentwintig": "ˈɑxtəntwɪntəx", "zesenzestig": "ˈzɛsənsɛstəx", "negenentachtig": "ˈneːɣənəntɑxtəx"}


@pytest.mark.parametrize("word, ipa", NETHERLANDS.items())
def test_number_words_of_the_netherlands(word, ipa):
    assert G2P("nl-NL").transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", BELGIUM.items())
def test_number_words_of_belgium(word, ipa):
    assert G2P("nl-BE").transcribe_word(word) == ipa


# The linking n of achtenswaardig is silent in INT. Here the test is about the stress.
@pytest.mark.parametrize("word, ipa", {"prentachtig": "ˈprɛntɑχtəχ", "zestig": "ˈzɛstəχ", "achtenswaardig": "ɑχtənˈsʋaːɹdəχ", "studentachtig": "styˈdɛntɑχtəχ"}.items())
def test_a_word_that_only_looks_like_a_number_keeps_its_reading(word, ipa):
    assert G2P("nl-NL").transcribe_word(word) == ipa
