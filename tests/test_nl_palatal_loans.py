"""Dutch ⟨ci⟩ and ⟨ti⟩ before a vowel, and ⟨iee⟩, in nl-NL without a lexicon."""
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
    # The vowel stays after ⟨s r⟩.
    "bestiaal": "bəstiˈaːl",              # bɛs.tiː.ˈjaːl
    "partieel": "pɑɹtiˈeil",              # pɑr.tsiː.ˈjeːl
    # ⟨iee⟩ is ⟨i⟩ and ⟨ee⟩.
    "gelieerd": "χəliˈeᵊɹt",              # xə.liː.ˈjeːrt
    "gekopieerd": "χəkoupiˈeᵊɹt",
}


@pytest.mark.parametrize("word", READINGS)
def test_reading(word):
    assert G2P("nl-NL").transcribe_word(word) == READINGS[word]
