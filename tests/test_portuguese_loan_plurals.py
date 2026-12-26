"""The plural of a loan has the stressed syllable of its singular (Said Ali 1966: caráter, caracteres is the exception)."""
import pytest

from orthography2ipa import G2P, Pipeline


@pytest.fixture(scope="module", params=["pt-PT", "pt-AO", "pt-PT-x-porto"])
def g2p(request):
    return G2P(request.param, pipeline=Pipeline(lexicon={}))


def stressed_syllable(ipa):
    return ipa[ipa.index("ˈ"):]


@pytest.mark.parametrize("word", ["workshop", "desktop", "outlet", "handicap", "quilowatt", "backup", "gulag", "écran"])
def test_the_plural_is_the_singular_and_s(g2p, word):
    assert g2p.transcribe_word(word + "s") == g2p.transcribe_word(word) + "ʃ"


# Infopédia: écran ɛˈkɾɐ̃, bantu ˈbɐ̃tu. A native word in -r has a plural in -es, so its final stress is not used for -rs.
@pytest.mark.parametrize("word, tail", [("bantus", "ˈbɐ̃tuʃ"), ("mares", "ˈmaɾɨʃ"), ("flores", "ˈfloɾɨʃ"), ("lápis", "ˈlapiʃ")])
def test_other_words_in_s(word, tail):
    assert G2P("pt-PT", pipeline=Pipeline(lexicon={})).transcribe_word(word) == tail


def test_a_loan_in_rs_keeps_the_default_stress():
    assert stressed_syllable(G2P("pt-PT", pipeline=Pipeline(lexicon={})).transcribe_word("posters")) == "ˈpɔʃtɛɾʃ"
