"""Utterance-initial alif waṣla and bare alif (Wright 1896, I §§18-19, pp. 19-20; §99, p. 62).

The gold is written by hand from Wright: an initial alif waṣla is read with the
glottal onset and the prosthetic kesra (ٱبْن /ʔibn/, ٱسْم /ʔism/), the vowel
elides after a vowel-final word (``fiː smi``), and an initial bare alif is never
the long vowel /aː/.
"""
import pytest

from orthography2ipa import PhonetokTokenizer, get
from orthography2ipa.g2p import G2P

DIALECTS_ON_AR = ["ar-x-maghrebi", "acm-IQ", "apc-SY", "ar-LY"]
WORDS = [
    ("ٱبْن", "ʔibn"),
    ("ٱسْم", "ʔism"),
    ("ٱِبْن", "ʔibn"),
    ("اِسْم", "ʔism"),
    ("ابن", "ʔbn"),
]


def lattice(code: str, word: str) -> str:
    return "".join(s.top.ipa for s in PhonetokTokenizer(get(code)).ipa_lattice(word))


@pytest.mark.parametrize("word,expected", WORDS)
@pytest.mark.parametrize("code", ["arb", "ar"] + DIALECTS_ON_AR)
def test_initial_alif_reads_glottal_onset(code, word, expected):
    assert lattice(code, word) == expected


@pytest.mark.parametrize("word,expected", WORDS)
def test_ayl_initial_alif_reads_glottal_onset(word, expected):
    assert lattice("ayl", word) == expected


@pytest.mark.parametrize("code,expected", [
    ("ar", "ʔistiqbaːl"), ("arb", "ʔistiqbaːl"), ("ayl", "ʔistiɡbaːl"),
])
def test_waṣla_before_a_cluster(code, expected):
    # ayl reads qāf as ɡ.
    assert lattice(code, "ٱسْتِقْبَال") == expected


def test_ayl_article_alif_is_not_long():
    assert lattice("ayl", "الشمس") == "ʔlʃms"


def test_ar_article_keeps_its_seat_vowel():
    assert lattice("ar", "الشمس") == "alʃms"


@pytest.mark.parametrize("code", ["ar", "arb"])
def test_waṣla_elides_after_a_vowel_final_word(code):
    assert G2P(code).transcribe("فِي ٱسْمِ") == "fiː ˈsmi"


@pytest.mark.parametrize("code", ["ar", "arb"])
def test_waṣla_keeps_onset_at_utterance_start(code):
    assert G2P(code).transcribe("ٱسْمِ") == "ˈʔismi"


def test_marked_vowel_after_waṣla_is_not_doubled():
    assert lattice("ar", "ٱُكْتُبْ") == "ʔuktub"
