"""A glide before a vowel is a consonant after its homorganic short vowel.

The ⟨ِي⟩ and ⟨ُو⟩ digraphs read as /iː/ and /uː/ only when the glide is
quiescent. Before a slot that starts with a vowel, the glide is that vowel's
onset: /ij/ and /uw/. A bare و or ي after the digraph stays its own long vowel.

Expected values are the output of arbtok's ConsonantalGlideRescorer, the Python
rescorer that these data rules replace (arbtok tests/data/ipa_golden.tsv).
"""
import pytest

from orthography2ipa.g2p import G2P

LECTS = ["ar", "arb", "ar-x-maghrebi", "ar-x-mashriqi", "ar-x-peninsul", "ary-MA"]


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word,expected", [
    ("أَتْشِيُوت", "ʔatʃiˈjuːt"),
    ("أَبْخَازِيَا", "ʔabˈxaːzijaː"),
    ("أَحُوَل", "ˈʔaħuwal"),
    ("قُوِيَ", "ˈquwija"),
    ("أُبُوَّة", "ʔuˈbuwwa"),
    ("نَبِيّ", "naˈbijj"),
    ("عَرَبِيَّة", "ʕaraˈbijja"),
])
def test_glide_before_a_vowel_is_a_consonant(lect, word, expected):
    assert G2P(lect).transcribe(word).replace("ˈ", "") == expected.replace("ˈ", "")


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word,expected", [
    ("فِي", "fiː"),
    ("كِيف", "kiːf"),
])
def test_a_quiescent_glide_stays_long(lect, word, expected):
    assert G2P(lect).transcribe(word).replace("ˈ", "") == expected


@pytest.mark.parametrize("lect", ["ar", "ar-x-maghrebi", "ar-x-mashriqi", "ar-x-peninsul", "ary-MA"])
def test_a_bare_glide_after_the_digraph_is_hiatus(lect):
    """Maghrebi first person plural نْمْشِيو: /iː/ then /uː/, not /ij/ then /uː/."""
    assert G2P(lect).transcribe("نْمْشِيو").replace("ˈ", "") == "nmʃiːuː"
