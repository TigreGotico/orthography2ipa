"""São Miguel fronts every /u/ spelled ⟨u⟩: stressed or not, oral or nasal, simple or in a diphthong.

Vasconcellos (1890), "Dialectos açoreanos", Revista Lusitana II, §1, p. 292; the [u] from ⟨o⟩ stays back, §3, p. 295.
"""
import pytest

import orthography2ipa as o2i


@pytest.mark.parametrize("word, ipa", [
    ("fui", "ˈfyj"),
    ("cuidado", "kyjˈdadu"),
    ("muito", "ˈmỹj̃tu"),
    ("um", "ˈỹ"),
    ("uns", "ˈỹʒ"),
    ("fumar", "fyˈmaɾ"),
    ("tu", "ˈty"),
    ("azul", "ɐˈzyɫ"),
    ("tudo", "ˈtydu"),
    ("corredor", "kuʁɨˈdoɾ"),
    ("do", "du"),
])
def test_sao_miguel_u(word, ipa):
    assert o2i.transcribe(word, "pt-PT-x-sao-miguel") == ipa
