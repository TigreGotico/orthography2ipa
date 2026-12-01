"""pt-PT pretonic ⟨e⟩ before a vowel is the glide [j] (PT_PRETONIC_E_GLIDE).

Gold forms follow Mateus & d'Andrade 1998 §1.3 ex. (8) and §1.5 ex. (17)
(passear pas[j]ar, areal ar[j]al) and Cruz-Ferreira 1999: 128 (real [ʁi̯al]).
A post-tonic ⟨e⟩ before a vowel has no source for the glide and keeps [ɨ].
"""
import unicodedata

import pytest

from orthography2ipa.g2p import G2P


def _t(word):
    return unicodedata.normalize("NFC", G2P("pt-PT").transcribe(word))


@pytest.mark.parametrize("word, ipa", [
    ("geométrico", "ʒjuˈmɛtɾiku"),
    ("neologia", "njuluˈʒiɐ"),
    ("teosófico", "tjuˈzɔfiku"),
    ("reencaixar", "ʁjẽkajˈʃaɾ"),
    ("realeza", "ʁjɐˈlezɐ"),
    ("passear", "pɐˈsjaɾ"),
    ("areal", "ɐˈɾjaɫ"),
    ("leão", "ˈljɐ̃w̃"),
    ("leões", "ˈljõj̃ʃ"),
    ("peão", "ˈpjɐ̃w̃"),
    ("Leonor", "ljuˈnoɾ"),
    ("preencher", "pɾjẽˈʃeɾ"),
])
def test_pretonic_e_before_vowel_glides(word, ipa):
    assert _t(word) == unicodedata.normalize("NFC", ipa)


@pytest.mark.parametrize("word, ipa", [
    ("conteúdo", "kõˈtjudu"),
    ("peúga", "ˈpjuɡɐ"),
])
def test_glide_before_accented_u(word, ipa):
    """Infopédia (TigreGotico/infopedia-pt-ipa) writes the glide before ⟨ú⟩."""
    assert _t(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("cítreo", "ˈsitɾɨu"),
    ("área", "ˈaɾɨɐ"),
    ("reestruturar", "ʁɨɨʃtɾutuˈɾaɾ"),
    ("reeleger", "ʁɨɨlɨˈʒeɾ"),
])
def test_e_keeps_schwa_after_stress_or_before_schwa(word, ipa):
    assert _t(word) == ipa


@pytest.mark.parametrize("code", ["pt-PT-x-braga", "pt-PT-x-porto"])
@pytest.mark.parametrize("word, ipa", [
    ("Geórgia", "ʒɨˈwɔɾʒiɐ"),
    ("teosófico", "tjuˈzwɔfiku"),
    ("leão", "ˈljɐ̃w̃"),
])
def test_northern_glide_does_not_stack_on_the_onglide(code, word, ipa):
    got = unicodedata.normalize("NFC", G2P(code).transcribe(word))
    assert got == unicodedata.normalize("NFC", ipa)
