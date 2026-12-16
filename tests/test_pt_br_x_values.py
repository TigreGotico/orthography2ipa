"""The values of ⟨x⟩ in Brazilian Portuguese: [ks], [s], [z] and [ʃ].

Foigel & Roos (2021: 25-27, 31-32) list the contexts of each value: [ks] for a
final ⟨x⟩ (tórax, box), for the endings -exo and -ixo (reflexo, anexo, prefixo,
sufixo), for ⟨ox⟩ before a vowel (oxigênio, oxidar, oxítona) and for táxi and
fluxo; [s] for próximo, máximo, aproximar and auxílio; [ʃ] for mexer and
México. The value of ⟨x⟩ in each other word is the one that every reading of
the word in WikiPron por_latn_bz_broad has. The other phones of each expected
form are the output of the spec.
"""
import pytest

from orthography2ipa import G2P, transcribe


@pytest.fixture(scope="module")
def g2p():
    return G2P("pt-BR")


@pytest.mark.parametrize("word,expected", [
    ("sexo", "ˈsɛksu"),
    ("anexo", "aˈnɛksu"),
    ("complexo", "kõˈplɛksu"),
    ("reflexo", "ʁeˈflɛksu"),
    ("nexo", "ˈnɛksu"),
    ("convexo", "kõˈvɛksu"),
    ("conexão", "konekˈsɐ̃w̃"),
    ("flexível", "flekˈsivew"),
    ("léxico", "ˈlɛksiku"),
    ("sexual", "seksuˈaw"),
    ("anexar", "anekˈsaɾ"),
    ("complexidade", "kõpleksiˈdad͡ʒi"),
])
def test_x_between_e_and_a_vowel_is_ks(g2p, word, expected):
    """Sexo, anexo: [ks], and the stressed ⟨e⟩ before it is open."""
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("oxigênio", "oksiˈʒẽniu"),
    ("tóxico", "ˈtɔksiku"),
    ("óxido", "ˈɔksidu"),
    ("paradoxo", "paɾaˈdɔksu"),
    ("ortodoxo", "oɾtoˈdɔksu"),
    ("boxe", "ˈbɔksi"),
    ("oxidar", "oksiˈdaɾ"),
    ("oxítona", "okˈsitonɐ"),
    ("paroxítona", "paɾokˈsitonɐ"),
    ("toxina", "tokˈsĩnɐ"),
])
def test_x_between_o_and_a_vowel_is_ks(g2p, word, expected):
    """Oxigênio, tóxico: [ks], and the stressed ⟨o⟩ before it is open."""
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("táxi", "ˈtaksi"),
    ("axila", "akˈsilɐ"),
    ("maxilar", "maksiˈlaɾ"),
    ("galáxia", "ɡaˈlaksiɐ"),
    ("ataxia", "atakˈsiɐ"),
    ("taxista", "takˈsistɐ"),
])
def test_x_between_a_and_i_is_ks(g2p, word, expected):
    """Táxi, axila."""
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("fixo", "ˈfiksu"),
    ("fixar", "fikˈsaɾ"),
    ("prefixo", "pɾeˈfiksu"),
    ("sufixo", "suˈfiksu"),
    ("fluxo", "ˈfluksu"),
    ("prolixo", "pɾoˈliksu"),
    ("saxofone", "saksoˈfõni"),
    ("taxonomia", "taksonoˈmiɐ"),
    ("marxismo", "maɾkˈsizmu"),
    ("pixel", "pikˈsɛw"),
    ("hidróxido", "iˈdɾɔksidu"),
    ("sintaxema", "sĩtakˈsẽmɐ"),
])
def test_x_of_the_listed_stems_is_ks(g2p, word, expected):
    """Fixo, fluxo, prolixo."""
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("tórax", "ˈtɔɾɐks"),
    ("látex", "ˈlateks"),
    ("fênix", "ˈfẽniks"),
    ("box", "ˈbɔks"),
    ("xerox", "ʃeˈɾɔks"),
    ("fax", "ˈfaks"),
    ("durex", "duˈɾɛks"),
])
def test_final_x_is_ks(g2p, word, expected):
    """Tórax, box."""
    assert g2p.transcribe_word(word) == expected


def test_the_final_x_of_coccix_is_the_coda_sibilant(g2p):
    """No WikiPron reading of cóccix ends in [siks]; four of five end in [sis] or [siʃ]."""
    assert g2p.transcribe_word("cóccix") == "ˈkɔkisis"
    assert G2P("pt-BR-x-rj").transcribe_word("cóccix") == "ˈkɔkisiʃ"


def test_the_lone_letter_x_keeps_its_reading(g2p):
    assert g2p.transcribe_word("x") == "ˈʃ"


@pytest.mark.parametrize("word,expected", [
    ("próximo", "ˈpɾɔsimu"),
    ("aproximar", "apɾosiˈmaɾ"),
    ("máximo", "ˈmasimu"),
    ("máxima", "ˈmasimɐ"),
    ("auxílio", "awˈsiliu"),
    ("auxiliar", "awsiliˈaɾ"),
    ("sintaxe", "sĩˈtasi"),
    ("trouxe", "ˈtɾowsi"),
])
def test_x_of_the_listed_stems_is_s(g2p, word, expected):
    """Próximo, máximo, auxílio."""
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("inexistente", "inezisˈtẽt͡ʃi"),
    ("coexistir", "koezisˈt͡ʃiɾ"),
    ("preexistente", "pɾeezisˈtẽt͡ʃi"),
    ("reexaminar", "ʁeezamiˈnaɾ"),
    ("inexato", "ineˈzatu"),
    ("autoexame", "awtoeˈzɐ̃mi"),
    ("exame", "eˈzɐ̃mi"),
    ("exato", "eˈzatu"),
    ("êxito", "ˈezitu"),
])
def test_ex_before_a_vowel_is_z_after_a_prefix(g2p, word, expected):
    """Inexistente, autoexame; exame is the word-initial rule."""
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("lixo", "ˈliʃu"),
    ("luxo", "ˈluʃu"),
    ("peixe", "ˈpejʃi"),
    ("caixa", "ˈkajʃɐ"),
    ("baixo", "ˈbajʃu"),
    ("deixar", "dejˈʃaɾ"),
    ("xícara", "ˈʃikaɾɐ"),
    ("abacaxi", "abakaˈʃi"),
    ("faxina", "faˈʃĩnɐ"),
    ("mexer", "meˈʃeɾ"),
    ("México", "ˈmɛʃiku"),
    ("vexame", "veˈʃɐ̃mi"),
    ("bexiga", "beˈʃiɡɐ"),
    ("texugo", "teˈʃuɡu"),
    ("roxo", "ˈʁoʃu"),
    ("coxa", "ˈkoʃɐ"),
    ("coxinha", "koˈʃĩɲɐ"),
    ("oxalá", "oʃaˈla"),
    ("taxa", "ˈtaʃɐ"),
    ("graxa", "ˈɡɾaʃɐ"),
    ("bruxa", "ˈbɾuʃɐ"),
    ("puxar", "puˈʃaɾ"),
    ("enxada", "ĩˈʃadɐ"),
    ("frouxo", "ˈfɾowʃu"),
    ("maxixe", "maˈʃiʃi"),
    ("xaxim", "ʃaˈʃĩ"),
    ("oxe", "ˈoʃi"),
    ("poxa", "ˈpoʃɐ"),
    ("Oxum", "oˈʃũ"),
    ("Oxóssi", "oˈʃɔsi"),
])
def test_x_stays_palatal(g2p, word, expected):
    """The closed set of words with [ʃ], and the contexts with no rule."""
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("texto", "ˈtestu"),
    ("explicar", "espliˈkaɾ"),
    ("experiência", "espeɾiˈẽsiɐ"),
    ("excelente", "eseˈlẽt͡ʃi"),
    ("exceto", "eˈsetu"),
])
def test_x_before_a_consonant_does_not_change(g2p, word, expected):
    """Texto, excelente."""
    assert g2p.transcribe_word(word) == expected


def test_sentence():
    assert transcribe("O próximo táxi leva o anexo ao complexo.", "pt-BR") == (
        "u ˈpɾɔsimu ˈtaksi ˈlevɐ u aˈnɛksu au kõˈplɛksu"
    )


@pytest.mark.parametrize("code", [
    "pt-BR-x-sp", "pt-BR-x-rj", "pt-BR-x-mg", "pt-BR-x-bahia", "pt-BR-x-recife",
    "pt-BR-x-sul", "pt-BR-x-pr", "pt-BR-x-floripa",
])
def test_lects_inherit_the_values(code):
    g = G2P(code)
    assert g.transcribe_word("próximo") == "ˈpɾɔsimu"
    assert g.transcribe_word("fixo") == "ˈfiksu"
    assert g.transcribe_word("sexo") == "ˈsɛksu"
    assert g.transcribe_word("lixo") == "ˈliʃu"
