"""Common English words by spelling pattern, British and American.

The patterns are the rows of the spelling-to-sound tables that the rules of en-GB cite, and
the irregular words have their page of Jones 1919 in the notes of the spec.
"""
import pytest

from orthography2ipa import G2P

WORDS = [
    ("fled", "ˈflɛd", "ˈflɛd"),
    ("techniques", "tɛˈkniːks", "tɛˈkniks"),
    ("changes", "ˈtʃeɪndʒɪz", "ˈtʃeɪndʒɪz"),
    # open syllables
    ("radio", "ˈɹeɪdiəʊ", "ˈɹeɪdioʊ"), ("medium", "ˈmiːdiəm", "ˈmidiəm"),
    # the mute e before a suffix and in a compound
    ("statement", "ˈsteɪtmənt", "ˈsteɪtmənt"),
    ("sometimes", "ˈsʌmtaɪmz", "ˈsʌmtaɪmz"),
    # inflections
    ("ordered", "ˈɔːdəd", "ˈɔɹdɚd"),
    ("pleased", "ˈpliːzd", "ˈplizd"),
    ("boxes", "ˈbɒksɪz", "ˈbɑksɪz"),
    ("happened", "ˈhæpənd", "ˈhæpənd"),
    # [j] after t and d
    ("student", "ˈstjuːdənt", "ˈstudənt"),
    # r before a vowel
    ("curious", "ˈkjʊəɹiəs", "ˈkjʊɹiəs"), ("hurry", "ˈhʌɹi", "ˈhʌɹi"),
    # unstressed vowels
    ("captain", "ˈkæptən", "ˈkæptən"), ("popular", "ˈpɒpjʊlə", "ˈpɑpjəlɚ"),
    ("simply", "ˈsɪmpli", "ˈsɪmpli"),
    # consonant letters
    ("ghost", "ˈɡəʊst", "ˈɡoʊst"), ("folks", "ˈfəʊks", "ˈfoʊks"), ("islands", "ˈaɪləndz", "ˈaɪləndz"),
    ("darkness", "ˈdɑːknəs", "ˈdɑɹknəs"),
    ("mother", "ˈmʌðə", "ˈmʌðɚ"),
    # irregular words
    # the stem vowels stay before a suffix
    # ⟨our⟩ with the vowel of nurse or strut
    # ⟨ed⟩ is the only vowel
    # the stress on the second syllable, and the weak first vowel
    # the open-syllable value in stems
    ("weigh", "ˈweɪ", "ˈweɪ"), ("reign", "ˈɹeɪn", "ˈɹeɪn"),
    ("vague", "ˈveɪɡ", "ˈveɪɡ"), ("rogue", "ˈɹəʊɡ", "ˈɹoʊɡ"),
    # the full vowel of the second element of a compound
    ("broad", "ˈbɹɔːd", "ˈbɹɔd"),
    # [j] in an unstressed syllable
    ("annual", "ˈænjuəl", "ˈænjuəl"),
    # ⟨ng⟩ and ⟨n⟩ before a velar
    ("strongest", "ˈstɹɒŋɡəst", "ˈstɹɔŋɡəst"),
    # [s] between ⟨r⟩ and a vowel, and in stems
    ("university", "ˌjuːnɪˈvɜːsɪti", "ˌjunɪˈvɝsɪti"),
    ("jersey", "ˈdʒɜːzi", "ˈdʒɝzi"),
    # ⟨ci ti⟩ before a vowel
    ("specialist", "ˈspɛʃəlɪst", "ˈspɛʃəlɪst"), ("negotiate", "nɪˈɡəʊʃieɪt", "nɪˈɡoʊʃieɪt"),
    # the CLOTH words have the vowel of thought in American English
    ("wrong", "ˈɹɒŋ", "ˈɹɔŋ"), ("lost", "ˈlɒst", "ˈlɔst"), ("office", "ˈɒfɪs", "ˈɔfɪs"), ("dog", "ˈdɒɡ", "ˈdɔɡ"),
    ("possible", "ˈpɒsɪbəl", "ˈpɑsɪbəl"),
    # the mark counts no silent syllable, doubled consonant or ending as a syllable of its own
    ("adventure", "əˈdvɛntʃə", "əˈdvɛntʃɚ"),
    # derived forms keep the vowels of the stem
    ("badger", "ˈbædʒə", "ˈbædʒɚ"), ("questionable", "ˈkwɛstʃənəbəl", "ˈkwɛstʃənəbəl"),
    ("leagues", "ˈliːɡz", "ˈliɡz"), ("singles", "ˈsɪŋɡəlz", "ˈsɪŋɡəlz"),
    ("solves", "ˈsɒlvz", "ˈsɑlvz"),
    ("halves", "ˈhɑːvz", "ˈhævz"), ("calves", "ˈkɑːvz", "ˈkævz"),
    ("measurement", "ˈmɛʒəmənt", "ˈmɛʒɚmənt"),
    ("justifiable", "ˈdʒʌstɪfaɪəbəl", "ˈdʒʌstɪfaɪəbəl"),
    # Britfone and CMUdict
    # American English writes no length mark
]


@pytest.mark.parametrize("word,british,american", WORDS)
def test_common_word(word, british, american):
    assert G2P("en-GB").transcribe_word(word) == british
    assert G2P("en-US").transcribe_word(word) == american
