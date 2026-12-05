"""Strict xfails for open rule issues, and controls for the words that are right today.

Each xfail names its issue and turns into a failure (strict XPASS) once the
rule is fixed; the fix PR then removes the marker. The expected forms come
from the sources that the issues quote:

* #3062, fr-FR word-final ai: TLFi VRAI [vʀε]; Martinon 1913 p. 80 "Mai
  prononcé mé est tout à fait suranné, et aussi incorrect que vrai prononcé
  vré"; Martinon p. 79 keeps the closed vowel in j'ai; TLFi GEAI [ʒε].
* #3063, fr-CA liaison in "premier enfant": OQLF, "La liaison est aussi
  obligatoire, dans le groupe nominal, entre le nom et l'adjectif qui le
  précède. Le couple attend son premier enfant."

#3058 (kab), #3059 (da) and #3066 (pt-BR) have no test: the evidence in each
issue does not fix one expected form. #3050 and #3051 name rules that dev does
not have yet.
"""
import pytest

from orthography2ipa import G2P
from orthography2ipa.registry import get
from orthography2ipa.sandhi import SandhiEngine


@pytest.mark.parametrize("word, expected", [
    ("vrai", "vʁɛ"),
    ("mai", "mɛ"),
    ("balai", "balɛ"),
    ("délai", "delɛ"),
    ("essai", "esɛ"),
])
@pytest.mark.xfail(
    strict=True,
    reason="https://github.com/TigreGotico/orthography2ipa/issues/3062: "
           "fr-FR reads word-final ai as [e]; TLFi and Martinon give [ɛ]",
)
def test_fr_final_ai_is_open_by_default(word, expected):
    assert G2P("fr-FR").transcribe(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("j'ai", "ʒe"),
    ("quai", "ke"),
    ("gai", "ɡe"),
    ("geai", "ʒɛ"),
])
def test_fr_final_ai_lexical_words_control(word, expected):
    assert G2P("fr-FR").transcribe(word) == expected


@pytest.mark.xfail(
    strict=True,
    reason="https://github.com/TigreGotico/orthography2ipa/issues/3063: "
           "fr-CA FR_LIAISON_R is optional; OQLF lists premier enfant as obligatory",
)
def test_fr_ca_premier_enfant_liaison_is_obligatory():
    engine = SandhiEngine(get("fr-CA").sandhi_rules)
    linked = engine.apply(["pʁəmjɛʁ", "ɑ̃fã"], obligatory_only=True, pausal=[False, False])
    assert linked == ["pʁəmjɛʁ‿", "ɑ̃fã"]


def test_fr_ca_premier_enfant_default_output_is_linked_control():
    assert G2P("fr-CA").transcribe("premier enfant") == "pʁəmjɛʁ‿ɑ̃fã"


@pytest.mark.parametrize("word, expected", [
    ("sentir", "ˈsentir"),
    ("vendon", "ˈvendon"),
])
def test_it_apocopes_keep_the_close_vowel_control(word, expected):
    assert G2P("it-IT").transcribe(word) == expected
