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
    ("celebrate", "ˈsɛləbɹeɪt", "ˈsɛləbɹeɪt"), ("identify", "aɪˈdɛntɪfaɪ", "aɪˈdɛntɪfaɪ"),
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
    # the stress on the second syllable, and the weak first vowel
    ("december", "dɪˈsɛmbə", "dɪˈsɛmbɚ"), ("alike", "əˈlaɪk", "əˈlaɪk"),
    # the open-syllable value in stems
    ("weigh", "ˈweɪ", "ˈweɪ"), ("reign", "ˈɹeɪn", "ˈɹeɪn"), ("cycle", "ˈsaɪkəl", "ˈsaɪkəl"),
    ("dynamic", "daɪˈnæmɪk", "daɪˈnæmɪk"), ("tidy", "ˈtaɪdi", "ˈtaɪdi"), ("ninth", "ˈnaɪnθ", "ˈnaɪnθ"),
    ("signing", "ˈsaɪnɪŋ", "ˈsaɪnɪŋ"), ("clothing", "ˈkləʊðɪŋ", "ˈkloʊðɪŋ"), ("tasty", "ˈteɪsti", "ˈteɪsti"),
    ("vague", "ˈveɪɡ", "ˈveɪɡ"), ("rogue", "ˈɹəʊɡ", "ˈɹoʊɡ"),
    ("reliable", "ɹɪˈlaɪəbəl", "ɹɪˈlaɪəbəl"),
    # the full vowel of the second element of a compound
    ("aircraft", "ˈɛəkɹɑːft", "ˈɛɹkɹæft"), ("password", "ˈpɑːswɜːd", "ˈpæswɝd"), ("workshop", "ˈwɜːkʃɒp", "ˈwɝkʃɑp"),
    ("feedback", "ˈfiːdbæk", "ˈfidbæk"), ("haircut", "ˈhɛəkʌt", "ˈhɛɹkʌt"), ("telescope", "ˈtɛlɪskəʊp", "ˈtɛlɪskoʊp"),
    ("likewise", "ˈlaɪkwaɪz", "ˈlaɪkwaɪz"), ("broad", "ˈbɹɔːd", "ˈbɹɔd"),
    # [j] in an unstressed syllable
    ("formula", "ˈfɔːmjʊlə", "ˈfɔɹmjələ"), ("annual", "ˈænjuəl", "ˈænjuəl"),
    # ⟨ng⟩ and ⟨n⟩ before a velar
    ("bingo", "ˈbɪŋɡəʊ", "ˈbɪŋɡoʊ"), ("strongest", "ˈstɹɒŋɡəst", "ˈstɹɔŋɡəst"),
    ("distinguished", "dɪˈstɪŋɡwɪʃt", "dɪˈstɪŋɡwɪʃt"), ("sync", "ˈsɪŋk", "ˈsɪŋk"),
    # [s] between ⟨r⟩ and a vowel, and in stems
    ("university", "ˌjuːnɪˈvɜːsɪti", "ˌjunɪˈvɝsɪti"), ("philosophy", "fɪˈlɒsəfi", "fɪˈlɑsəfi"),
    ("jersey", "ˈdʒɜːzi", "ˈdʒɝzi"),
    # ⟨ci ti⟩ before a vowel
    ("specialist", "ˈspɛʃəlɪst", "ˈspɛʃəlɪst"), ("negotiate", "nɪˈɡəʊʃieɪt", "nɪˈɡoʊʃieɪt"),
    # the CLOTH words have the vowel of thought in American English
    ("wrong", "ˈɹɒŋ", "ˈɹɔŋ"), ("lost", "ˈlɒst", "ˈlɔst"), ("office", "ˈɒfɪs", "ˈɔfɪs"), ("dog", "ˈdɒɡ", "ˈdɔɡ"),
    ("congress", "ˈkɒŋɡɹɛs", "ˈkɑŋɡɹəs"), ("possible", "ˈpɒsɪbəl", "ˈpɑsɪbəl"),
    # the mark counts no silent syllable, doubled consonant or ending as a syllable of its own
    ("require", "ɹɪˈkwaɪə", "ɹɪˈkwaɪəɹ"), ("acquire", "əˈkwaɪə", "əˈkwaɪəɹ"), ("admire", "ədˈmaɪə", "ədˈmaɪəɹ"),
    ("endure", "ɪnˈdjʊə", "ɪnˈdjʊɹ"), ("obscure", "əbˈskjʊə", "əbˈskjʊɹ"),
    ("effectively", "ɪˈfɛktɪvli", "ɪˈfɛktɪvli"), ("immediately", "ɪˈmiːdiətli", "ɪˈmidiətli"),
    ("excessively", "ɪkˈsɛsɪvli", "ɪkˈsɛsɪvli"), ("adventure", "əˈdvɛntʃə", "əˈdvɛntʃɚ"),
    ("conjecture", "kənˈdʒɛktʃə", "kənˈdʒɛktʃɚ"),
    # derived forms keep the vowels of the stem
    ("badger", "ˈbædʒə", "ˈbædʒɚ"), ("questionable", "ˈkwɛstʃənəbəl", "ˈkwɛstʃənəbəl"),
    ("techniques", "tɛˈkniːks", "tɛˈkniks"), ("leagues", "ˈliːɡz", "ˈliɡz"), ("singles", "ˈsɪŋɡəlz", "ˈsɪŋɡəlz"),
    ("solves", "ˈsɒlvz", "ˈsɑlvz"), ("bananas", "bəˈnɑːnəz", "bəˈnænəz"), ("photos", "ˈfəʊtəʊz", "ˈfoʊtoʊz"),
    ("halves", "ˈhɑːvz", "ˈhævz"), ("calves", "ˈkɑːvz", "ˈkævz"), ("wolves", "ˈwʊlvz", "ˈwʊlvz"),
    ("viruses", "ˈvaɪəɹəsɪz", "ˈvaɪɹəsɪz"), ("sponsored", "ˈspɒnsəd", "ˈspɑnsɚd"),
    ("measurement", "ˈmɛʒəmənt", "ˈmɛʒɚmənt"), ("barriers", "ˈbæɹiəz", "ˈbæɹiɚz"),
    ("justifiable", "ˈdʒʌstɪfaɪəbəl", "ˈdʒʌstɪfaɪəbəl"),
    # Britfone and CMUdict
    ("dichotomy", "daɪˈkɒtəmi", "daɪˈkɑtəmi"), ("phlegm", "ˈflɛm", "ˈflɛm"), ("hyphen", "ˈhaɪfən", "ˈhaɪfən"),
    ("onomatopoeia", "ɒnəmætəˈpiːə", "ɑnəmætəˈpiə"), ("stakeholders", "ˈsteɪkhəʊldəz", "ˈsteɪkhoʊldɚz"),
    ("loughborough", "ˈlʌfbɹə", "ˈlʌfbɹə"), ("bedfordshire", "ˈbɛdfədʃə", "ˈbɛdfɚdʃɚ"),
    # American English writes no length mark
    ("blah", "ˈblɑː", "ˈblɑ"), ("nah", "ˈnɑː", "ˈnɑ"),
]


@pytest.mark.parametrize("word,british,american", WORDS)
def test_common_word(word, british, american):
    assert G2P("en-GB").transcribe_word(word) == british
    assert G2P("en-US").transcribe_word(word) == american
