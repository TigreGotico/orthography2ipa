"""The ⟨ch⟩ of loans in Dutch. The readings are those of the INT pronunciation data."""
import pytest

from orthography2ipa import G2P, Pipeline


@pytest.fixture(scope="module")
def nl():
    return G2P("nl-NL", pipeline=Pipeline(lexicon={}))


@pytest.mark.parametrize("word", [
    "lachen", "schamper", "scharlaken", "schip", "schatten", "wetenschap", "archief", "psychose", "bacchant",
    "giechelen", "pocher", "ocharme", "bronchitis", "vriendschap", "sjacheren", "achilles", "chaos",
])
def test_a_dutch_or_greek_ch_stays(nl, word):
    assert "χ" in nl.transcribe_word(word)


@pytest.mark.parametrize("word, ipa", [
    ("schorem", "ˈsχoᵊrəm"),
])
def test_rem_in_a_compound(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("cynisch", "ˈsinis"), ("encyclopedie", "ɛnsikloupəˈdi"), ("cyste", "ˈkistə"),
])
def test_c_before_y(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("neutraal", "nøyˈtraːl"),
])
def test_greek_eu(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("regengebied", "ˈreiχəŋχəbit"),
    ("jongedrager", "ˈjɔŋədraːχəɹ"), ("koningen", "ˈkounɪŋən"),
])
def test_n_and_g_of_two_parts(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


@pytest.mark.parametrize("code, sound", [("nl-BE", "ŋɣ"), ("nl-NL-x-limburg", "ŋx")])
def test_n_and_g_of_two_parts_with_the_regional_fricative(code, sound):
    assert sound in G2P(code, pipeline=Pipeline(lexicon={})).transcribe_word("telefoongesprek")


# INT: psycho- /psiː.xoː/, chaos /ˈxaː.ɔs/, chemie /xeː.ˈmiː/, chloor /ˈxloːr/, trichine /triː.ˈxiː.nə/.
@pytest.mark.parametrize("word, start", [
    ("psychocontrole", "ˈpsiχou"), ("superchaos", "ˈsypəɹχ"), ("houtchemie", "ɦɑutχ"),
    ("zoutchloor", "ˈzɑutχl"), ("trichina", "ˈtrɪχ"), ("echinacea", "ˈɛχ"), ("Telemachos", "ˈteiləmɑχ"),
    ("orchester", "ˈɔɹχ"), ("stachel", "ˈstɑχ"),
])
def test_letters_of_a_loan_inside_another_word(nl, word, start):
    assert nl.transcribe_word(word).startswith(start)


# INT: steun /ˈstøːn/, longoedeem /ˈlɔŋ.øː.deːm/.
def test_a_seam_that_looks_like_a_greek_or_a_compound_stem(nl):
    assert nl.transcribe_word("steunuitkering").startswith("ˈstøyn")
    assert "ŋu" in nl.transcribe_word("tongoedeem")


# INT: personeelschef /pɛr.soː.ˈneːl.ʃɛf/, kabinetschef, reischarter /ˈrɛi.ʃɑr.tər/, franchise /frɑn.ˈʃiː.zə/, douche /ˈduːʃ/.
