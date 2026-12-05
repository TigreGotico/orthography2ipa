"""A pretonic ⟨i⟩ before a stressed vowel is the glide [j] in pt-PT.

Mateus & d'Andrade 1998, §1.3: "/i/ and /u/ when unstressed and before a
vowel, have a reduced duration and intensity, and they can be perceived by the
speakers as belonging to the same syllable as the following vowel."

The first two tables are Infopédia (Porto Editora) pt-PT pronunciations,
quoted exactly. Infopédia writes ⟨r ə (ə) ɡ⟩ where the spec writes ⟨ɾ ɨ ɨ g⟩;
the fold maps the notation only. The rows of the gu/qu table come from the
dataset TigreGotico/infopedia-pt-ipa, a derived copy of Infopédia, at revision
e8f7acad51983577baa894b589ca564251aa0979. They are not folded: the seven rows
expect the spec's ⟨ɾ⟩ where the source prints ⟨r⟩ (guiar ˈɡjar, aguiar ɐˈɡjar);
everything else is as printed.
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


# Rows of TigreGotico/infopedia-pt-ipa at revision
# e8f7acad51983577baa894b589ca564251aa0979 (row ids in the ids). A stressed
# ⟨i⟩ after ⟨gu qu⟩ is a nucleus; an unstressed ⟨i⟩ before a vowel is a glide.
INFOPEDIA_GU_QU = [
    ("guia", "ˈɡiɐ", "row4566"),
    ("enguia", "ẽˈɡiɐ", "row9379"),
    ("guiar", "ˈɡjaɾ", "row25500"),
    ("aguiar", "ɐˈɡjaɾ", "row26529"),
    ("Aguiar", "ɐˈɡjaɾ", "row26529-capitalised"),
    ("quiabo", "ˈkjabu", "row68928"),
    ("quieto", "ˈkjɛtu", "row88387"),
]


@pytest.mark.parametrize("word,ipa", [r[:2] for r in INFOPEDIA_GU_QU], ids=[r[2] for r in INFOPEDIA_GU_QU])
def test_gu_qu_i_matches_infopedia_row(word, ipa):
    assert G2P("pt-PT").transcribe_word(word) == ipa


@pytest.mark.xfail(strict=True, reason="a postonic ⟨i⟩ before a vowel keeps the full vowel; "
                   "Infopédia row 20256 writes the glide ˈaɡjɐ")
def test_aguia_postonic_i_is_a_glide_in_infopedia_row20256():
    assert G2P("pt-PT").transcribe_word("águia") == "ˈaɡjɐ"
