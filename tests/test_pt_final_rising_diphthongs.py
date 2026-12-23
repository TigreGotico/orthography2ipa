"""Unstressed final vowel groups of European Portuguese are rising diphthongs.

Cunha & Cintra, Nova Gramática do Português Contemporâneo, p. 63: the final
unstressed -ia, -ie, -io, -oa, -ua, -ue, -uo are normally rising diphthongs.
"""
import pytest

from orthography2ipa import G2P

GLIDE = {
    "família": "fɐˈmiljɐ", "sério": "ˈsɛɾju", "vário": "ˈvaɾju",
    "glória": "ˈɡlɔɾjɐ", "notícias": "nuˈtisjɐʃ", "sítios": "ˈsitjuʃ",
    "série": "ˈsɛɾji", "superfícies": "supɨɾˈfisjiʃ",
    "mágoa": "ˈmaɡwɐ", "mágoas": "ˈmaɡwɐʃ", "tábua": "ˈtabwɐ",
    "assíduo": "ɐˈsidwu", "ténue": "ˈtɛnwɨ",
    "área": "ˈaɾjɐ", "vídeo": "ˈvidju", "óleos": "ˈɔljuʃ",
}
# a stressed high vowel, and a cluster with ⟨r l⟩, keep the vowel
VOWEL = {
    "tia": "ˈtiɐ", "rio": "ˈʁiu", "lua": "ˈluɐ", "magia": "mɐˈʒiɐ",
    "policia": "puliˈsiɐ", "pessoa": "pɨˈsoɐ", "demétrio": "dɨˈmɛtɾiu",
    "bíblia": "ˈbibliɐ",
}


@pytest.fixture(scope="module")
def engine():
    return G2P("pt-PT")


@pytest.mark.parametrize("word", [*GLIDE, *VOWEL])
def test_final_vowel_group(engine, word):
    assert engine.transcribe_word(word) == {**GLIDE, **VOWEL}[word]


@pytest.mark.parametrize("word, ipa", [
    ("violência", "viuˈlẽsjɐ"),
    ("influência", "ĩfluˈẽsjɐ"),
    ("fluência", "fluˈẽsjɐ"),
    ("coerência", "kuɨˈɾẽsjɐ"),
    ("boémia", "ˈbwɛmjɐ"),
    ("aéreo", "ɐˈɛɾju"),
    ("ciências", "ˈsjẽsjɐʃ"),
    ("experiências", "ejʃpɨˈɾjẽsjɐʃ"),
    ("violências", "viuˈlẽsjɐʃ"),
])
def test_the_final_glide_leaves_the_stress_on_the_accented_vowel(word, ipa):
    """The word also has a hiatus or a glide before the stress."""
    assert G2P("pt-PT").transcribe_word(word) == ipa
