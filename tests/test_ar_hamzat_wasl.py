"""Hamzat al-waṣl elides after a vowel-final word (Wright 1896, I §§18-19, pp. 19-20).

The gold strips the glottal stop and the prothetic vowel by hand from the
standalone form of each waṣl word, as Wright's ``raʔaitu 'bnaka`` does.
"""
import pytest

from orthography2ipa.g2p import G2P
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter

CASES = [
    # forms VII-X: masdar, perfect, imperative
    ("فِي اسْتِقْبَال", "fiː stiqˈbaːl"),
    ("فِي ٱسْتِقْبَالِ", "fiː stiqˈbaːli"),
    ("هُوَ انْهَزَمَ", "ˈhuwa nˈhazama"),
    # form I imperatives
    ("قَالَ اسْمَعْ", "ˈqaːla ˈsmaʕ"),
    ("قَالَ اُكْتُبْ", "ˈqaːla ˈktub"),
    # the waṣl nouns ibn, ism, imraʔa
    ("رَأَيْتُ ابْنَكَ", "raˈʔajtu ˈbnaka"),
    ("هُوَ ابْنُ", "ˈhuwa ˈbnu"),
    ("قَالَ اسْمُهُ", "ˈqaːla ˈsmuhu"),
    ("هِيَ امْرَأَةٌ", "ˈhija mˈraʔatun"),
    # the article keeps its own rule
    ("فِي الْبَيْتِ", "fiː lˈbajti"),
    # utterance-initial: ʔ and the vowel stay
    ("اِسْتِقْبَال", "ʔistiqˈbaːl"),
    ("اِبْنُ", "ˈʔibnu"),
    # hamzat qaṭʿ never elides
    ("هُوَ أَمِيرٌ", "ˈhuwa ʔaˈmiːrun"),
    ("هُوَ إِيمَانٌ", "ˈhuwa ʔiːˈmaːnun"),
    # a consonant-final word does not take this rule
    ("مِنْ اسْتِقْبَال", "ˈmin ʔistiqˈbaːl"),
    # undiacritized: a bare alif is often an unwritten hamza seat, so ʔ stays
    ("هو احمد", "ˈhuː ˈʔiħmd"),
    ("في امريكا", "ˈfiː ˈʔimrjkaː"),
    ("هي اسرائيل", "ˈhiː ʔisˈraːʔjl"),
    ("انا امي", "ˈʔinaː ˈʔimiː"),
    ("هو اكبر", "ˈhuː ˈʔikbr"),
]


@pytest.fixture(scope="module")
def g2p():
    return G2P("ar")


@pytest.fixture(scope="module")
def interpreter():
    return Interpreter(layout.encode(build_ir("ar")))


@pytest.mark.parametrize("text, expected", CASES)
def test_wasl_elides_after_a_vowel(g2p, text, expected):
    assert g2p.transcribe(text) == expected


@pytest.mark.parametrize("text, expected", CASES)
def test_the_ir_interpreter_agrees(interpreter, text, expected):
    assert interpreter.transcribe(text) == expected
