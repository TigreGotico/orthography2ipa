"""Names, inflected forms and loanwords whose reading the Italian spelling does not give.

Each row holds the page of DìPIn (Canepari 2026) that prints the headword; the
expected reading is its first printed form in the notation of the spec.
"""
import pytest

from orthography2ipa import G2P


@pytest.fixture(scope="module")
def it():
    return G2P("it-IT")


@pytest.mark.parametrize("word, page, ipa", [
    ("alfonso", 250, "alˈfɔnso"), ("rodolfo", 815, "roˈdɔlfo"), ("guglielmo", 546, "ɡuʎˈʎɛlmo"),
    ("elisabetta", 473, "elizaˈbɛtːa"), ("corsica", 421, "ˈkɔrsika"), ("rachele", 789, "raˈkɛle"),
    ("dialetti", 450, "djaˈlɛtːi"), ("poliziotte", 760, "politˈtsjɔtːe"), ("slovene", 868, "zloˈvɛne"),
    ("neologici", 686, "neoˈlɔdʒitʃi"),
])
def test_open_vowel_of_a_name_and_of_an_inflected_form(it, word, page, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, page, ipa", [
    ("john", 583, "ˈdʒɔn"), ("michael", 655, "ˈmajkol"), ("washington", 971, "ˈwɔʃʃinton"),
    ("hollywood", 553, "ˈɔlːivud"), ("chicago", 389, "tʃiˈkaɡo"), ("jessica", 582, "ˈdʒɛsːika"),
    ("howard", 554, "ˈaward"), ("halloween", 547, "ˈalːowin"), ("camping", 353, "ˈkɛmpiŋɡ"),
    ("design", 447, "deˈzajn"), ("cottage", 424, "ˈkɔtːedʒ"), ("toilette", 919, "twaˈlɛt"),
    ("beige", 305, "ˈbɛʒ"), ("baguette", 293, "baˈɡɛt"), ("nietzsche", 690, "ˈnitʃe"),
    ("baudelaire", 302, "boˈdlɛr"), ("versailles", 959, "verˈsaj"), ("paella", 716, "paˈɛʎʎa"),
    ("igloo", 560, "iˈɡlu"),
])
def test_a_loanword_has_its_italian_reading(it, word, page, ipa):
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [("gia", "ˈdʒa"), ("cio", "ˈtʃo"), ("dei", "ˈdej"), ("sono", "ˈsono"), ("viola", "ˈvjɔla")])
def test_an_ordinary_word_keeps_its_reading(it, word, ipa):
    """⟨gia⟩ and ⟨cio⟩ are già and ciò with no accent, not the names of DìPIn."""
    assert it.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    # a compound or a plural of a headword of DìPIn: isocoria, editoria, aforia, tiroideo
    ("anisocoria", "anizokoˈria"), ("autoeditoria", "awtoeditoˈria"), ("aforie", "afoˈrie"), ("eutiroideo", "ewtirojˈdɛo"),
    ("vendon", "ˈvendon"),  # an apocope of vendono keeps the vowel of vendere
])
def test_a_derived_form_has_the_reading_of_its_headword(it, word, ipa):
    assert it.transcribe_word(word) == ipa
