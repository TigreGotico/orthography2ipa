"""The values of ⟨x⟩ in European Portuguese, the vowel before it, a word-initial ⟨s⟩ before a consonant, and ⟨ph⟩.

Each expected form of an ⟨x⟩ word is a reading of the word in the Infopédia rows
of the unified pronunciation lexicon (TigreGotico/portuguese-unified-pronunciation-lexicon,
revision 23898e1437dc77e84681bb7ce5580a9b3e2d04ba), mapped to the symbols of the spec.
Portal da Língua Portuguesa prints ku.nɛk.sˈɐ̃w (conexão), flɛk.sˈi.vɛɫ (flexível),
ɐ.pɾɔ.si.mˈaɾ (aproximar) and i.zˈɐ.mɨ (exame). Freitas & Rodrigues (2003: 64) give
the [s] of stop, stress and snob. Priberam respells smartphone as |smartfóne|.
"""
import json
from pathlib import Path

import pytest

from orthography2ipa import G2P
from orthography2ipa.pipeline import Pipeline

SPEC = json.loads((Path(__file__).parent.parent / "orthography2ipa" / "data" / "pt-PT.json").read_text(encoding="utf-8"))
RULES = {r["id"]: r for r in SPEC["allophone_rules"]}


@pytest.fixture(scope="module")
def g2p():
    return G2P("pt-PT", pipeline=Pipeline(lexicon={}))


@pytest.mark.parametrize("word,expected", [
    ("conexão", "kunɛkˈsɐ̃w̃"),
    ("flexível", "flɛkˈsivɛɫ"),
    ("inflexível", "ĩflɛkˈsivɛɫ"),
    ("anexar", "ɐnɛkˈsaɾ"),
    ("reflexão", "ʁɨflɛkˈsɐ̃w̃"),
    ("flexão", "flɛkˈsɐ̃w̃"),
    ("genuflexão", "ʒɨnuflɛkˈsɐ̃w̃"),
    ("complexidade", "kõplɛksiˈdadɨ"),
    ("indexar", "ĩdɛkˈsaɾ"),
    ("perplexo", "pɨɾˈplɛksu"),
    ("amplexo", "ɐ̃ˈplɛksu"),
])
def test_x_between_e_and_a_vowel_is_ks_and_the_e_is_open(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("oxigenar", "ɔksiʒɨˈnaɾ"),
    ("paradoxal", "pɐɾɐdɔkˈsaɫ"),
    ("asfixia", "ɐʃfikˈsiɐ"),
    ("lexema", "lɛkˈsemɐ"),
    ("hidróxido", "iˈdɾɔksidu"),
    ("oxalato", "ɔksɐˈlatu"),
])
def test_x_is_ks_after_o_before_i_and_in_the_listed_stems(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("galáxia", "ɡɐˈlaksiɐ"),
    ("axial", "ɐkˈsjaɫ"),
    ("axioma", "ɐkˈsjɔmɐ"),
    ("taxímetro", "tɐkˈsimɨtɾu"),
])
def test_x_between_a_and_i_is_ks(g2p, word, expected):
    """Infopédia: galáxia ɡɐˈlaksjɐ, axial ɐˈksjaɫ. `abacaxi` and `faxina` keep [ʃ]."""
    assert g2p.transcribe_word(word) == expected


def test_faxina_keeps_the_palatal(g2p):
    assert g2p.transcribe_word("faxina") == "fɐˈʃinɐ"


@pytest.mark.parametrize("word,expected", [
    ("fax", "ˈfaks"),
    ("látex", "ˈlatɛks"),
    ("índex", "ˈĩdɛks"),
    ("córtex", "ˈkɔɾtɛks"),
    ("bórax", "ˈbɔɾɐks"),
])
def test_final_x_is_ks(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


def test_calix_keeps_the_palatal(g2p):
    assert g2p.transcribe_word("cálix") == "ˈkaliʃ"


@pytest.mark.parametrize("word,expected", [
    ("proximidade", "pɾɔsimiˈdadɨ"),
    ("aproximar", "ɐpɾɔsiˈmaɾ"),
    ("aproximação", "ɐpɾɔsimɐˈsɐ̃w̃"),
])
def test_the_unaccented_stem_of_proximo_has_s_and_an_open_o(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("exame", "iˈzɐmɨ"),
    ("existir", "iziʃˈtiɾ"),
    ("exato", "iˈzatu"),
    ("exemplo", "iˈzẽplu"),
    ("exercer", "izɨɾˈseɾ"),
    ("exército", "iˈzɛɾsitu"),
    ("executar", "izɨkuˈtaɾ"),
    ("exótico", "iˈzɔtiku"),
    ("exausto", "iˈzawʃtu"),
    ("exibir", "iziˈbiɾ"),
    ("exigir", "iziˈʒiɾ"),
])
def test_unstressed_initial_e_before_the_z_of_ex_is_i(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


def test_the_learned_element_exo_keeps_e(g2p):
    assert g2p.transcribe_word("exógeno") == "eˈzɔʒɨnu"


@pytest.mark.parametrize("word,expected", [
    ("hexágono", "ɛɡˈzaɡunu"),
    ("hexagonal", "ɛɡzɐɡuˈnaɫ"),
    ("hexâmetro", "ɛɡˈzɐmɨtɾu"),
])
def test_hex_before_a_vowel_is_gz(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("inexorável", "inɨzuˈɾavɛɫ"),
    ("inexistente", "inɨziʃˈtẽtɨ"),
    ("reexaminar", "ʁɨizɐmiˈnaɾ"),
])
def test_ex_after_a_prefix_is_z(g2p, word, expected):
    """The [z] is the dictionary value; the other phones are the output of the spec."""
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("lixo", "ˈliʃu"),
    ("mexer", "mɨˈʃeɾ"),
    ("baixo", "ˈbajʃu"),
    ("caixa", "ˈkajʃɐ"),
    ("bruxa", "ˈbɾuʃɐ"),
    ("luxo", "ˈluʃu"),
    ("faixa", "ˈfajʃɐ"),
    ("taxa", "ˈtaʃɐ"),
    ("bexiga", "bɨˈʃiɡɐ"),
    ("fixe", "ˈfiʃɨ"),
    ("abacaxi", "ɐbɐkɐˈʃi"),
    ("puxar", "puˈʃaɾ"),
    ("xadrez", "ʃɐˈdɾeʃ"),
    ("enxada", "ẽˈʃadɐ"),
])
def test_x_stays_palatal(g2p, word, expected):
    """Words that must not change."""
    assert g2p.transcribe_word(word) == expected


def test_intoxicar_keeps_the_palatal_and_has_an_open_o(g2p):
    """Infopédia prints intoxicar with [ʃ] first and [ks] second, and with [ɔ] in both."""
    assert g2p.transcribe_word("intoxicar") == "ĩtɔʃiˈkaɾ"


@pytest.mark.parametrize("word,expected", [
    ("stop", "ˈstɔp"),
    ("smog", "ˈsmɔɡ"),
    ("snobe", "ˈsnɔbɨ"),
    ("swing", "ˈswĩɡ"),
    ("smartphone", "smɐɾtˈfɔnɨ"),
    ("smartphones", "smɐɾtˈfɔnɨʃ"),
])
def test_initial_s_before_a_consonant_is_s(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("estar", "iʃˈtaɾ"),
    ("pasta", "ˈpaʃtɐ"),
    ("mesmo", "ˈmeʒmu"),
    ("show", "ˈʃɔw"),
])
def test_a_coda_s_and_sh_do_not_change(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


def test_initial_s_in_a_sentence(g2p):
    assert g2p.transcribe("dois smartphones") == "ˈdojʃ smɐɾtˈfɔnɨʃ"


@pytest.mark.parametrize("word,expected", [
    ("phishing", "ˈfiʃĩɡ"),
    ("phablet", "ˈfablɨt"),
])
def test_ph_is_f(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


def test_the_vowel_rules_leave_out_the_stems_that_the_x_rules_leave_out():
    """One pass cannot see the surface of ⟨x⟩, so the vowel rules repeat the exclusion lists."""
    e_x, o_x = RULES["PT_X_KS_AFTER_E"], RULES["PT_X_KS_AFTER_O"]
    e_v, o_v = RULES["PT_OPEN_E_BEFORE_X_KS"], RULES["PT_OPEN_O_BEFORE_X_KS"]
    assert set(e_x["word_contains_grapheme_not"]) <= set(e_v["word_contains_grapheme_not"])
    assert set(RULES["PT_X_PREFIX_EX_VOICED"]["word_contains_grapheme"]) <= set(e_v["word_contains_grapheme_not"])
    # rox and intoxic keep [ʃ] and the dictionary still has an open ⟨o⟩ in them
    assert set(o_x["word_contains_grapheme_not"]) - {"rox", "intoxic"} <= set(o_v["word_contains_grapheme_not"])


@pytest.mark.parametrize("code,word,expected", [
    ("pt-PT-x-lisbon", "exame", "iˈzɐmɨ"),
    ("pt-PT-x-lisbon", "conexão", "kunɛkˈsɐ̃w̃"),
    # Portal, Lisbon: sexo sˈɛksu, complexo kõplˈɛksu, telex tɛlˈɛks, fecho fˈɐʃu. [ks] is not a palatal.
    ("pt-PT-x-lisbon", "sexo", "ˈsɛksu"),
    ("pt-PT-x-lisbon", "complexo", "kõˈplɛksu"),
    ("pt-PT-x-lisbon", "telex", "tɨˈlɛks"),
    ("pt-PT-x-lisbon", "fecho", "ˈfɐʃu"),
    ("pt-PT-x-lisbon", "mexe", "ˈmɐʃɨ"),
    ("pt-AO", "conexão", "konɛkˈsɐ̃w̃"),
    ("pt-AO", "exame", "eˈzamɨ"),
    ("pt-AO", "coexistir", "koeziʃˈtiɾ"),
    ("pt-MZ", "exame", "eˈzame"),
    ("pt-TL", "exame", "eˈzame"),
    ("pt-CV", "conexão", None),
    ("kea", "conexão", None),
    ("kea", "stop", None),
])
def test_child_specs(code, word, expected):
    """Lisbon takes every rule. The Portal readings for Luanda, Maputo and Díli have the [ks]
    and the open vowel (konɛksˈɐ̃w) but keep [e] in exame. A spec with no source keeps [ʃ]."""
    out = G2P(code, pipeline=Pipeline(lexicon={})).transcribe_word(word)
    if expected is None:
        assert "ks" not in out and not out.replace("ˈ", "").startswith("s")
    else:
        assert out == expected
