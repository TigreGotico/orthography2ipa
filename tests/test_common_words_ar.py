"""Waṣl alif after wa-/fa-, silent guarding alif, and ىً read -an.

Rules: Wright 1896, A Grammar of the Arabic Language, vol. I, §7 rem. a (p. 11),
§8 rem. a (p. 12), §19 (c) (p. 19), §20 (a) (p. 21). The gold is derived by hand
from those rules; the stress mark follows the spec's quantity-sensitive stress.
"""
import pytest

from orthography2ipa.g2p import G2P

CASES = [
    # waṣl alif after the proclitic wa-/fa-: silent, adds no length
    ("وَاسْمُهُ", "ˈwasmuhu"),
    ("فَاسْتَقْبَلَ", "fasˈtaqbala"),
    ("فَاضْطَرَبَ", "fɑdˤˈtˤɑraba"),  # short and backed before an emphatic
    # guarding alif after the final wāw of a plural verb
    ("دَعَوْا", "ˈdaʕaw"),
    # alif maqṣūra with tanwīn fatḥ is read -an
    ("هُدىً", "ˈhudan"),
    # controls
    ("اسْمُهُ", "ˈʔismuhu"),  # after a pause the waṣl alif is read ʔi
    ("وَادٍ", "ˈwaːdin"),  # a real long ā after wa-
    # pausal forms: the sukūn is word-final, so the ā belongs to the stem
    ("وَادْ", "ˈwaːd"),
    ("فَازْ", "ˈfaːz"),
    ("كَتَبُوا", "ˈkatabuː"),
    ("وَانْكَسَرَ", "wanˈkasara"),  # form VII
    ("وَابْنُهُ", "ˈwabnuhu"),  # ibn
    ("طَوِيل", "tˤɑˈwiːl"),  # the guarding-alif rule leaves awi whole
]


@pytest.fixture(scope="module")
def g2p():
    return G2P("ar")


@pytest.mark.parametrize("text, expected", CASES)
def test_common_word(g2p, text, expected):
    assert g2p.transcribe(text) == expected


@pytest.mark.parametrize("text, expected", [
    ("فَاسْتَقْبَلَ", "fasˈtaqbala"),
    ("فَاضْطَرَبَ", "fɑɮˤˈtˤɑraba"),
    ("فَازْ", "ˈfaːz"),
])
def test_wasl_alif_after_fa_in_classical_arabic(text, expected):
    assert G2P("arb").transcribe(text) == expected


@pytest.mark.parametrize("lang, text, expected", [
    ("apc", "فَاهْمَة", "ˈfaːhma"),
    ("afb", "وَاقْفَة", "ˈwaːɡfa"),
])
def test_a_dialect_participle_keeps_its_long_vowel(lang, text, expected):
    assert G2P(lang).transcribe(text) == expected


@pytest.mark.parametrize("lang", ["ar", "arz-EG", "apc", "afb", "ars-SA", "ary-MA"])
@pytest.mark.parametrize("text, expected", [
    ("وَاسْطَة", "ˈwaːstˤɑ"),  # a noun: ⟨ط⟩ after a plain ⟨س⟩ is no form VIII
    ("فَانْ", "ˈfaːn"),  # pausal: no consonant after the ⟨ن⟩
    ("وَاصْطَفَى", "ˈwasˤtˤɑfaː"),  # form VIII after ⟨ص⟩; light penult, so the stress falls on the antepenult
])
def test_wasl_controls(lang, text, expected):
    assert G2P(lang).transcribe(text) == expected


@pytest.mark.xfail(strict=True, reason="the rule reads three slots past the alif and cannot see the vowel of the fourth")
@pytest.mark.parametrize("text, expected", [("فَانْلَة", "ˈfaːnla"), ("فَارْتْ", "ˈfaːrt")])
def test_wasl_lookalikes_beyond_the_rule_window(text, expected):
    assert G2P("ar").transcribe(text) == expected
