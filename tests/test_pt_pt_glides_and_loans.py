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
    "anisocoria": "ɐnizɔkuˈɾiɐ", "centros": "ˈsẽtɾuʃ", "estenograma": "iʃtɛnɔˈɡɾɐmɐ",
    "estenose": "iʃtɨˈnɔzɨ", "estereótipo": "iʃtɛˈɾjɔtipu", "periodicidade": "pɨɾiudisiˈdadɨ",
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


# Vigário (2003), The Prosodic Word in European Portuguese, list (276), p. 179: mo(s)/ma(s), to(s)/ta(s), mas and ou have no stress.
@pytest.mark.parametrize("word, ipa", [("dá-mo", "ˈdamu"), ("dá-ma", "ˈdamɐ"), ("dá-to", "ˈdatu"), ("dá-mos", "ˈdamuʃ"),
                                       ("diz-mo", "ˈdiʃmu"), ("deu-tas", "ˈdewtɐʃ"), ("mas", "mɐʃ"), ("ou", "o")])
def test_a_contracted_pronoun_has_no_stress(pt, word, ipa):
    assert pt.transcribe_word(word) == ipa


# Assis (2007: 152): a Brazilian speaker puts [i] before the initial ⟨s⟩ + consonant of a loan.
@pytest.mark.parametrize("lang, word, ipa", [
    ("pt-BR", "stress", "isˈtɾes"), ("pt-BR", "smartphone", "izmaɾt͡ʃiˈfõni"), ("pt-BR", "slide", "izˈlid͡ʒi"),
    ("pt-BR", "spray", "isˈpɾai"), ("pt-BR-x-rj", "spa", "iʃˈpɐ"), ("pt-BR-x-recife", "snob", "iʒˈnob"),
    ("pt-BR-x-paraiba", "stress", "iʃˈtɾes"), ("pt-BR", "sério", "ˈsɛɾiu"), ("pt-UY", "stress", "ˈstɾes"),
])
def test_a_brazilian_loan_gets_a_vowel_before_initial_s(lang, word, ipa):
    assert G2P(lang).transcribe_word(word) == ipa


# Silveira (2023: 30-34): most stressed monosyllables in /S/ have [j] in Rio de Janeiro. Longer words are outside the study.
@pytest.mark.parametrize("word, ipa", [
    ("três", "ˈtɾejʃ"), ("mês", "ˈmejʃ"), ("dez", "ˈdɛjʃ"), ("voz", "ˈvɔjʃ"), ("nós", "ˈnɔjʃ"), ("faz", "ˈfajʃ"),
    ("luz", "ˈlujʃ"), ("arroz", "aˈχoʃ"), ("avós", "aˈvɔʃ"), ("das", "daʃ"), ("bis", "ˈbiʃ"),
])
def test_rio_has_a_glide_in_a_stressed_monosyllable(word, ipa):
    assert G2P("pt-BR-x-rj").transcribe_word(word) == ipa
