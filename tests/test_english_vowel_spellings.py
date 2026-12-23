"""Common English words whose vowel or silent letter follows a spelling rule.

Each expected reading, without its stress mark, is the entry of a dictionary:
Britfone 3.0.1 for en-GB and CMUdict for en-US, in the symbols of the specs.
"""
import pytest

from orthography2ipa import G2P

EN_GB = [
    # ER
    ("term", "tɜːm"), ("herd", "hɜːd"), ("mother", "mʌðə"), ("brothers", "bɹʌðəz"),
    ("camera", "kæməɹə"),
    # WOR
    ("word", "wɜːd"), ("work", "wɜːk"), ("worst", "wɜːst"), ("world", "wɜːld"),
    # EAR
    ("heard", "hɜːd"), ("pearl", "pɜːl"), ("early", "ɜːli"), ("earth", "ɜːθ"), ("learn", "lɜːn"),
    ("heart", "hɑːt"),
    # EA
    ("head", "hɛd"), ("ready", "ɹɛdi"), ("weather", "wɛðə"), ("health", "hɛlθ"), ("great", "ɡɹeɪt"),
    ("break", "bɹeɪk"), ("steak", "steɪk"),
    # GUE
    ("guess", "ɡɛs"), ("guest", "ɡɛst"), ("guide", "ɡaɪd"), ("guilt", "ɡɪlt"), ("league", "liːɡ"),
    # U_AFTER_R_CL
    ("true", "tɹuː"), ("rule", "ɹuːl"), ("june", "dʒuːn"), ("blue", "bluː"), ("clue", "kluː"),
    ("flew", "fluː"),
    # WHO
    ("who", "huː"), ("whole", "həʊl"), ("whom", "huːm"),
    # SILENT
    ("listen", "lɪsən"), ("castle", "kɑːsəl"), ("damn", "dæm"), ("column", "kɒləm"),
    ("bomb", "bɒm"), ("thumb", "θʌm"), ("tomb", "tuːm"), ("climb", "klaɪm"), ("comb", "kəʊm"),
    # OPEN_SYLLABLE
    ("making", "meɪkɪŋ"), ("driving", "dɹaɪvɪŋ"), ("hoping", "həʊpɪŋ"), ("using", "juːzɪŋ"),
    ("ruling", "ɹuːlɪŋ"), ("baby", "beɪbi"), ("lady", "leɪdi"), ("holy", "həʊli"),
    ("paper", "peɪpə"), ("writer", "ɹaɪtə"), ("over", "əʊvə"),
    # RIVER
    ("river", "ɹɪvə"), ("liver", "lɪvə"),
    # LE
    ("table", "teɪbəl"), ("title", "taɪtəl"), ("bible", "baɪbəl"), ("simple", "sɪmpəl"),
    ("bottle", "bɒtəl"), ("couples", "kʌpəlz"), ("handled", "hændəld"),
    # IE_EY
    ("die", "daɪ"), ("tried", "tɹaɪd"), ("hey", "heɪ"), ("grey", "ɡɹeɪ"), ("babies", "beɪbiz"),
    ("stories", "stɔːɹiz"), ("monkey", "mʌŋki"),
    # S_STEMS
    ("house", "haʊs"), ("case", "keɪs"), ("base", "beɪs"), ("loose", "luːs"),
    # OOR
    ("door", "dɔː"), ("floor", "flɔː"),
    # STRUT
    ("money", "mʌni"), ("month", "mʌnθ"), ("front", "fɹʌnt"), ("coming", "kʌmɪŋ"),
    ("mother", "mʌðə"), ("cover", "kʌvə"),
    # YING
    ("trying", "tɹaɪɪŋ"), ("flying", "flaɪɪŋ"), ("carrying", "kæɹiɪŋ"), ("studying", "stʌdiɪŋ"),
    # OR_Y
    ("story", "stɔːɹi"), ("boring", "bɔːɹɪŋ"), ("worry", "wʌɹi"),
    # WAR
    ("war", "wɔː"), ("warm", "wɔːm"), ("quarter", "kwɔːtə"), ("toward", "təwɔːd"),
    # BATH
    ("ask", "ɑːsk"), ("last", "lɑːst"), ("past", "pɑːst"), ("after", "ɑːftə"), ("dance", "dɑːns"),
    ("half", "hɑːf"), ("class", "klɑːs"), ("father", "fɑːðə"), ("calm", "kɑːm"),
    # U_FOOT
    ("full", "fʊl"), ("pull", "pʊl"), ("push", "pʊʃ"), ("sugar", "ʃʊɡə"),
    # CLOSED_STEMS
    ("buy", "baɪ"), ("guy", "ɡaɪ"), ("busy", "bɪzi"), ("building", "bɪldɪŋ"), ("blood", "blʌd"),
    ("friend", "fɹɛnd"), ("friends", "fɹɛndz"), ("woman", "wʊmən"), ("son", "sʌn"), ("won", "wʌn"),
    ("truth", "tɹuːθ"),
    # OPEN_U
    ("music", "mjuːzɪk"), ("human", "hjuːmən"), ("student", "stjuːdənt"), ("future", "fjuːtʃə"),
    ("super", "suːpə"), ("study", "stʌdi"), ("punish", "pʌnɪʃ"), ("duty", "djuːti"),
    # G_N
    ("changed", "tʃeɪndʒd"), ("danger", "deɪndʒə"), ("stranger", "stɹeɪndʒə"), ("gets", "ɡɛts"),
    ("function", "fʌŋkʃən"), ("uncle", "ʌŋkəl"),
    # TION
    ("nation", "neɪʃən"), ("station", "steɪʃən"), ("information", "ɪnfəmeɪʃən"),
    ("motion", "məʊʃən"), ("solution", "səluːʃən"), ("national", "næʃənəl"),
    # OU
    ("touch", "tʌtʃ"), ("young", "jʌŋ"), ("couple", "kʌpəl"), ("trouble", "tɹʌbəl"),
    ("country", "kʌntɹi"), ("group", "ɡɹuːp"), ("soup", "suːp"),
    # DOUBLE_L
    ("called", "kɔːld"), ("killed", "kɪld"), ("pulled", "pʊld"),
    # ENDINGS
    ("pictures", "pɪktʃəz"), ("nations", "neɪʃənz"), ("functions", "fʌŋkʃənz"),
    ("questions", "kwɛstʃənz"), ("vision", "vɪʒən"), ("occasion", "əkeɪʒən"),
    ("confusion", "kənfjuːʒən"), ("tension", "tɛnʃən"), ("measures", "mɛʒəz"),
    # SILENT_P
    ("psalm", "sɑːm"),
]
EN_US = [
    # ER
    ("term", "tɝm"), ("herd", "hɝd"), ("mother", "mʌðɚ"), ("brothers", "bɹʌðɚz"),
    # WOR
    ("word", "wɝd"), ("work", "wɝk"), ("worst", "wɝst"), ("world", "wɝld"),
    # EAR
    ("heard", "hɝd"), ("pearl", "pɝl"), ("early", "ɝli"), ("earth", "ɝθ"), ("learn", "lɝn"),
    ("heart", "hɑɹt"),
    # EA
    ("head", "hɛd"), ("ready", "ɹɛdi"), ("weather", "wɛðɚ"), ("health", "hɛlθ"), ("great", "ɡɹeɪt"),
    ("break", "bɹeɪk"), ("steak", "steɪk"),
    # GUE
    ("guess", "ɡɛs"), ("guest", "ɡɛst"), ("guide", "ɡaɪd"), ("guilt", "ɡɪlt"), ("league", "liɡ"),
    # U_AFTER_R_CL
    ("true", "tɹu"), ("rule", "ɹul"), ("june", "dʒun"), ("blue", "blu"), ("clue", "klu"),
    ("flew", "flu"),
    # WHO
    ("who", "hu"), ("whole", "hoʊl"), ("whom", "hum"),
    # SILENT
    ("listen", "lɪsən"), ("castle", "kæsəl"), ("damn", "dæm"), ("column", "kɑləm"), ("bomb", "bɑm"),
    ("thumb", "θʌm"), ("tomb", "tum"), ("climb", "klaɪm"), ("comb", "koʊm"),
    # OPEN_SYLLABLE
    ("making", "meɪkɪŋ"), ("driving", "dɹaɪvɪŋ"), ("hoping", "hoʊpɪŋ"), ("using", "juzɪŋ"),
    ("ruling", "ɹulɪŋ"), ("baby", "beɪbi"), ("lady", "leɪdi"), ("holy", "hoʊli"),
    ("paper", "peɪpɚ"), ("writer", "ɹaɪtɚ"), ("over", "oʊvɚ"),
    # RIVER
    ("river", "ɹɪvɚ"), ("liver", "lɪvɚ"),
    # LE
    ("table", "teɪbəl"), ("title", "taɪtəl"), ("bible", "baɪbəl"), ("simple", "sɪmpəl"),
    ("bottle", "bɑtəl"), ("couples", "kʌpəlz"), ("handled", "hændəld"),
    # IE_EY
    ("die", "daɪ"), ("tried", "tɹaɪd"), ("skies", "skaɪz"), ("hey", "heɪ"), ("grey", "ɡɹeɪ"),
    ("babies", "beɪbiz"), ("stories", "stɔɹiz"), ("monkey", "mʌŋki"),
    # S_STEMS
    ("house", "haʊs"), ("case", "keɪs"), ("base", "beɪs"), ("loose", "lus"),
    # OOR
    ("door", "dɔɹ"), ("floor", "flɔɹ"),
    # STRUT
    ("money", "mʌni"), ("month", "mʌnθ"), ("front", "fɹʌnt"), ("coming", "kʌmɪŋ"),
    ("mother", "mʌðɚ"), ("cover", "kʌvɚ"),
    # YING
    ("trying", "tɹaɪɪŋ"), ("flying", "flaɪɪŋ"), ("carrying", "kæɹiɪŋ"), ("studying", "stʌdiɪŋ"),
    # OR_Y
    ("story", "stɔɹi"), ("glory", "ɡlɔɹi"), ("boring", "bɔɹɪŋ"),
    # WAR
    ("war", "wɔɹ"), ("warm", "wɔɹm"), ("quarter", "kwɔɹtɚ"), ("toward", "təwɔɹd"),
    # BATH
    ("ask", "æsk"), ("last", "læst"), ("past", "pæst"), ("after", "æftɚ"), ("dance", "dæns"),
    ("half", "hæf"), ("class", "klæs"), ("father", "fɑðɚ"), ("calm", "kɑm"),
    # U_FOOT
    ("full", "fʊl"), ("pull", "pʊl"), ("push", "pʊʃ"), ("sugar", "ʃʊɡɚ"),
    # CLOSED_STEMS
    ("buy", "baɪ"), ("guy", "ɡaɪ"), ("busy", "bɪzi"), ("building", "bɪldɪŋ"), ("blood", "blʌd"),
    ("friend", "fɹɛnd"), ("friends", "fɹɛndz"), ("woman", "wʊmən"), ("women", "wɪmən"),
    ("son", "sʌn"), ("won", "wʌn"), ("truth", "tɹuθ"),
    # OPEN_U
    ("music", "mjuzɪk"), ("human", "hjumən"), ("student", "studənt"), ("future", "fjutʃɚ"),
    ("super", "supɚ"), ("study", "stʌdi"), ("punish", "pʌnɪʃ"), ("duty", "duti"),
    # G_N
    ("changed", "tʃeɪndʒd"), ("danger", "deɪndʒɚ"), ("stranger", "stɹeɪndʒɚ"), ("gets", "ɡɛts"),
    ("function", "fʌŋkʃən"), ("uncle", "ʌŋkəl"),
    # TION
    ("nation", "neɪʃən"), ("station", "steɪʃən"), ("information", "ɪnfɚmeɪʃən"),
    ("motion", "moʊʃən"), ("solution", "səluʃən"), ("national", "næʃənəl"),
    # OU
    ("touch", "tʌtʃ"), ("young", "jʌŋ"), ("couple", "kʌpəl"), ("trouble", "tɹʌbəl"),
    ("country", "kʌntɹi"), ("group", "ɡɹup"), ("soup", "sup"),
    # DOUBLE_L
    ("called", "kɔld"), ("killed", "kɪld"), ("pulled", "pʊld"),
    # ENDINGS
    ("pictures", "pɪktʃɚz"), ("nations", "neɪʃənz"), ("functions", "fʌŋkʃənz"),
    ("questions", "kwɛstʃənz"), ("vision", "vɪʒən"), ("occasion", "əkeɪʒən"),
    ("confusion", "kənfjuʒən"), ("tension", "tɛnʃən"), ("measures", "mɛʒɚz"),
    # SILENT_P
    ("psalm", "sɑm"),
]


def _t(code, word):
    return G2P(code).transcribe_word(word).replace("ˈ", "").replace("ˌ", "")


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


@pytest.mark.parametrize("code, ipa", [
    ("en-GB", "ˈpɪktʃə ˈkwɛstʃənz ˈɑːskt ˈwɔː"), ("en-AU", "ˈpɪktʃə ˈkwɛstʃənz ˈɑːskt ˈwɔː"),
    ("en-ZA", "ˈpɪktʃə ˈkwɛstʃənz ˈɑːskt ˈwɔː"), ("en-CA", "ˈpɪktʃəɹ ˈkwɛstʃənz ˈæskt ˈwɔːɹ"),
    ("en-GB-x-scotland", "ˈpɪktʃəɹ ˈkwɛstʃənz ˈæskt ˈwɔːɹ"),
])
def test_every_accent_reads_the_palatal_endings_and_its_own_bath_vowel(code, ipa):
    assert " ".join(G2P(code).transcribe_word(w) for w in ("picture", "questions", "asked", "war")) == ipa
