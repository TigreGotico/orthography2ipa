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
    ("cafezinho", "kɐˌfɛˈziɲu"),       # Infopédia kafɛˈziɲu
    ("pobrezinho", "ˌpɔbɾɨˈziɲu"),     # Infopédia pɔbrəˈziɲu
    ("bebezinho", "bɛˌbɛˈziɲu"),
    ("avozinho", "ɐˌvoˈziɲu"),         # Vigário: avozito with [o]
    ("avozinha", "ɐˌvɔˈziɲɐ"),
    ("avezinha", "ˌavɨˈziɲɐ"),
    ("homenzinho", "ɔmɐ̃j̃ˈziɲu"),      # Infopédia ɔmãj̃ˈziɲu
])
def test_european(european, word, expected):
    assert european.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("cãozinho", "ˌkɐ̃w̃ˈzĩɲu"),
    ("cafezinho", "kaˌfɛˈzĩɲu"),
    ("bebezinho", "beˌbeˈzĩɲu"),
])
def test_brazilian(brazilian, word, expected):
    assert brazilian.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("vizinho", "viˈziɲu"),
    ("cozinha", "kuˈziɲɐ"),
    ("rapazinho", "ʁɐpɐˈziɲu"),
    ("cruzinha", "kɾuˈziɲɐ"),
])
def test_a_stem_in_z_is_one_word(european, word, expected):
    assert european.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("amnésia", "ɐmˈnɛzjɐ"),           # Infopédia aˈmnɛzja
    ("indemnizar", "ĩdɨmniˈzaɾ"),      # ĩdəmniˈzar
    ("omnipotente", "ɔmnipuˈtẽtɨ"),    # ɔmnipuˈtẽtə
])
def test_the_m_of_mn_is_a_consonant(european, word, expected):
    assert european.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("site", "ˈsajt"), ("bebé", "bɛˈbɛ"), ("violeta", "vjuˈletɐ"), ("croissant", "kɾwaˈsɐ̃"),
])
def test_a_word_row_has_the_infopedia_reading(european, word, expected):
    assert european.transcribe_word(word) == expected


@pytest.mark.parametrize("lang, word, ipa", [
    # ⟨z⟩ is part of the base: beleza + -inha
    ("pt-PT", "belezinha", "bɨlɨˈziɲɐ"), ("pt-PT", "terezinha", "tɨɾɨˈziɲɐ"), ("pt-PT", "cinzinha", "sĩˈziɲɐ"),
    ("pt-BR", "certezinha", "seɾteˈzĩɲɐ"),
    # pobre + -zinha, vovó + -zinha
    ("pt-PT", "pobrezinha", "ˌpɔbɾɨˈziɲɐ"), ("pt-BR", "vovozinha", "voˌvɔˈzĩɲɐ"),
])
def test_z_of_the_base_and_z_of_the_suffix(lang, word, ipa):
    assert G2P(lang).transcribe_word(word) == ipa


@pytest.mark.parametrize("word, european, brazilian", [
    # The ⟨z⟩ belongs to the base: Juarez, Inês (Inez), incapaz, atroz, beleza, desprezo, reza.
    ("juarezinho", "ʒwɐɾɨˈziɲu", "ʒuaɾeˈzĩɲu"), ("inezita", "inɨˈzitɐ", "ineˈzitɐ"),
    ("incapazinho", "ĩkɐpɐˈziɲu", "ĩkapaˈzĩɲu"), ("atrozinho", "ɐtɾuˈziɲu", "atɾoˈzĩɲu"),
    ("belezinho", "bɨlɨˈziɲu", "beleˈzĩɲu"), ("desprezinho", "dɨʃpɾɨˈziɲu", "despɾeˈzĩɲu"),
    ("rezinha", "ʁɨˈziɲɐ", "ʁeˈzĩɲɐ"),
])
def test_a_base_in_z_takes_inho(word, european, brazilian):
    assert G2P("pt-PT").transcribe_word(word) == european
    assert G2P("pt-BR").transcribe_word(word) == brazilian


@pytest.mark.parametrize("word, european, brazilian", [
    # chave, corte, tarde: the surnames Chavez and Cortez and the rare tardeza are not the base
    ("folgazinha", "ˌfɔɫɡɐˈziɲɐ", "ˌfowɡaˈzĩɲɐ"), ("cartazinha", "ˌkaɾtɐˈziɲɐ", "ˌkaɾtaˈzĩɲɐ"),
    ("chavezinha", "ˌʃavɨˈziɲɐ", "ˌʃaviˈzĩɲɐ"), ("cortezinho", "ˌkɔɾtɨˈziɲu", "ˌkɔɾt͡ʃiˈzĩɲu"),
    ("tardezinha", "ˌtaɾdɨˈziɲɐ", "ˌtaɾd͡ʒiˈzĩɲɐ"),
    # Tomaz, limpeza: the part before the z is a verb form, which takes no diminutive
    ("tomazinho", "tumɐˈziɲu", "tomaˈzĩɲu"), ("limpezinha", "lĩpɨˈziɲɐ", "lĩpeˈzĩɲɐ"),
])
def test_the_base_is_the_word_that_takes_the_diminutive(word, european, brazilian):
    assert G2P("pt-PT").transcribe_word(word) == european
    assert G2P("pt-BR").transcribe_word(word) == brazilian
