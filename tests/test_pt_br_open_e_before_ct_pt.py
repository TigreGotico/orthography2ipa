"""A stressed ⟨e⟩ before ⟨ct⟩ or ⟨pt⟩ and a stressed ⟨o⟩ before ⟨pt⟩ are open.

Cunha & Cintra (Nova Gramática do Português Contemporâneo, 7th ed., pp.
430-431) give the open vowel for the forms of a first-conjugation verb that
have the stress on the stem (model levar and lograr). The open vowel of the
nouns and adjectives is that of each reading in WikiPron por_latn_bz_broad
(aspecto, intelecto, circunspecto, espectro, plectro, adepto, inepto, repto,
opto, copta). The other phones of each expected form are the output of the
spec for the same word with a close vowel.
"""
import pytest

from orthography2ipa import G2P, transcribe


@pytest.fixture(scope="module")
def g2p():
    return G2P("pt-BR")


@pytest.mark.parametrize("word,expected", [
    ("conecte", "koˈnɛkit͡ʃi"),
    ("conecto", "koˈnɛkitu"),
    ("conecta", "koˈnɛkitɐ"),
    ("conectam", "koˈnɛkitɐ̃w̃"),
    ("conectem", "koˈnɛkitẽj̃"),
    ("desconecte", "deskoˈnɛkit͡ʃi"),
    ("detecte", "deˈtɛkit͡ʃi"),
    ("detecta", "deˈtɛkitɐ"),
    ("infecta", "ĩˈfɛkitɐ"),
    ("aspecto", "asˈpɛkitu"),
    ("aspectos", "asˈpɛkitus"),
    ("intelecto", "ĩteˈlɛkitu"),
    ("circunspecto", "siɾkũsˈpɛkitu"),
    ("espectro", "isˈpɛkitɾu"),
    ("plectro", "ˈplɛkitɾu"),
    ("adepto", "aˈdɛpitu"),
    ("adeptos", "aˈdɛpitus"),
    ("inepta", "iˈnɛpitɐ"),
    ("repto", "ˈʁɛpitu"),
])
def test_stressed_e_before_ct_pt_is_open(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("opto", "ˈɔpitu"),
    ("opta", "ˈɔpitɐ"),
    ("optam", "ˈɔpitɐ̃w̃"),
    ("opte", "ˈɔpit͡ʃi"),
    ("copta", "ˈkɔpitɐ"),
])
def test_stressed_o_before_pt_is_open(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    # the vowel has no stress
    ("conectar", "konekiˈtaɾ"),
    ("detectou", "detekiˈtow"),
    ("optar", "opiˈtaɾ"),
    ("recepção", "ʁesepiˈsɐ̃w̃"),
    ("infecção", "ĩfekiˈsɐ̃w̃"),
    # another stressed vowel before the cluster
    ("pacto", "ˈpakitu"),
    ("apto", "ˈapitu"),
    ("cripto", "ˈkɾipitu"),
    # a stressed mid vowel before a single ⟨t⟩
    ("preto", "ˈpɾetu"),
    ("este", "ˈest͡ʃi"),
    ("receita", "ʁeˈsejtɐ"),
    # an accent mark gives the height
    ("néctar", "ˈnɛkitaɾ"),
    ("helicóptero", "eliˈkɔpiteɾu"),
])
def test_other_words_do_not_change(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


def test_sentence():
    assert transcribe("Conecte o cabo e detecte o aspecto.", "pt-BR") == (
        "koˈnɛkit͡ʃi u ˈkabu i deˈtɛkit͡ʃi u asˈpɛkitu"
    )


@pytest.mark.parametrize("code", [
    "pt-BR-x-sp", "pt-BR-x-rj", "pt-BR-x-mg", "pt-BR-x-bahia", "pt-BR-x-recife",
    "pt-BR-x-sul", "pt-BR-x-pr", "pt-BR-x-floripa",
])
def test_lects_inherit_the_open_vowel(code):
    g = G2P(code)
    assert "ɛ" in g.transcribe_word("aspecto")
    assert "ɛ" in g.transcribe_word("adepto")
    assert g.transcribe_word("opto").startswith("ˈɔ")


def test_european_spec_does_not_change():
    assert G2P("pt-PT").transcribe_word("aspecto") == "ɐʃˈpɛktu"
