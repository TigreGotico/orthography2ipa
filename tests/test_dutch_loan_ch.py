"""The ⟨ch⟩ of loans in Dutch. The readings are those of the INT pronunciation data."""
import pytest

from orthography2ipa import G2P, Pipeline


@pytest.fixture(scope="module")
def nl():
    return G2P("nl-NL", pipeline=Pipeline(lexicon={}))


@pytest.mark.parametrize("word, ipa", [
    ("machine", "mɑˈʃinə"), ("wasmachine", "ˈʋɑsmɑʃinə"), ("wasmachines", "ˈʋɑsmɑʃinəs"),
    ("kopieermachine", "koupiˈɛɹmɑʃinə"), ("machinegeweer", "mɑˈʃinəχəʋeᵊɹ"),
    ("brochure", "brɔˈʃyːrə"), ("affiche", "ɑˈfɪʃə"), ("charmeren", "ʃɑɹˈmeᵊrən"),
    ("parachutist", "paːraːʃyˈtɪst"), ("clicheren", "kliˈʃeᵊrən"),
    ("champagnewijn", "ʃɑmˈpɑnjəʋɛin"), ("betaalcheque", "bəˈtaːlʃɛk"),
    ("marechaussee", "maːrɛʃouˈsei"), ("stafchef", "ˈstɑfʃɛf"),
])
def test_a_french_loan_has_sh(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("douche", "ˈduʃ"), ("douchen", "ˈduʃən"), ("branche", "ˈbrɑnʃ"), ("handdouche", "ˈɦɑnduʃ"),
    ("cartouche", "kɑɹˈtuʃ"), ("douchecabine", "ˈduʃkaːbinə"),
])
def test_the_last_e_of_a_french_loan_is_silent(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("coachen", "ˈkoutʃən"), ("gecoacht", "χəˈkoutʃt"), ("bondscoach", "ˈbɔntskoutʃ"),
    ("speechen", "ˈspitʃən"), ("chinchilla", "tʃɪnˈtʃɪlaː"), ("voucher", "ˈvɑutʃəɹ"), ("macho", "ˈmɑtʃou"),
])
def test_an_english_or_spanish_loan_has_tsh(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("stationschef", "stɑˈtʃɔnʃɛf"), ("buschauffeur", "ˈbʏʃouføᵊɹ"),
    ("schnitzel", "ˈʃnɪtsəl"), ("schminken", "ˈʃmɪŋkən"),
])
def test_sch_of_a_loan(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


@pytest.mark.parametrize("word", [
    "lachen", "schamper", "scharlaken", "schip", "schatten", "wetenschap", "archief", "psychose", "bacchant",
    "giechelen", "pocher", "ocharme", "bronchitis", "vriendschap", "sjacheren", "achilles", "chaos", "christelijk",
])
def test_a_dutch_or_greek_ch_stays(nl, word):
    assert "χ" in nl.transcribe_word(word)


def test_a_machine_word_keeps_its_native_ch(nl):
    assert nl.transcribe_word("machinekracht") == "mɑˈʃinəkrɑχt"
    assert nl.transcribe_word("machineschrift") == "mɑˈʃinəsχrɪft"


@pytest.mark.parametrize("word, ipa", [
    ("handrem", "ˈɦɑndrɛm"), ("sneltrem", "ˈsnɛltrɛm"), ("schorem", "ˈsχoᵊrəm"), ("harem", "ˈɦaːrɛm"),
])
def test_rem_in_a_compound(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


def test_the_stress_of_ine_words_stays(nl):
    assert [nl.transcribe_word(w) for w in ("benzine", "cabine", "gordijn")] == ["bɛnˈzinə", "kaːˈbinə", "χɔɹˈdɛin"]


@pytest.mark.parametrize("word", ["machine", "brochure", "chauffeur", "wasmachine"])
def test_belgian_dutch_reads_the_loan_too(word):
    assert "ʃ" in G2P("nl-BE", pipeline=Pipeline(lexicon={})).transcribe_word(word)
