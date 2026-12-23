"""Common English words whose vowel or silent letter follows a spelling rule.

Each expected reading, without its stress mark, is the entry of a dictionary:
Britfone 3.0.1 for en-GB and CMUdict for en-US, in the symbols of the specs.
"""
import pytest

from orthography2ipa import G2P

EN_GB = [
    ("term", "tɜːm"), ("herd", "hɜːd"), ("mother", "mʌðə"), ("brothers", "bɹʌðəz"), ("camera", "kæməɹə"),  # ER
    ("word", "wɜːd"), ("work", "wɜːk"), ("worst", "wɜːst"), ("world", "wɜːld"),  # WOR
    ("heard", "hɜːd"), ("pearl", "pɜːl"), ("early", "ɜːli"), ("earth", "ɜːθ"), ("learn", "lɜːn"), ("heart", "hɑːt"),  # EAR
    ("head", "hɛd"), ("ready", "ɹɛdi"), ("weather", "wɛðə"), ("health", "hɛlθ"), ("great", "ɡɹeɪt"), ("break", "bɹeɪk"), ("steak", "steɪk"),  # EA
    ("guess", "ɡɛs"), ("guest", "ɡɛst"), ("guide", "ɡaɪd"), ("guilt", "ɡɪlt"), ("league", "liːɡ"),  # GUE
    ("true", "tɹuː"), ("rule", "ɹuːl"), ("june", "dʒuːn"), ("blue", "bluː"), ("clue", "kluː"), ("flew", "fluː"),  # U_AFTER_R_CL
    ("who", "huː"), ("whole", "həʊl"), ("whom", "huːm"),  # WHO
    ("listen", "lɪsən"), ("damn", "dæm"), ("column", "kɒləm"), ("bomb", "bɒm"), ("thumb", "θʌm"), ("tomb", "tuːm"), ("climb", "klaɪm"), ("comb", "kəʊm"),  # SILENT
    ("making", "meɪkɪŋ"), ("driving", "dɹaɪvɪŋ"), ("hoping", "həʊpɪŋ"), ("using", "juːzɪŋ"), ("ruling", "ɹuːlɪŋ"), ("baby", "beɪbi"), ("lady", "leɪdi"), ("holy", "həʊli"), ("paper", "peɪpə"), ("writer", "ɹaɪtə"), ("over", "əʊvə"),  # OPEN_SYLLABLE
    ("river", "ɹɪvə"), ("liver", "lɪvə"),  # RIVER
    ("table", "teɪbəl"), ("title", "taɪtəl"), ("bible", "baɪbəl"), ("simple", "sɪmpəl"), ("bottle", "bɒtəl"), ("couples", "kʌpəlz"), ("handled", "hændəld"),  # LE
    ("die", "daɪ"), ("tried", "tɹaɪd"), ("hey", "heɪ"), ("grey", "ɡɹeɪ"), ("babies", "beɪbiz"), ("stories", "stɔːɹiz"), ("monkey", "mʌŋki"),  # IE_EY
    ("house", "haʊs"), ("case", "keɪs"), ("base", "beɪs"), ("loose", "luːs"),  # S_STEMS
    ("door", "dɔː"), ("floor", "flɔː"),  # OOR
    ("money", "mʌni"), ("month", "mʌnθ"), ("front", "fɹʌnt"), ("coming", "kʌmɪŋ"), ("mother", "mʌðə"), ("cover", "kʌvə"),  # STRUT
    ("trying", "tɹaɪɪŋ"), ("flying", "flaɪɪŋ"), ("carrying", "kæɹiɪŋ"), ("studying", "stʌdiɪŋ"),  # YING
    ("story", "stɔːɹi"), ("boring", "bɔːɹɪŋ"), ("worry", "wʌɹi"),  # OR_Y
]
EN_US = [
    ("term", "tɝm"), ("herd", "hɝd"), ("mother", "mʌðɚ"), ("brothers", "bɹʌðɚz"),  # ER
    ("word", "wɝd"), ("work", "wɝk"), ("worst", "wɝst"), ("world", "wɝld"),  # WOR
    ("heard", "hɝd"), ("pearl", "pɝl"), ("early", "ɝli"), ("earth", "ɝθ"), ("learn", "lɝn"), ("heart", "hɑɹt"),  # EAR
    ("head", "hɛd"), ("ready", "ɹɛdi"), ("weather", "wɛðɚ"), ("health", "hɛlθ"), ("great", "ɡɹeɪt"), ("break", "bɹeɪk"), ("steak", "steɪk"),  # EA
    ("guess", "ɡɛs"), ("guest", "ɡɛst"), ("guide", "ɡaɪd"), ("guilt", "ɡɪlt"), ("league", "liɡ"),  # GUE
    ("true", "tɹu"), ("rule", "ɹul"), ("june", "dʒun"), ("blue", "blu"), ("clue", "klu"), ("flew", "flu"),  # U_AFTER_R_CL
    ("who", "hu"), ("whole", "hoʊl"), ("whom", "hum"),  # WHO
    ("listen", "lɪsən"), ("castle", "kæsəl"), ("damn", "dæm"), ("column", "kɑləm"), ("bomb", "bɑm"), ("thumb", "θʌm"), ("tomb", "tum"), ("climb", "klaɪm"), ("comb", "koʊm"),  # SILENT
    ("making", "meɪkɪŋ"), ("driving", "dɹaɪvɪŋ"), ("hoping", "hoʊpɪŋ"), ("using", "juzɪŋ"), ("ruling", "ɹulɪŋ"), ("baby", "beɪbi"), ("lady", "leɪdi"), ("holy", "hoʊli"), ("paper", "peɪpɚ"), ("writer", "ɹaɪtɚ"), ("over", "oʊvɚ"),  # OPEN_SYLLABLE
    ("river", "ɹɪvɚ"), ("liver", "lɪvɚ"),  # RIVER
    ("table", "teɪbəl"), ("title", "taɪtəl"), ("bible", "baɪbəl"), ("simple", "sɪmpəl"), ("bottle", "bɑtəl"), ("couples", "kʌpəlz"), ("handled", "hændəld"),  # LE
    ("die", "daɪ"), ("tried", "tɹaɪd"), ("skies", "skaɪz"), ("hey", "heɪ"), ("grey", "ɡɹeɪ"), ("babies", "beɪbiz"), ("stories", "stɔɹiz"), ("monkey", "mʌŋki"),  # IE_EY
    ("house", "haʊs"), ("case", "keɪs"), ("base", "beɪs"), ("loose", "lus"),  # S_STEMS
    ("door", "dɔɹ"), ("floor", "flɔɹ"),  # OOR
    ("money", "mʌni"), ("month", "mʌnθ"), ("front", "fɹʌnt"), ("coming", "kʌmɪŋ"), ("mother", "mʌðɚ"), ("cover", "kʌvɚ"),  # STRUT
    ("trying", "tɹaɪɪŋ"), ("flying", "flaɪɪŋ"), ("carrying", "kæɹiɪŋ"), ("studying", "stʌdiɪŋ"),  # YING
    ("story", "stɔɹi"), ("glory", "ɡlɔɹi"), ("boring", "bɔɹɪŋ"),  # OR_Y
]


def _t(code, word):
    return G2P(code).transcribe_word(word).replace("ˈ", "")


@pytest.mark.parametrize("word, ipa", EN_GB)
def test_en_gb(word, ipa):
    assert _t("en-GB", word) == ipa


@pytest.mark.parametrize("word, ipa", EN_US)
def test_en_us(word, ipa):
    assert _t("en-US", word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("bother", "bɒðə"), ("clover", "kləʊvə"), ("argue", "ɑːɡjuː"), ("please", "pliːz"),
    ("breathe", "bɹiːð"), ("clean", "kliːn"), ("having", "hævɪŋ"), ("body", "bɒdi"),
    ("sword", "sɔːd"), ("clear", "klɪə"),
])
def test_words_outside_a_rule_keep_their_reading(word, ipa):
    assert _t("en-GB", word) == ipa


@pytest.mark.parametrize("code, ipa", [
    ("en-CA", "ɜːɹθ mʌðəɹ hɑːɹt"), ("en-IE", "ɜːɹθ mʌðəɹ hɑːɹt"),
    ("en-GB-x-scotland", "ɜːɹθ mʌðəɹ hɑːɹt"), ("en-AU", "ɜːθ mʌðə hɑːt"),
])
def test_accents_keep_their_own_r(code, ipa):
    assert " ".join(_t(code, w) for w in ("earth", "mother", "heart")) == ipa
