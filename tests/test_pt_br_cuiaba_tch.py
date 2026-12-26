"""Cuiabá Portuguese reads ⟨tch⟩ as one affricate, not as [t] plus [t͡ʃ].

pt.wiktionary gives tchau as "/tʃaʊ/". CUIABA_AFFRIC_SH makes an onset ⟨ch⟩
the affricate [t͡ʃ] (Almeida 2004: 155, "[tSe»ga] chegar"). ⟨tch⟩ is one
grapheme of pt-BR, so the ⟨t⟩ adds no second stop.
"""
import pytest

from orthography2ipa import transcribe


def test_tchau_has_one_affricate():
    assert transcribe("tchau", "pt-BR-x-cuiaba") == "ˈt͡ʃaw"


@pytest.mark.parametrize("word, onset", [("chegar", "t͡ʃe"), ("chave", "t͡ʃa")])
def test_a_ch_without_t_stays_the_affricate(word, onset):
    assert transcribe(word, "pt-BR-x-cuiaba").lstrip("ˈ").startswith(onset)


def test_cuiaba_writes_tchau_as_pt_br_does():
    assert transcribe("tchau", "pt-BR-x-cuiaba") == transcribe("tchau", "pt-BR")
