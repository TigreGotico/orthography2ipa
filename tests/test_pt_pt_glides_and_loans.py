"""European Portuguese glides before a vowel, learned nouns in ⟨-on⟩, combining forms and loanwords.

Each value is the Infopédia reading (Porto Editora) in the notation of the spec:
[ɾ ʁ ɨ] for its [r ʀ ə], and [ej] for the Lisbon [ɐj].
"""
import pytest

from orthography2ipa import G2P

GLIDES = {
    "sociedade": "susjɨˈdadɨ", "radiação": "ʁɐdjɐˈsɐ̃w̃", "biologia": "bjuluˈʒiɐ", "avaliação": "ɐvɐljɐˈsɐ̃w̃",
    "situação": "sitwɐˈsɐ̃w̃", "pessoalmente": "pɨswaɫˈmẽtɨ", "poeira": "ˈpwejɾɐ", "candeeiro": "kɐ̃ˈdjejɾu",
    # after a consonant and ⟨r l⟩ inside the word
    "biblioteca": "bibljuˈtɛkɐ", "industrial": "ĩduʃˈtɾjaɫ", "influência": "ĩˈflwẽsjɐ",
    # word-initial
    "iogurte": "jɔˈɡuɾtɨ", "iate": "ˈjatɨ",
}
FULL_VOWELS = {
    # a word-initial cluster keeps the vowel
    "criatura": "kɾiɐˈtuɾɐ", "prioridade": "pɾiuɾiˈdadɨ", "cruel": "kɾuˈɛɫ",
    # a prefix or a combining form keeps it before the second part
    "antiaéreo": "ɐ̃tiɐˈɛɾju", "biotecnologia": "biɔtɛknuluˈʒiɐ", "zoonose": "zuɔˈnɔzɨ",
    # a stressed ⟨i⟩ is no glide
    "energia": "inɨɾˈʒiɐ", "companhia": "kõpɐˈɲiɐ",
}
LEARNED_ON = {"próton": "ˈpɾɔtɔn", "íon": "ˈiɔn", "épsilon": "ˈɛpsilɔn", "batom": "baˈtõ"}
LOANS = {"suite": "ˈswitɨ", "newton": "ˈnjutɔn", "pub": "ˈpɐb", "hambúrguer": "ɐ̃ˈbuɾɡɐɾ", "laptop": "lapˈtɔp"}
# A combining form keeps its open vowels before an independent second part (Mateus et al. 2003: 975).
COMBINING = {
    "endocardite": "ẽdɔkɐɾˈditɨ", "egocentrismo": "ɛɡɔsẽˈtɾiʒmu", "megalocefalia": "mɛɡɐlɔsɨfɐˈliɐ",
    "anisocoria": "ɐnizɔkuˈɾiɐ", "centros": "ˈsẽtɾuʃ", "periodicidade": "pɨɾiudisiˈdadɨ",
}
# The height of the stressed vowel, which the spelling does not show; the plural has the vowel of the singular.
HEIGHTS = {
    "vinheta": "viˈɲetɐ", "vinhetas": "viˈɲetɐʃ", "ramalhete": "ʁɐmɐˈʎetɨ", "penedo": "pɨˈnedu", "tropeço": "tɾuˈpesu",
    "arroba": "ɐˈʁobɐ", "demagogo": "dɨmɐˈɡoɡu", "tremoço": "tɾɨˈmosu", "descontrolo": "dɨʃkõˈtɾolu",
}


@pytest.fixture(scope="module")
def pt():
    return G2P("pt-PT")


@pytest.mark.parametrize("word, ipa", [*GLIDES.items(), *FULL_VOWELS.items(), *LEARNED_ON.items(), *LOANS.items(),
                                       *HEIGHTS.items(), *COMBINING.items()])
def test_reading(pt, word, ipa):
    assert pt.transcribe_word(word) == ipa


def test_lisbon_has_its_diphthong_in_a_loan():
    assert G2P("pt-PT-x-lisbon").transcribe_word("display") == "diʃˈplɐj"


@pytest.mark.parametrize("lang", ["pt-AO", "pt-MZ", "kea"])
def test_a_variety_without_a_source_keeps_the_vowel(lang):
    assert "sj" not in G2P(lang).transcribe_word("sociedade")
