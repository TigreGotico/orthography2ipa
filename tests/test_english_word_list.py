"""Common English words by spelling pattern, British and American.

The patterns are the rows of the spelling-to-sound tables that the rules of en-GB cite, and
the irregular words have their page of Jones 1919 in the notes of the spec.
"""
import pytest

from orthography2ipa import G2P

WORDS = [
    # open syllables
    ("major", "ˈmeɪdʒə", "ˈmeɪdʒɚ"), ("secret", "ˈsiːkɹɪt", "ˈsikɹət"),
    ("private", "ˈpɹaɪvət", "ˈpɹaɪvət"), ("moment", "ˈməʊmənt", "ˈmoʊmənt"),
    ("radio", "ˈɹeɪdiəʊ", "ˈɹeɪdioʊ"), ("medium", "ˈmiːdiəm", "ˈmidiəm"),
    # the mute e before a suffix and in a compound
    ("statement", "ˈsteɪtmənt", "ˈsteɪtmənt"), ("useless", "ˈjuːsləs", "ˈjusləs"),
    ("sometimes", "ˈsʌmtaɪmz", "ˈsʌmtaɪmz"), ("baseball", "ˈbeɪsbɔːl", "ˈbeɪsbɔl"),
    # inflections
    ("ordered", "ˈɔːdəd", "ˈɔɹdɚd"), ("appeared", "əˈpɪəd", "əˈpɪɹd"),
    ("noticed", "ˈnəʊtɪst", "ˈnoʊtɪst"), ("pleased", "ˈpliːzd", "ˈplizd"),
    ("released", "ɹɪˈliːst", "ɹɪˈlist"), ("boxes", "ˈbɒksɪz", "ˈbɑksɪz"),
    ("changes", "ˈtʃeɪndʒɪz", "ˈtʃeɪndʒɪz"), ("happened", "ˈhæpənd", "ˈhæpənd"),
    ("visited", "ˈvɪzɪtɪd", "ˈvɪzɪtɪd"), ("invited", "ɪnˈvaɪtɪd", "ɪnˈvaɪtɪd"),
    # [j] after t and d
    ("student", "ˈstjuːdənt", "ˈstudənt"), ("attitude", "ˈætɪtjuːd", "ˈætɪtud"),
    # r before a vowel
    ("curious", "ˈkjʊəɹiəs", "ˈkjʊɹiəs"), ("hurry", "ˈhʌɹi", "ˈhʌɹi"),
    ("scary", "ˈskɛəɹi", "ˈskɛɹi"), ("series", "ˈsɪəɹiːz", "ˈsɪɹiz"),
    ("virus", "ˈvaɪəɹəs", "ˈvaɪɹəs"), ("natural", "ˈnætʃəɹəl", "ˈnætʃəɹəl"),
    # unstressed vowels
    ("captain", "ˈkæptən", "ˈkæptən"), ("popular", "ˈpɒpjʊlə", "ˈpɑpjəlɚ"),
    ("respond", "ɹɪˈspɒnd", "ɹɪˈspɑnd"), ("surprise", "səˈpɹaɪz", "sɚˈpɹaɪz"),
    ("celebrate", "ˈsɛlɛbɹeɪt", "ˈsɛlɛbɹeɪt"), ("identify", "aɪˈdɛntɪfaɪ", "aɪˈdɛntɪfaɪ"),
    ("simply", "ˈsɪmpli", "ˈsɪmpli"), ("finally", "ˈfaɪnəli", "ˈfaɪnəli"),
    # consonant letters
    ("ghost", "ˈɡəʊst", "ˈɡoʊst"), ("folks", "ˈfəʊks", "ˈfoʊks"), ("islands", "ˈaɪləndz", "ˈaɪləndz"),
    ("darkness", "ˈdɑːknəs", "ˈdɑɹknəs"),
    ("author", "ˈɔːθə", "ˈɔθɚ"), ("mother", "ˈmʌðə", "ˈmʌðɚ"),
    # irregular words
    ("cough", "ˈkɒf", "ˈkɔf"), ("thorough", "ˈθʌɹə", "ˈθɝoʊ"), ("drought", "ˈdɹaʊt", "ˈdɹaʊt"),
    ("rhythm", "ˈɹɪðəm", "ˈɹɪðəm"), ("dough", "ˈdəʊ", "ˈdoʊ"), ("unknown", "ʌnˈnəʊn", "ʌnˈnoʊn"), ("severe", "sɪˈvɪə", "sɪˈvɪɹ"),
    ("café", "ˈkæfeɪ", "kæˈfeɪ"), ("darknet", "ˈdɑːknɛt", "ˈdɑɹknɛt"),
    ("people", "ˈpiːpəl", "ˈpipəl"), ("business", "ˈbɪznəs", "ˈbɪznəs"),
    ("water", "ˈwɔːtə", "ˈwɔtɚ"), ("director", "daɪˈɹɛktə", "dɚˈɛktɚ"),
    ("conversation", "kɒnvəˈseɪʃən", "kɑnvɚˈseɪʃən"), ("colonel", "ˈkɜːnəl", "ˈkɝnəl"),
    # the stem vowels stay before a suffix
    ("honourable", "ˈɒnəɹəbəl", "ˈɑnəɹəbəl"), ("colourful", "ˈkʌləfəl", "ˈkʌlɚfəl"),
    ("odours", "ˈəʊdəz", "ˈoʊdɚz"), ("resourceful", "ɹɪˈzɔːsfəl", "ɹɪˈsɔɹsfəl"),
    ("motivated", "ˈməʊtɪveɪtɪd", "ˈmoʊtɪveɪtɪd"), ("scheduled", "ˈʃɛdjuːld", "ˈskɛdʒuld"),
    # ⟨our⟩ with the vowel of nurse or strut
    ("encourage", "ɪnˈkʌɹɪdʒ", "ɪnˈkɝɪdʒ"), ("journeys", "ˈdʒɜːniz", "ˈdʒɝniz"),
    ("adjourn", "əˈdʒɜːn", "əˈdʒɝn"),
    # ⟨ed⟩ is the only vowel
    ("fled", "ˈflɛd", "ˈflɛd"), ("sped", "ˈspɛd", "ˈspɛd"),
    # American English writes no length mark
    ("blah", "ˈblɑː", "ˈblɑ"), ("nah", "ˈnɑː", "ˈnɑ"),
]


@pytest.mark.parametrize("word,british,american", WORDS)
def test_common_word(word, british, american):
    assert G2P("en-GB").transcribe_word(word) == british
    assert G2P("en-US").transcribe_word(word) == american
