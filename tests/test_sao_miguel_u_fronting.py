"""São Miguel fronts stressed /u/ spelled ⟨u⟩, oral or nasal, simple or in ⟨ui⟩; unstressed /u/ stays [u].

Silva (2008: 3): "the stressed front rounded vowels [y]". Vasconcellos (1890), "Dialectos açoreanos",
Revista Lusitana II, §1, p. 292 (nasal, diphthong); the [u] from ⟨o⟩ stays back, §3, p. 293.
"""
import pytest

import orthography2ipa as o2i


@pytest.mark.parametrize("word, ipa", [
    ("fui", "ˈfyj"),
    ("uivo", "ˈyjvu"),
    ("cuidado", "kujˈdadu"),
    ("mundo", "ˈmỹdu"),
    ("muito", "ˈmỹj̃tu"),
    ("um", "ˈỹ"),
    ("uns", "ˈỹʒ"),
    ("fumar", "fuˈmaɾ"),
    ("tu", "ˈty"),
    ("azul", "ɐˈzyɫ"),
    ("tudo", "ˈtydu"),
    ("corredor", "kuʁɨˈdoɾ"),
    ("do", "du"),
])
def test_sao_miguel_u(word, ipa):
    assert o2i.transcribe(word, "pt-PT-x-sao-miguel") == ipa
