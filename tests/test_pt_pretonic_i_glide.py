"""A pretonic ⟨i⟩ before a stressed vowel is the glide [j] in pt-PT.

Mateus & d'Andrade 1998, §1.3: "/i/ and /u/ when unstressed and before a
vowel, have a reduced duration and intensity, and they can be perceived by the
speakers as belonging to the same syllable as the following vowel."

The rows are Infopédia (Porto Editora) pt-PT pronunciations, quoted exactly.
Infopédia writes ⟨r ə (ə) ɡ⟩ where the spec writes ⟨ɾ ɨ ɨ g⟩; the fold maps
the notation only.
"""
import pytest

from orthography2ipa import G2P

INFOPEDIA_GLIDE = {
    "miúdo": "ˈmjudu",
    "viúva": "ˈvjuvɐ",
    "ciúme": "ˈsjum(ə)",
    "diurno": "ˈdjurnu",
    "amiúde": "ɐˈmjud(ə)",
    "viagem": "ˈvjaʒɐ̃j̃",
    "piora": "ˈpjɔrɐ",
    "ambiente": "ɐ̃ˈbjẽt(ə)",
    "historial": "iʃtuˈrjaɫ",
}

# An ⟨i⟩ after an obstruent and ⟨r l⟩, and a stressed ⟨í⟩ after a vowel,
# keep the full vowel.
INFOPEDIA_VOWEL = {
    "criar": "kriˈar",
    "cliente": "kliˈẽt(ə)",
    "saída": "sɐˈidɐ",
}


def fold(ipa):
    return ipa.replace("(ə)", "ɨ").replace("ə", "ɨ").replace("r", "ɾ").replace("ɡ", "g")


@pytest.mark.parametrize("word,ipa", sorted({**INFOPEDIA_GLIDE, **INFOPEDIA_VOWEL}.items()))
def test_pretonic_i_before_a_vowel_matches_infopedia(word, ipa):
    assert G2P("pt-PT").transcribe_word(word) == fold(ipa)
