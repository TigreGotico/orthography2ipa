"""A post-stressed ⟨e o⟩ before the last vowel of a Brazilian word is high.

Cunha & Cintra (Nova Gramática do Português Contemporâneo, 7th ed., p. 84)
call área and espontâneo rising diphthongs, and p. 63 does the same for -oa
(má-goa). Page 45 makes the first element of a rising diphthong /i/ or /u/.
The high vowels of the expected forms are those of en.wiktionary (Brazil
área /ˈa.ɾjɐ/, vídeo /ˈvi.d͡ʒju/, óleo /ˈɔ.lju/, mágoa /ˈma.ɡwɐ/) and of the
high readings in WikiPron por_latn_bz_broad. The spec writes the full vowel
[i u], as in glória [ˈɡlɔɾiɐ], and /t d/ affricate before it (p. 59).
"""
import pytest

from orthography2ipa import G2P, transcribe


@pytest.fixture(scope="module")
def g2p():
    return G2P("pt-BR")


@pytest.mark.parametrize("word,expected", [
    ("área", "ˈaɾiɐ"),
    ("vídeo", "ˈvid͡ʒiu"),
    ("óleo", "ˈɔliu"),
    ("óssea", "ˈɔsiɐ"),
    ("aérea", "aˈɛɾiɐ"),
    ("espontânea", "ispõˈtɐ̃niɐ"),
    ("córneos", "ˈkɔɾnius"),
    ("capricornídeos", "kapɾikoɾˈnid͡ʒius"),
    ("lácteo", "ˈlakit͡ʃiu"),
    ("áreas", "ˈaɾiɐs"),
    ("núcleo", "ˈnukliu"),
    ("petróleo", "peˈtɾɔliu"),
    ("fêmea", "ˈfẽmiɐ"),
    ("orquídea", "oɾˈkid͡ʒiɐ"),
    ("gêmeo", "ˈʒẽmiu"),
    ("instantâneo", "ĩstɐ̃ˈtɐ̃niu"),
    ("áureo", "ˈawɾiu"),
    ("ósseo", "ˈɔsiu"),
])
def test_posttonic_e_before_final_vowel_is_i(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("mágoa", "ˈmaɡuɐ"),
    ("mágoas", "ˈmaɡuɐs"),
    ("nódoa", "ˈnɔduɐ"),
    ("névoa", "ˈnɛvuɐ"),
    ("amêndoa", "aˈmẽduɐ"),
])
def test_posttonic_o_before_final_a_is_u(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


def test_sentence():
    assert transcribe("a linha aérea", "pt-BR") == "ɐ ˈlĩɲɐ aˈɛɾiɐ"


@pytest.mark.parametrize("word,expected", [
    ("teatro", "teˈatɾu"),
    ("passear", "paseˈaɾ"),
    ("real", "ʁeˈaw"),
    ("leão", "leˈɐ̃w̃"),
    ("ideia", "iˈdejɐ"),
    ("europeia", "ewɾoˈpejɐ"),
    ("museu", "muˈzew"),
    ("glória", "ˈɡlɔɾiɐ"),
    ("rádio", "ˈʁad͡ʒiu"),
    ("história", "isˈtɔɾiɐ"),
    ("água", "ˈaɡwɐ"),
    ("ópera", "ˈɔpeɾɐ"),
    ("número", "ˈnũmeɾu"),
    ("compreende", "kõpɾeˈẽd͡ʒi"),
    ("passeia", "paˈsejɐ"),
    ("receio", "ʁeˈseju"),
    ("leoa", "leˈoɐ"),
    ("ateu", "aˈtew"),
    ("meu", "ˈmew"),
    ("deus", "ˈdews"),
    ("céu", "ˈsɛw"),
    ("vôlei", "ˈvolej"),
])
def test_unchanged(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("lang,expected", [
    ("pt-BR-x-sp", ("ˈaɾiɐ", "ˈvid͡ʒiu", "ˈmaɡuɐ")),
    ("pt-BR-x-rj", ("ˈaɾiɐ", "ˈvid͡ʒiu", "ˈmaɡuɐ")),
    ("pt-BR-x-recife", ("ˈaɾiɐ", "ˈvidiu", "ˈmaɡuɐ")),
    ("pt-BR-x-sul", ("ˈaɾiɐ", "ˈvid͡ʒiu", "ˈmaɡuɐ")),
    ("pt-UY", ("ˈaɾiɐ", "ˈvidiu", "ˈmaɡuɐ")),
])
def test_lects_inherit(lang, expected):
    g = G2P(lang)
    assert tuple(g.transcribe_word(w) for w in ("área", "vídeo", "mágoa")) == expected
