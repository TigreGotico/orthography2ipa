"""``G2P.ipa_lattice`` (rescorer, stress context) and ``G2P.unmapped``.

The expected slot tops come from an implementation of the table lattice that
shares no code with the IR interpreter. ``-`` is a silent slot.
"""
import pytest

from orthography2ipa import G2P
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


def tops(slots):
    return " ".join(s.top.ipa or "-" for s in slots)


AR_TOPS = {
    "الإِيميل": "al ʔiː m j l",
    "بُكْرَا": "b u k - r aː",
    "أَخَلِّص": "ʔa x a l l i sˤ",
    "نْدِير": "n - d iː r",
    "رَنِّيت": "r a n n iː t",
    "قَعَدْنَا": "q a ʕ a d - n aː",
    "الشُّغِل": "aʃʃ u ɣ i l",
    "وِالخَصْم": "wil x a sˤ - m",
    "اسْمَع": "ʔ s - m a ʕ",
    "الْمَطْبَخ": "al - m a tˤ - b a x",
    "وَاحِد": "waː ħ i d",
    "الدَّوَام": "add awaː m",
    "مْلِيح": "m - l iː ħ",
    "نَشُوفَك": "n a ʃ uː f a k",
    "عَن": "ʕ a n",
    "أُمِّي": "ʔu m m iː",
    "أَصَلِّحُه": "ʔa sˤ a l l i ħ u h",
    "جْدِيدَة": "dʒ - d iː d a",
    "شْوَيَّة": "ʃ w ajj a",
    "مَرَّة": "m a r r a",
}

AR_RESCORED_TOPS = {
    "الإِيميل": "al ʔiː m j l",
    "بُكْرَا": "b u k r aː",
    "أَخَلِّص": "ʔa x a l l i sˤ",
    "نْدِير": "n d iː r",
    "رَنِّيت": "r a n n iː t",
    "قَعَدْنَا": "q a ʕ a d n aː",
    "الشُّغِل": "aʃʃ u ɣ i l",
    "وِالخَصْم": "wil x a sˤ m",
    "اسْمَع": "ʔ s m a ʕ",
    "الْمَطْبَخ": "al m a tˤ b a x",
    "وَاحِد": "waː ħ i d",
    "الدَّوَام": "add awaː m",
    "مْلِيح": "m l iː ħ",
    "نَشُوفَك": "n a ʃ uː f a k",
    "عَن": "ʕ a n",
    "أُمِّي": "ʔu m m iː",
    "أَصَلِّحُه": "ʔa sˤ a l l i ħ u h",
    "جْدِيدَة": "dʒ d iː d a",
    "شْوَيَّة": "ʃ w ajj a",
    "مَرَّة": "m a r r a",
}

AR_ALLOPHONE_TOPS = {
    "الإِيميل": "al ʔiː m j l",
    "بُكْرَا": "b u k r aː",
    "أَخَلِّص": "ʔa x a l l ɪ sˤ",
    "نْدِير": "n d iː r",
    "رَنِّيت": "r a n n iː t",
    "قَعَدْنَا": "q a ʕ a d n aː",
    "الشُّغِل": "aʃʃ u ɣ i l",
    "وِالخَصْم": "wil x ɑ sˤ m",
    "اسْمَع": "ʔi s m a ʕ",
    "الْمَطْبَخ": "al m ɑ tˤ b a x",
    "وَاحِد": "waː ħ i d",
    "الدَّوَام": "add awaː m",
    "مْلِيح": "m l iː ħ",
    "نَشُوفَك": "n a ʃ uː f a k",
    "عَن": "ʕ a n",
    "أُمِّي": "ʔu m m iː",
    "أَصَلِّحُه": "ʔɑ sˤ ɑ l l i ħ u h",
    "جْدِيدَة": "dʒ d iː d a",
    "شْوَيَّة": "ʃ w ajj a",
    "مَرَّة": "m a r r a",
}

PT_RU_TOPS = {
    ("pt-PT", "exame"): "e ʃ a m ɨ",
    ("pt-PT", "telefone"): "t e l e f o n ɨ",
    ("pt-PT", "hoje"): "- o ʒ ɨ",
    ("pt-PT", "queijo"): "k ej ʒ u",
    ("pt-PT", "português"): "p o ɾ t u ɡ e ʃ",
    ("pt-PT", "amanhã"): "a m a ɲ ɐ̃",
    ("pt-PT", "caminhão"): "k a m i ɲ ɐ̃w̃",
    ("pt-PT", "ninguém"): "n i ̃ ɡ ɛ ̃",
    ("pt-PT", "quando"): "kw a ̃ d u",
    ("pt-PT", "futebol"): "f u t e b o l",
    ("ru", "молоко"): "m o ɫ o k o",
    ("ru", "город"): "ɡ o r o t",
    ("ru", "сегодня"): "s je ɡ o d n ja",
    ("ru", "хорошо"): "x o r o ʂ o",
    ("ru", "что"): "tɕ t o",
    ("ru", "вода"): "v o d a",
    ("ru", "собака"): "s o b a k a",
    ("ru", "привет"): "p r i v je t",
    ("ru", "здравствуйте"): "z d r a v s t v u j t je",
    ("ru", "человек"): "tɕ je ɫ o v je k",
}


class DropSilentAndPromoteBeforeShin(LatticeRescorer):
    """Deletes slots that sound nothing; costs a slot 5.0 when a shin follows."""

    def rescore(self, slot, context):
        if all(c.ipa == "" for c in slot.candidates):
            return []
        nxt = context.next_slot
        if nxt is not None and nxt.grapheme == "ش":
            return [Candidate(c.ipa, c.cost + 5.0) for c in slot.candidates]
        return slot.candidates


# The lattice before allophony: arbtok runs its own allophone rescorer, so it
# builds G2P with apply_allophony=False.
@pytest.mark.parametrize("word", AR_WORDS)
def test_ar_lattice_tops(word):
    assert tops(G2P("ar", apply_allophony=False).ipa_lattice(word)) == AR_TOPS[word]


@pytest.mark.parametrize("lang, word", list(PT_RU_TOPS))
def test_lattice_tops_without_stress_context(lang, word):
    g2p = G2P(lang, apply_allophony=False)
    assert tops(g2p.ipa_lattice(word, stress_context=False)) == PT_RU_TOPS[lang, word]


def test_stress_context_reduces_the_unstressed_vowel():
    g2p = G2P("ru", apply_allophony=False)
    top = lambda slots: [s.candidates[0].ipa for s in slots]  # noqa: E731
    assert top(g2p.ipa_lattice("город")) == ["ɡ", "o", "r", "ə", "t"]
    assert top(g2p.ipa_lattice("город", stress_context=False)) == ["ɡ", "o", "r", "o", "t"]


@pytest.mark.parametrize("word", AR_WORDS)
def test_rescored_lattice_tops(word):
    got = G2P("ar", apply_allophony=False).ipa_lattice(word, rescorer=[DropSilentAndPromoteBeforeShin()])
    assert tops(got) == AR_RESCORED_TOPS[word]


@pytest.mark.parametrize("word", AR_WORDS)
def test_pipeline_rescorer_runs_before_the_allophony(word):
    g2p = G2P("ar", pipeline=Pipeline(rescore=[DropSilentAndPromoteBeforeShin()]))
    assert tops(g2p.ipa_lattice(word, stress_context=False)) == AR_ALLOPHONE_TOPS[word]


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
def test_unmapped(text, expected):
    assert G2P("ar").unmapped(text) == expected
