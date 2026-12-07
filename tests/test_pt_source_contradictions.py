"""pt-PT offers no candidate that a printed source excludes.

Vigário (2003, The Prosodic Word in European Portuguese):
- p. 93: "initial front vowels never surface as [ɨ] and low round vowels are not raised
  to [u]". Ex. (135): errar [i]/*[ɨ], erguer [i]/*[ɨ], ecoar [e]/*[ɨ], horário [o]/*[u].
  Ex. (136): ecoar [ɛ]/[e], horário [ɔ]/[o]. Ex. (142): etnologia [ɛ]/*[e], optimista [ɔ]/*[o].
- p. 70, clause iii: vowel reduction does not apply to non-round vowels in syllables closed
  by /l/. P. 86, ex. (118): delgado [ɛ], relvinha [ɛ], palrar [a].
Shih (2024, p. 56): for /e ɛ/ before a coda /l/ "only [ɛ] surfaces in the output".

Each expected value below is a form that the page prints. The engine is not the source.
"""
import pytest

from orthography2ipa import G2P

G = G2P("pt-PT")


def _slot(word: str, index: int) -> list:
    """The candidate IPA of slot *index* of *word*."""
    return [c.ipa for c in G.ipa_lattice(word)[index].candidates]


@pytest.mark.parametrize("word", [
    "errar",      # open syllable, Vigário ex. (135)
    "ecoar",      # open syllable, Vigário ex. (135)
    "erguer",     # coda r, Vigário ex. (135)
    "etnologia",  # coda stop + consonant, Vigário ex. (142)
])
def test_initial_front_vowel_is_never_reduced(word):
    assert "ɨ" not in _slot(word, 0)


@pytest.mark.parametrize("word", ["eclipse", "eclosão", "ecler"])
def test_initial_e_before_another_coda_is_never_reduced(word):
    # Vigário p. 93 states the exclusion for every initial front vowel.
    assert "ɨ" not in _slot(word, 0)


def test_the_forms_that_vigario_prints_for_initial_e_stay():
    assert _slot("errar", 0)[0] == "i"        # (135) errar [i]
    assert "i" in _slot("erguer", 0)          # (135) erguer [i]
    assert {"e", "ɛ"} <= set(_slot("ecoar", 0))  # (136) ecoar [ɛ]/[e]
    assert _slot("etnologia", 0)[0] == "ɛ"    # (142) etnologia [ɛ]


@pytest.mark.parametrize("word", ["horário", "horizonte", "hospital"])
def test_initial_ho_is_never_raised_to_u(word):
    # Slot 0 is the silent ⟨h⟩; slot 1 is the vowel. horário is ex. (135); the others
    # fall under the statement of p. 93.
    assert "u" not in _slot(word, 1)


def test_the_forms_that_vigario_prints_for_horario_stay():
    slot = _slot("horário", 1)
    assert slot[0] == "ɔ"                     # (136) horário [ɔ]/[o]
    assert "o" in slot                        # (135) horário [o]


@pytest.mark.parametrize("word, index", [("palrar", 1), ("altar", 0), ("calçado", 1)])
def test_a_before_a_coda_l_is_never_reduced(word, index):
    # palrar [a] is Vigário ex. (118); altar and calçado follow p. 70, clause iii.
    assert "ɐ" not in _slot(word, index)
    assert _slot(word, index)[0] == "a"


@pytest.mark.parametrize("word", ["delgado", "relvinha"])
def test_e_before_a_coda_l_is_never_reduced(word):
    # Vigário ex. (118): delgado [ɛ], relvinha [ɛ].
    slot = _slot(word, 1)
    assert "ɨ" not in slot
    assert slot[0] == "ɛ"


@pytest.mark.parametrize("word, index", [("noctâmbulo", 1), ("cocção", 1), ("dogmático", 1)])
def test_o_before_a_stop_and_a_consonant_offers_no_close_o(word, index):
    # No saved source states [o] here.
    assert "o" not in _slot(word, index)


def test_optimista_keeps_the_open_vowel_first():
    # Vigário ex. (142): optimista [ɔ].
    assert _slot("optimista", 0)[0] == "ɔ"
