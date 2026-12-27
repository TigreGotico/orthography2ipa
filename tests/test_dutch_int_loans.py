"""Words whose reading or stress the Dutch spelling does not give.

Every expected reading is the INT pronunciation data (ipa-dict, data/nl.txt),
in the notation of the spec. The comment of a group quotes the INT line.
"""
import pytest

from orthography2ipa import G2P


@pytest.fixture(scope="module")
def nl():
    return G2P("nl-NL")


@pytest.mark.parametrize("word,ipa", [
    # boulevard buː.lə.ˈvaːr, limousine liː.muː.ˈsiː.nə, souvenir suː.və.ˈniːr: ⟨ou⟩ [u]
    ("boulevard", "buləˈvaːɹ"), ("limousine", "limuˈsinə"), ("souvenir", "suvəˈniːɹ"),
    # compromis kɔm.proː.ˈmiː, depot deː.ˈpoː: silent last consonant
    ("compromis", "kɔmprouˈmi"), ("depot", "deiˈpou"),
    # scooter ˈskuː.tər, timer ˈtɑj.mər, snack ˈsnɛk: English loans
    ("scooter", "ˈskutəɹ"), ("timer", "ˈtɑjməɹ"), ("snack", "ˈsnɛk"),
    # selectie sə.ˈlɛk.siː, cement sə.ˈmɛnt: [ə] before the stress
    ("selectie", "səˈlɛksi"), ("cement", "səˈmɛnt"),
    # knoflook ˈknɔf.loːk, volop ˈvɔl.ɔp, omarmen ɔm.ˈɑr.mə, wethouder ˈʋɛt.hɑu.dər: a compound or a prefix
    ("knoflook", "ˈknɔflouk"), ("volop", "ˈvɔlɔp"), ("omarmen", "ɔˈmɑɹmən"), ("wethouder", "ˈʋɛtɦɑudəɹ"),
])
def test_loans_and_opaque_words(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    # talud taː.ˈlyːt, omlijsting ɔm.ˈlɛi.stɪŋ, voorzeker voːr.ˈzeː.kər
    ("omlijsting", "ɔmˈlɛistɪŋ"), ("voorzeker", "voᵊɹˈzeikəɹ"),
    ("openen", "ˈoupənən"), ("opener", "ˈoupənəɹ"),
])
def test_stress_of_int(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    # afzwaaien ˈɑf.sʋaː.jə, melkzwam ˈmɛlk.sʋɑm: ANS §1.3.2, a fricative is voiceless after a voiceless obstruent
    ("afzwaaien", "ˈɑfsʋaːjən"), ("melkzwam", "ˈmɛlksʋɑm"),
    # the ⟨z⟩ stays voiced after a vowel, a sonorant and at the start of a word
    ("gezwel", "χəˈzʋɛl"), ("inzwachtelen", "ˈɪnzʋɑχtələn"), ("zwart", "ˈzʋɑɹt"),
    # hoofdrol ˈhoːvd.rɔl, hoofdweg ˈhoːvd.ʋɛx; hoofdkantoor keeps [ft]
    ("hoofdrol", "ˈɦouvdrɔl"), ("hoofdweg", "ˈɦouvdʋɛχ"), ("hoofdkantoor", "ˈɦouftkɑntoᵊɹ"),
])
def test_voice_in_obstruent_clusters(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


@pytest.mark.parametrize("word", ["kennis", "monnik", "crisis", "basisschool", "tennis"])
def test_is_and_ik_keep_the_full_vowel(nl, word):
    """ANS §1.5.1.2, table 4 gives kermis, kennis and monnik with [ɪ]."""
    assert "ɪ" in nl.transcribe_word(word)


@pytest.mark.parametrize("word,ipa", [
    # schiettent ˈsxiː.tɛnt, politieserie poː.ˈliː.tsiː.seː.riː, elegie eː.leː.ˈɣiː, ertegenover ɛr.teː.ɣə.ˈoː.vər
    ("schiettent", "ˈsχitɛnt"), ("politieserie", "pouˈlitsiseᵊri"), ("elegie", "eileiˈχi"), ("ertegenover", "ɛɹteiχəˈnouvəɹ"),
    # ongekleed ɔŋ.ɣə.ˈkleːt, bonnefooi bɔ.nə.ˈfoːj, octrooi ɔk.ˈtroːj
    ("ongekleed", "ɔŋχəˈkleit"), ("bonnefooi", "bɔnəˈfoːi"), ("octrooi", "ɔkˈtroːi"),
])
def test_the_stress_of_int_comes_with_its_vowels(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


def test_belgian_dutch_keeps_the_vowels_of_such_a_word():
    assert G2P("nl-BE").transcribe_word("blasfemie") == "blɑsˈfeːmi"


@pytest.mark.parametrize("word,ipa", [
    ("oren", "ˈoᵊrən"),  # the plural of oor ˈoːr, not of ore ˈøː.rə
    ("pantsers", "ˈpɑntsəɹs"),  # pantser ˈpɑnt.sər
    ("hoofdredactie", "ˈɦouftrədɑksi"),  # ˈhoːft.rə.dɑk.siː
])
def test_plurals_and_ft_words(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa
