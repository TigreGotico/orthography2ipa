"""Italian ⟨s⟩ after the first elements linfo-, lipo-, immuno-, condro-, mio- and arginino-.

DìPIn (Canepari 2026) p. 90, -VsV-: «quando c'è composizione con affissoidi il cui secondo elemento
cominci con -sV-, [...] /s; ↓z/». ``PRINTED`` holds words that a DìPIn page prints with /s/. ``PRINTED_Z``
holds words that DìPIn prints with /z/: the table must leave them. ``RULE_ONLY`` holds words for which the
rule is printed and the word is not (status ``partial`` or ``inferred`` in the table).
"""
import pytest

from orthography2ipa import G2P

PRINTED = [
    ("linfosarcoma", "linfo", 608),
    ("liposarcoma", "lipo", 609),
    ("liposolubile", "lipo", 609),
    ("liposuzione", "lipo", 609),
]

# The first s is /z/ in print: filosofia, antroposofia p. 161; liposomi p. 609 («-s-» is the variant).
PRINTED_Z = [
    ("filosofia", "filo", "z", 161),
    ("antroposofia", "antropo", "z", 161),
    ("liposomi", "lipo", "z", 609),
    # p. 161 prints «cromosoma /ˌkromoˈsɔma, -z-/»: /s/ first, and the table keeps it.
    ("cromosoma", "cromo", "s", 161),
]

# The word is not printed: the rule of p. 90 alone (partial), or no dictionary (inferred).
RULE_ONLY = [
    ("immunosoppressore", "immuno", "partial"),
    ("immunosiero", "immuno", "partial"),
    ("condrosarcoma", "condro", "partial"),
    ("miosarcoma", "mio", "partial"),
    ("argininosuccinico", "arginino", "inferred"),
]


@pytest.fixture(scope="module")
def g2p():
    return G2P("it-IT")


def _slot_reading(g2p, word, start):
    slot = next(s for s in g2p.ipa_lattice(word) if s.span[0] == start)
    assert slot.grapheme == "s"
    return slot.candidates[0].ipa


@pytest.mark.parametrize("word,element,page", PRINTED)
def test_printed_s_after_the_first_element_is_voiceless(g2p, word, element, page):
    assert _slot_reading(g2p, word, len(element)) == "s"


@pytest.mark.parametrize("word,element,consonant,page", PRINTED_Z)
def test_printed_exception_keeps_its_reading(g2p, word, element, consonant, page):
    assert _slot_reading(g2p, word, len(element)) == consonant


@pytest.mark.parametrize("word,element,status", RULE_ONLY)
def test_rule_only_word_is_voiceless(g2p, word, element, status):
    assert _slot_reading(g2p, word, len(element)) == "s"
