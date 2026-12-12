"""Alif waṣla reads ʔ plus the helper vowel only at the start of an utterance.

Wright 1896, I §§18-19, pp. 19-20, and §99, p. 62. The gold is written by hand:
an initial ٱبْن is /ʔibn/, the vowel elides after a vowel-final word, and a ٱ
that follows a proclitic inside the word (لِٱبْنِهِ) is silent. The dialect
specs drop the sandhi rule, so they keep the silent ٱ.
"""
import pytest

from orthography2ipa.g2p import G2P

MSA = ["ar", "arb"]
DIALECTS = ["ayl", "ar-LY", "acm-IQ", "apc-SY", "ar-x-maghrebi", "xaa"]


def ipa(code: str, text: str) -> str:
    return G2P(code).transcribe(text).replace("ˈ", "")


@pytest.mark.parametrize("code", MSA)
@pytest.mark.parametrize("text,expected", [
    ("ٱبْن", "ʔibn"),
    ("ٱسْم", "ʔism"),
    ("ٱسْتِقْبَال", "ʔistiqbaːl"),
    ("ٱِبْن", "ʔibn"),
    ("ٱُكْتُبْ", "ʔuktub"),
    ("اِسْم", "ʔism"),
    # after a vowel-final word the alif is silent
    ("فِي ٱسْمِ", "fiː smi"),
    ("بِسْمِ ٱللَّهِ", "bismi alllahi"),
    ("هُوَ ٱِبْنُ", "huwa bnu"),
    # after a proclitic inside the word it is silent too
    ("لِٱبْنِهِ", "libnihi"),
    ("وَٱبْن", "wabn"),
    ("بِٱسْمِ", "bismi"),
    ("فَٱسْتَقْبَلَ", "fastaqbala"),
    ("كَٱبْنِ", "kabni"),
])
def test_alif_wasla_msa(code, text, expected):
    assert ipa(code, text) == expected


@pytest.mark.parametrize("code", DIALECTS)
@pytest.mark.parametrize("text,expected", [
    ("فِي ٱسْمِ", "smi"),
    ("لِٱبْنِهِ", "libnihi"),
])
def test_dialects_keep_the_elided_alif_waṣla(code, text, expected):
    # The dialect specs drop AR_HAMZAT_WASL_WORD, so they must not add ʔ.
    out = ipa(code, text)
    assert "ʔ" not in out
    assert out.endswith(expected)


def test_ayl_article_is_unchanged():
    assert ipa("ayl", "الشمس") == "aːlʃms"
    assert ipa("ayl", "ٱلشمس") == "lʃms"


def test_ayl_bare_alif_is_unchanged():
    assert ipa("ayl", "ابن") == "aːbn"
