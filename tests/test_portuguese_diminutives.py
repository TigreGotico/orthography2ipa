"""A diminutive in -zinho or -zito has its main stress on the suffix, and the base keeps its stressed vowel.

Vigário (2003, section 3.1, ex. 341) for European Portuguese; Basilio (2022,
p. 72), in Ribeiro & Silva (2024), for Brazilian Portuguese.
"""
import pytest

from orthography2ipa import G2P


@pytest.fixture(scope="module")
def european():
    return G2P("pt-PT")


@pytest.fixture(scope="module")
def brazilian():
    return G2P("pt-BR")


@pytest.mark.parametrize("word, expected", [
    ("cãozinho", "ˌkɐ̃w̃ˈziɲu"),
    ("pãezinhos", "ˌpɐ̃j̃ˈziɲuʃ"),
    ("pobrezinho", "ˌpɔbɾɨˈziɲu"),     # Infopédia pɔbrəˈziɲu
    ("avezinha", "ˌavɨˈziɲɐ"),
])
def test_european(european, word, expected):
    assert european.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("cãozinho", "ˌkɐ̃w̃ˈzĩɲu"),
])
def test_brazilian(brazilian, word, expected):
    assert brazilian.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("amnésia", "ɐmˈnɛzjɐ"),           # Infopédia aˈmnɛzja
    ("indemnizar", "ĩdɨmniˈzaɾ"),      # ĩdəmniˈzar
    ("omnipotente", "ɔmnipuˈtẽtɨ"),    # ɔmnipuˈtẽtə
])
def test_the_m_of_mn_is_a_consonant(european, word, expected):
    assert european.transcribe_word(word) == expected


@pytest.mark.parametrize("lang, word, ipa", [
    # ⟨z⟩ is part of the base: beleza + -inha
    ("pt-PT", "cinzinha", "sĩˈziɲɐ"),
    # pobre + -zinha, vovó + -zinha
    ("pt-PT", "pobrezinha", "ˌpɔbɾɨˈziɲɐ"),
])
def test_z_of_the_base_and_z_of_the_suffix(lang, word, ipa):
    assert G2P(lang).transcribe_word(word) == ipa


@pytest.mark.parametrize("word, european, brazilian", [
    # chave, corte, tarde: the surnames Chavez and Cortez and the rare tardeza are not the base
    ("folgazinha", "ˌfɔɫɡɐˈziɲɐ", "ˌfowɡaˈzĩɲɐ"), ("cartazinha", "ˌkaɾtɐˈziɲɐ", "ˌkaɾtaˈzĩɲɐ"),
    ("chavezinha", "ˌʃavɨˈziɲɐ", "ˌʃaviˈzĩɲɐ"), ("cortezinho", "ˌkɔɾtɨˈziɲu", "ˌkɔɾt͡ʃiˈzĩɲu"),
    ("tardezinha", "ˌtaɾdɨˈziɲɐ", "ˌtaɾd͡ʒiˈzĩɲɐ"),
    # Tomaz, limpeza: the part before the z is a verb form, which takes no diminutive
])
def test_the_base_is_the_word_that_takes_the_diminutive(word, european, brazilian):
    assert G2P("pt-PT").transcribe_word(word) == european
    assert G2P("pt-BR").transcribe_word(word) == brazilian
