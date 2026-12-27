"""A combining form before an independent second part keeps its open vowels (Infopédia, region pt-PT)."""
import pytest

from orthography2ipa import G2P


@pytest.fixture(scope="module")
def g2p():
    return G2P("pt-PT")


@pytest.mark.parametrize("word, expected", [
    ("fotocópia", "fɔtɔˈkɔpjɐ"),
    ("neolítico", "nɛɔˈlitiku"),
    ("microfone", "mikɾɔˈfɔnɨ"),
    ("telecomunicar", "tɛlɛkumuniˈkaɾ"),
    ("policlínica", "pɔliˈklinikɐ"),
    ("radiomaníaco", "ʁɐdjɔmɐˈniɐku"),
    ("metacarpiano", "mɛtɐkɐɾˈpjɐnu"),
    ("motociclo", "mɔtɔˈsiklu"),
    ("autorrádio", "awtɔˈʁadju"),
    ("alossómico", "ɐlɔˈsɔmiku"),
    ("anemoterápico", "ɐnɨmɔtɨˈɾapiku"),
    ("antropomórfico", "ɐ̃tɾɔpɔˈmɔɾfiku"),
])
def test_open_vowels(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("biófobo", "biˈɔfubu"),
    ("antiácido", "ɐ̃tiˈasidu"),
    ("antiálgico", "ɐ̃tiˈaɫʒiku"),
    ("bioindicador", "biɔĩdikɐˈdoɾ"),
    ("piá", "piˈa"),
    ("butiá", "butiˈa"),
    ("autoimune", "awtɔiˈmunɨ"),
    ("bioimagem", "biɔiˈmaʒɐ̃j̃"),
    ("sesquióxido", "sɛʃkiˈɔksidu"),
])
def test_a_prefix_keeps_its_i_before_a_vowel(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("fotografia", "futuɡɾɐˈfiɐ"),
    ("neologia", "njuluˈʒiɐ"),
    ("autoridade", "awtuɾiˈdadɨ"),
    ("autor", "awˈtoɾ"),
    ("autora", "awˈtoɾɐ"),
    ("automóvel", "awtuˈmɔvɛɫ"),
    ("polícia", "puˈlisjɐ"),
    ("policial", "puliˈsjaɫ"),
    ("psicologia", "psikuluˈʒiɐ"),
    ("filosofia", "filuzuˈfiɐ"),
])
def test_reduced_vowels(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected
