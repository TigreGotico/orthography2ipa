"""Mirandese nun and cumo lose their stress only before a host word.

Leite de Vasconcellos (1900, vol. I) gives the reduced forms for proclitic use only:
§110 a (p. 257), non > nó, "excepto em nũ, tambem de non quando proclitico"; §63
(p. 231), in cumo "o ō está representado por u, por a palavra ser quasi sempre
proclitica". A proclitic leans on the next word, so a word alone or before a pause
keeps its stress. LdV gives nó for non-proclitic non, so [ˈnũ] for a written nun
before a pause is the reading of the spelling, not a form LdV attests; the tonic
form of cumo is attested in §63.
"""
import pytest

from orthography2ipa import G2P
from orthography2ipa.g2p import Pipeline

CODES = ("mwl", "mwl-x-sendim", "mwl-x-ifanes")
_G = {}


def ipa(text, code):
    if code not in _G:
        _G[code] = G2P(code, pipeline=Pipeline(lexicon={}))
    return _G[code].transcribe(text)


@pytest.mark.parametrize("code", CODES)
@pytest.mark.parametrize("text, want", [
    ("nun", "ˈnũ"),
    ("Nun.", "ˈnũ"),
    ("nũ", "ˈnũ"),
    ("cumo", "ˈkumu"),
    ("Cumo?", "ˈkumu"),
    ("Nun, nun sei.", "ˈnũ nũ ˈs̺ej"),
    ("dixo que nun", "ˈdiʃu kɨ ˈnũ"),
])
def test_nun_and_cumo_keep_their_stress_with_no_host(code, text, want):
    assert ipa(text, code) == want


@pytest.mark.parametrize("code", CODES)
@pytest.mark.parametrize("text, want", [
    ("nun sei", "nũ ˈs̺ej"),
    ("nũ sei", "nũ ˈs̺ej"),
    ("Nun sei.", "nũ ˈs̺ej"),
    ("cumo tu", "kumu ˈtu"),
])
def test_nun_and_cumo_before_a_word_have_no_stress(code, text, want):
    assert ipa(text, code) == want
