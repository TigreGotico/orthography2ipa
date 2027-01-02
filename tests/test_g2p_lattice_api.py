"""``G2P.ipa_lattice`` (rescorer, stress context) and ``G2P.unmapped``.

The legacy tokenizer is the oracle: it reads the same spec through a code
path that shares nothing with the IR interpreter.
"""
import pytest

from orthography2ipa import G2P, PhonetokTokenizer, compile_allophone_rescorer, get
from orthography2ipa.pipeline import Pipeline
from orthography2ipa.phonetok import Candidate
from orthography2ipa.rescorer import LatticeRescorer

# Diacritized words from the arbtok code-switched gold sets.
AR_WORDS = [
    "الإِيميل", "بُكْرَا", "أَخَلِّص", "نْدِير", "رَنِّيت", "قَعَدْنَا", "الشُّغِل",
    "وِالخَصْم", "اسْمَع", "الْمَطْبَخ", "وَاحِد", "الدَّوَام", "مْلِيح", "نَشُوفَك",
    "عَن", "أُمِّي", "أَصَلِّحُه", "جْدِيدَة", "شْوَيَّة", "مَرَّة",
]
PT_WORDS = "exame telefone hoje queijo português amanhã caminhão ninguém quando futebol".split()
RU_WORDS = "молоко город сегодня хорошо что вода собака привет здравствуйте человек".split()


def shape(slots):
    return [(s.grapheme, s.span, tuple((c.ipa, c.cost) for c in s.candidates)) for s in slots]


class DropSilentAndPromoteBeforeShin(LatticeRescorer):
    """Deletes slots that sound nothing; costs a slot 5.0 when a shin follows."""

    def rescore(self, slot, context):
        if all(c.ipa == "" for c in slot.candidates):
            return []
        nxt = context.next_slot
        if nxt is not None and nxt.grapheme == "ش":
            return [Candidate(c.ipa, c.cost + 5.0) for c in slot.candidates]
        return slot.candidates


# The lattice before allophony is the legacy lattice: arbtok runs its own
# allophone rescorer, so it builds G2P with apply_allophony=False.
@pytest.mark.parametrize("word", AR_WORDS)
def test_ar_lattice_equals_legacy(word):
    legacy = PhonetokTokenizer(get("ar")).ipa_lattice(word)
    assert shape(G2P("ar", apply_allophony=False).ipa_lattice(word)) == shape(legacy)


@pytest.mark.parametrize("lang, word", [("pt-PT", w) for w in PT_WORDS] + [("ru", w) for w in RU_WORDS])
def test_lattice_without_stress_context_equals_legacy(lang, word):
    legacy = PhonetokTokenizer(get(lang)).ipa_lattice(word)
    g2p = G2P(lang, apply_allophony=False)
    assert shape(g2p.ipa_lattice(word, stress_context=False)) == shape(legacy)


def test_stress_context_reduces_the_unstressed_vowel():
    g2p = G2P("ru", apply_allophony=False)
    top = lambda slots: [s.candidates[0].ipa for s in slots]  # noqa: E731
    assert top(g2p.ipa_lattice("город")) == ["ɡ", "o", "r", "ə", "t"]
    assert top(g2p.ipa_lattice("город", stress_context=False)) == ["ɡ", "o", "r", "o", "t"]


@pytest.mark.parametrize("word", AR_WORDS)
def test_rescored_lattice_equals_legacy(word):
    rescorers = [DropSilentAndPromoteBeforeShin()]
    legacy = PhonetokTokenizer(get("ar")).ipa_lattice(word, rescorer=rescorers)
    got = G2P("ar", apply_allophony=False).ipa_lattice(word, rescorer=rescorers)
    assert shape(got) == shape(legacy)


@pytest.mark.parametrize("word", AR_WORDS)
def test_engine_rescorers_then_allophony_equal_legacy_chain(word):
    """A structural rescorer in the pipeline, then the spec's allophony in the
    IR, equals the legacy chain of the same rescorer and the compiled allophone rescorer."""
    structural = DropSilentAndPromoteBeforeShin()
    chain = [structural, compile_allophone_rescorer(get("ar").allophone_rules)]
    legacy = PhonetokTokenizer(get("ar")).ipa_lattice(word, rescorer=chain)
    g2p = G2P("ar", pipeline=Pipeline(rescore=[structural]))
    assert shape(g2p.ipa_lattice(word, stress_context=False)) == shape(legacy)


def test_rescorer_deletes_a_silent_slot_and_recosts_before_shin():
    g2p = G2P("ar", apply_allophony=False)
    rescorer = DropSilentAndPromoteBeforeShin()
    assert [s.grapheme for s in g2p.ipa_lattice("اسْمَع")] == ["ا", "س", "ْ", "م", "َ", "ع"]
    assert [s.grapheme for s in g2p.ipa_lattice("اسْمَع", rescorer=rescorer)] == ["ا", "س", "م", "َ", "ع"]
    assert [(s.grapheme, s.candidates[0].cost) for s in g2p.ipa_lattice("نَشُوفَك", rescorer=rescorer)][:3] == [
        ("ن", 0.0), ("َ", 5.0), ("ش", 0.0)]
    assert g2p.ipa_lattice("نَشُوفَك")[1].candidates[0].cost == 0.0


@pytest.mark.parametrize("text, expected", [
    ("كتابж", ("ж",)),
    ("كِتَاب book", ("b", "o", "o", "k")),
    ("hello", ("h", "e", "l", "l", "o")),
    ("كِتَاب 123", ()),
    ("كتاب١٢٣", ()),
    ("१२ ж", ("ж",)),
    ("كِتَاب، ماذا؟", ()),
    ("كتاب!", ()),
    ("كِتَاب😀", ("😀",)),
    ("a-b كتاب", ("a", "b")),
    ("كتاب", ()),
])
def test_unmapped_equals_legacy_unknown_tokens(text, expected):
    from orthography2ipa.phonetok import TokenKind
    legacy = tuple(t.grapheme for t in PhonetokTokenizer(get("ar")).tokenize(text)
                   if t.kind is TokenKind.UNKNOWN)
    assert legacy == expected
    assert G2P("ar").unmapped(text) == expected
