"""Dutch ⟨ci⟩ and ⟨ti⟩ before a vowel, and ⟨iee⟩, without a lexicon."""
import pytest

from orthography2ipa import G2P

#: The bases are INT pronunciation data (ipa-dict nl) in the notation of the spec.
READINGS = {
    "sociaal": "souˈʃaːl",                # soː.ˈʃaːl
    "sociale": "souˈʃaːlə",
    "officieel": "ɔfiˈʃeil",              # ɔ.fiː.ˈʃeːl
    "officiële": "ɔfiˈʃeilə",
    "essentieel": "ɛsɛnˈʃeil",            # ɛ.sɛn.ˈʃeːl
    "initieel": "iniˈtʃeil",              # iː.niː.ˈtʃeːl
    "patiënt": "paːˈʃɛnt",                # pɑ.ˈʃɛnt
    "associatie": "ɑsouˈʃaːtsi",          # ɑ.soː.ˈʃaː.tsiː
    "gedifferentieerd": "χədɪfərɛnˈʃeᵊɹt",  # xə.dɪ.fə.rɛn.ˈʃeːrt
    "officiëler": "ɔfiˈʃeiləɹ",
    "spatiële": "spaːˈtʃeilə",
    # The vowel stays after ⟨s r⟩, and ⟨t⟩ after ⟨r⟩ is [ts].
    "bestiaal": "bəstiˈaːl",              # bɛs.tiː.ˈjaːl
    "partieel": "pɑɹtsiˈeil",             # pɑr.tsiː.ˈjeːl
    "martiaal": "mɑɹtsiˈaːl",             # mɑr.tsiː.ˈjaːl
    "sciëntologisten": "siəntoulouˈχɪstən",  # scientisme siː.jɛn.ˈtɪs.mə
    # ⟨iee⟩ is ⟨i⟩ and ⟨ee⟩ in one part of a word.
    "gelieerd": "χəliˈeᵊɹt",              # xə.liː.ˈjeːrt
    "gekopieerd": "χəkoupiˈeᵊɹt",
    "politie-escorte": "ˈpoulitiəskɔɹtə",
    "knieen": "ˈkniən",
}

#: Belgian Dutch has monophthongs (Verhoeven 2005) and no palatal: officieel /ˌɔ.fi.siˈeːl/ (English Wiktionary).
BELGIAN = {
    "officieel": "ɔfisiˈeːl",
    "officiële": "ɔfisiˈeːlə",
    "materiële": "maːteːriˈeːlə",
    "gekopieerd": "ɣəkoːpiˈeːr̥t",
}


@pytest.mark.parametrize("word", READINGS)
def test_reading(word):
    assert G2P("nl-NL").transcribe_word(word) == READINGS[word]


@pytest.mark.parametrize("word", BELGIAN)
def test_belgian_reading(word):
    assert G2P("nl-BE").transcribe_word(word) == BELGIAN[word]
