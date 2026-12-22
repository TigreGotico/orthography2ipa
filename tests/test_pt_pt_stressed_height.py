"""pt-PT: the height of a stressed ⟨e o⟩ before a nasal consonant, in a hiatus, in the
regular plurals and in the forms of the strong perfect stems.

The expected vowels come from the Infopédia rows of the unified lexicon for the
headwords, from Cunha & Cintra (7th ed., pp. 85, 431-433) and Ciberdúvidas 37720 for
the verb forms, and from the spelling of the accented forms of the same tense.
"""
import pytest

from orthography2ipa import G2P
from orthography2ipa.pipeline import Pipeline


@pytest.fixture(scope="module")
def g2p():
    return G2P("pt-PT", pipeline=Pipeline(lexicon={}))


@pytest.mark.parametrize("word,expected", [
    ("pena", "ˈpenɐ"),
    ("penas", "ˈpenɐʃ"),
    ("antena", "ɐ̃ˈtenɐ"),
    ("cena", "ˈsenɐ"),
    ("quinzena", "kĩˈzenɐ"),
    ("pequeno", "pɨˈkenu"),
    ("sereno", "sɨˈɾenu"),
    ("problemas", "pɾuˈblemɐʃ"),
    ("zona", "ˈzonɐ"),
    ("zonas", "ˈzonɐʃ"),
    ("soma", "ˈsomɐ"),
    ("aroma", "ɐˈɾomɐ"),
    ("aromas", "ɐˈɾomɐʃ"),
    ("sono", "ˈsonu"),
    ("dono", "ˈdonu"),
    ("azeitonas", "ɐzejˈtonɐʃ"),
    ("poltrona", "poɫˈtɾonɐ"),
    ("maratona", "mɐɾɐˈtonɐ"),
])
def test_stressed_e_and_o_before_m_n_and_a_final_a_or_o_are_close(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("temos", "ˈtemuʃ"),
    ("podemos", "puˈdemuʃ"),
    ("queremos", "kɨˈɾemuʃ"),
    ("teremos", "tɨˈɾemuʃ"),
    ("comemos", "kuˈmemuʃ"),
    ("somos", "ˈsomuʃ"),
    ("fomos", "ˈfomuʃ"),
])
def test_the_first_person_plural_in_emos_and_omos_is_close(g2p, word, expected):
    """Ciberdúvidas 37720: «a vogal e é sempre fechada» in the regular -emos."""
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("pudemos", "puˈdɛmuʃ"),
    ("fizemos", "fiˈzɛmuʃ"),
    ("tivemos", "tiˈvɛmuʃ"),
    ("dissemos", "diˈsɛmuʃ"),
    ("quisemos", "kiˈzɛmuʃ"),
    ("demos", "ˈdɛmuʃ"),
])
def test_strong_preterites_in_emos_are_open(g2p, word, expected):
    """Ciberdúvidas 37720: pudemos «com [é] aberto»; C&C p. 85 obs. 3.ª for demos."""
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("funciona", "fũˈsjɔnɐ"),
    ("seleciona", "sɨlɨˈsjɔnɐ"),
    ("menciono", "mẽˈsjɔnu"),
    ("ordena", "ɔɾˈdɛnɐ"),
    ("ordenam", "ɔɾˈdɛnɐ̃w̃"),
    ("condena", "kõˈdɛnɐ"),
    ("telefona", "tɨlɨˈfɔnɐ"),
    ("abandona", "ɐbɐ̃ˈdɔnɐ"),
    ("retoma", "ʁɨˈtɔmɐ"),
])
def test_first_conjugation_verb_forms_before_a_nasal_keep_the_open_vowel(g2p, word, expected):
    """Infopédia toma ˈtɔmɐ; the Portugal readings of the English Wiktionary for the others."""
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("abandono", "ɐbɐ̃ˈdonu"),
    ("raiona", "ʁaˈjonɐ"),
])
def test_a_noun_next_to_those_verb_forms_is_close(g2p, word, expected):
    """Infopédia: abandono ɐbɐ̃ˈdonu, raiona ʀajˈonɐ."""
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("toma", "ˈtɔmɐ"),
    ("tomam", "ˈtɔmɐ̃w̃"),
    ("carbono", "kɐɾˈbɔnu"),
    ("cromo", "ˈkɾɔmu"),
    ("remo", "ˈʁɛmu"),
    ("telefone", "tɨlɨˈfɔnɨ"),
    ("fome", "ˈfɔmɨ"),
    ("come", "ˈkɔmɨ"),
    ("comem", "ˈkɔmɐ̃j̃"),
])
def test_open_words_and_the_context_before_a_final_e_do_not_change(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("nome", "ˈnomɨ"),
    ("nomes", "ˈnomɨʃ"),
    ("pronome", "pɾuˈnomɨ"),
])
def test_nome_is_close(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("pessoa", "pɨˈsoɐ"),
    ("pessoas", "pɨˈsoɐʃ"),
    ("boas", "ˈboɐʃ"),
    ("coroa", "kuˈɾoɐ"),
    ("lagoa", "lɐˈɡoɐ"),
    ("voo", "ˈvou"),
    ("voos", "ˈvouʃ"),
    ("enjoo", "ẽˈʒou"),
    ("voa", "ˈvoɐ"),
    ("magoam", "mɐˈɡoɐ̃w̃"),
    ("perdoe", "pɨɾˈdoɨ"),
])
def test_a_stressed_o_in_hiatus_is_close(g2p, word, expected):
    """C&C p. 85 obs. 5.ª (enjoo, voo) and p. 431 obs. 3.ª c (the verbs in -oar)."""
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("valores", "vɐˈloɾɨʃ"),
    ("flores", "ˈfloɾɨʃ"),
    ("cores", "ˈkoɾɨʃ"),
    ("utilizadores", "utilizɐˈdoɾɨʃ"),
    ("senhores", "sɨˈɲoɾɨʃ"),
    ("vezes", "ˈvezɨʃ"),
    ("meses", "ˈmezɨʃ"),
    ("portugueses", "puɾtuˈɡezɨʃ"),
    ("empresas", "ẽˈpɾezɐʃ"),
    ("mesas", "ˈmezɐʃ"),
    ("certezas", "sɨɾˈtezɐʃ"),
    ("risonhos", "ʁiˈzoɲuʃ"),
    ("vergonhas", "vɨɾˈɡoɲɐʃ"),
])
def test_a_regular_plural_keeps_the_close_vowel_of_the_singular(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("maiores", "maˈjɔɾɨʃ"),
    ("melhores", "mɨˈʎɔɾɨʃ"),
    ("chores", "ˈʃɔɾɨʃ"),
    ("teses", "ˈtɛzɨʃ"),
    ("pesas", "ˈpɛzɐʃ"),
    ("rezas", "ˈʁɛzɐʃ"),
])
def test_the_open_words_in_the_plural_endings_do_not_change(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("controlo", "kõˈtɾolu"),
    ("reembolso", "ʁjẽˈboɫsu"),
    ("composto", "kõˈpoʃtu"),
    ("concerto", "kõˈseɾtu"),
    ("endereço", "ẽdɨˈɾesu"),
    ("segredo", "sɨˈɡɾedu"),
    ("esquerdo", "iʃˈkeɾdu"),
    ("esquerda", "iʃˈkeɾdɐ"),
    ("governo", "ɡuˈveɾnu"),
    ("boca", "ˈbokɐ"),
    ("bocas", "ˈbokɐʃ"),
    ("agosto", "ɐˈɡoʃtu"),
    ("doce", "ˈdosɨ"),
    ("rede", "ˈʁedɨ"),
    ("caneta", "kɐˈnetɐ"),
    ("tapete", "tɐˈpetɨ"),
])
def test_a_noun_that_is_also_a_verb_form_has_the_reading_of_the_noun(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


def test_the_feminine_composta_keeps_the_open_vowel(g2p):
    """Infopédia: composta kõˈpɔʃtɐ."""
    assert g2p.transcribe_word("composta") == "kõˈpɔʃtɐ"


@pytest.mark.parametrize("word,expected", [
    ("eram", "ˈɛɾɐ̃w̃"),
    ("eras", "ˈɛɾɐʃ"),
    ("tiver", "tiˈvɛɾ"),
    ("estiver", "iʃtiˈvɛɾ"),
    ("quiser", "kiˈzɛɾ"),
    ("houver", "oˈvɛɾ"),
    ("fizer", "fiˈzɛɾ"),
    ("puder", "puˈdɛɾ"),
    ("velho", "ˈvɛʎu"),
    ("velhos", "ˈvɛʎuʃ"),
    ("velha", "ˈvɛʎɐ"),
])
def test_open_e_of_eram_the_strong_stems_and_velho(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("ter", "ˈteɾ"),
    ("fazer", "fɐˈzeɾ"),
    ("comer", "kuˈmeɾ"),
    ("espelho", "iʃˈpeʎu"),
    ("vermelho", "vɨɾˈmeʎu"),
    ("era", "ˈɛɾɐ"),
    ("menos", "ˈmenuʃ"),
    ("apenas", "ɐˈpenɐʃ"),
    ("homem", "ˈɔmɐ̃j̃"),
    ("semana", "sɨˈmɐnɐ"),
])
def test_words_that_must_not_change(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("fosse", "ˈfosɨ"),
    ("fosses", "ˈfosɨʃ"),
    ("fossem", "ˈfosɐ̃j̃"),
    ("foram", "ˈfoɾɐ̃w̃"),
    ("forem", "ˈfoɾɐ̃j̃"),
])
def test_the_stem_fo_of_ser_and_ir_is_close(g2p, word, expected):
    """C&C p. 87 rule 8.ª prints «fôsseis» with the circumflex accent."""
    assert g2p.transcribe_word(word) == expected


def test_the_adverb_fora_keeps_the_open_vowel(g2p):
    assert g2p.transcribe_word("fora") == "ˈfɔɾɐ"


@pytest.mark.parametrize("word,expected", [
    ("fixei", "fikˈsej"),
    ("fixem", "ˈfiksɐ̃j̃"),
    ("fixou", "fikˈso"),
    ("fixe", "ˈfiʃɨ"),
    ("fixes", "ˈfiʃɨʃ"),
])
def test_the_forms_of_fixar_keep_ks_and_the_word_fixe_keeps_the_palatal(g2p, word, expected):
    """Infopédia: fixar fiˈksar, fixe ˈfiʃ(ə)."""
    assert g2p.transcribe_word(word) == expected
