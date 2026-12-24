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
    "próprio": "ˈpɾɔpɾju", "demétrio": "dɨˈmɛtɾju", "bíblia": "ˈbibljɐ",
    "núcleo": "ˈnuklju", "cítreo": "ˈsitɾju", "indústrias": "ĩˈduʃtɾjɐʃ",
    "área": "ˈaɾjɐ", "vídeo": "ˈvidju", "óleos": "ˈɔljuʃ",
}
# a stressed high vowel keeps its vowel, and so does the ⟨e⟩ after it
VOWEL = {
    "tia": "ˈtiɐ", "rio": "ˈʁiu", "lua": "ˈluɐ", "magia": "mɐˈʒiɐ",
    "policia": "puliˈsiɐ", "pessoa": "pɨˈsoɐ", "copie": "kuˈpiɨ",
    "copies": "kuˈpiɨʃ", "pie": "ˈpiɨ", "incendie": "ĩsẽˈdiɨ",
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


@pytest.mark.parametrize("code", ["pt-CV", "pt-GW", "pt-ST"])
def test_the_glide_follows_a_trilled_r(code):
    """These specs write ⟨r⟩ as /r/."""
    assert G2P(code).transcribe_word("sério") == "ˈsɛrju"
