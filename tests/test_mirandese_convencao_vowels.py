"""Mirandese vowel values of the Convenção Ortográfica (Ferreira & Raposo 1999).

Each expected form combines values that the Convenção prints: the table of
letters and sounds (PDF pp. 9-11), the letters A, M, N and O (pp. 13-16),
"Grafia dos ditongos" with footnote 13 (p. 18) and "Acento" with footnote 19
(p. 20).
"""
import pytest

from orthography2ipa import G2P
from orthography2ipa.g2p import Pipeline

_G = {}


def ipa(word, code="mwl"):
    if code not in _G:
        _G[code] = G2P(code, pipeline=Pipeline(lexicon={}))
    return _G[code].transcribe(word)


@pytest.mark.parametrize("word, want", [
    # table: the i of tiêrra is [j], the ê of abiêspra is [e]; "O ditongo [je]" (p. 18)
    ("tiêrra", "ˈtjerɐ"), ("fiêrro", "ˈfjeru"), ("castiêlho", "kɐs̺ˈtjeʎu"),
    # table: the u of puôrta is [w], its o is [o]
    ("puôrta", "ˈpwoɾtɐ"), ("ruôda", "ˈrwoðɐ"),
])
def test_rising_diphthongs_are_je_and_wo(word, want):
    assert ipa(word) == want


@pytest.mark.parametrize("with_accent, plain", [
    ("tiêrra", "tierra"), ("puôrta", "puorta"), ("fuônte", "fuonte"),
    ("tiêmpo", "tiempo"), ("muôrte", "muorte"),
])
def test_the_spelling_with_no_circumflex_has_the_same_value(with_accent, plain):
    for code in ("mwl", "mwl-x-ifanes", "mwl-x-sendim"):
        assert ipa(with_accent, code) == ipa(plain, code)


@pytest.mark.parametrize("word, want", [
    # "estes ditongos são invariavelmente marcados ... tanto em sílaba oral como em nasal"
    ("tiêmpo", "ˈtjẽpu"), ("fuônte", "ˈfwõtɨ"), ("bien", "ˈbjẽ"), ("cien", "ˈs̻jẽ"),
])
def test_rising_diphthongs_before_a_nasal(word, want):
    assert ipa(word) == want


@pytest.mark.parametrize("word, want", [
    # table E: "[ɛ] sé, précio, rebés, més, mirandés"; table O: "[ɔ] abó"
    ("sé", "ˈs̺ɛ"), ("més", "ˈmɛs̺"), ("rebés", "rɨˈβɛs̺"), ("mirandés", "miɾɐ̃ˈdɛs̺"),
    ("abó", "ɐˈβɔ"), ("nó", "ˈnɔ"),
    # 2.1.1.1: "as palavras terminadas nos ditongos éu (chapéu) e ói (heirói)"
    ("chapéu", "tʃɐˈpɛw"), ("heirói", "ejˈɾɔj"),
])
def test_the_acute_accent_marks_the_open_vowel(word, want):
    assert ipa(word) == want


@pytest.mark.parametrize("word, want", [
    # table E: "[e] seno"; the circumflex "indica a qualidade não aberta de e e de o"
    ("seno", "ˈs̺enu"), ("yê", "ˈje"),
])
def test_plain_and_circumflex_e_stay_close(word, want):
    assert ipa(word) == want


@pytest.mark.parametrize("word, want", [
    # letter M: "indicar a nasalidade da vogal antes de p e de b"; table: "nasal" palomba, lhimpar
    ("palomba", "pɐˈlõbɐ"), ("lhimpar", "ʎĩˈpaɾ"), ("sembrar", "s̺ɨ̃ˈbɾaɾ"),
    # letter N: "antes de qualquer consoante que não seja p ou b (canto)"
    ("canto", "ˈkɐ̃tu"), ("mandil", "mɐ̃ˈdiɫ"), ("pongo", "ˈpõɡu"),
    # letter B: "oclusiva ... após vogal nasal (ambeija)"
    ("ambeija", "ɐ̃ˈbejʒɐ"),
])
def test_a_nasal_letter_before_a_stop_is_the_nasality_of_the_vowel(word, want):
    assert ipa(word) == want


@pytest.mark.parametrize("word, want", [
    # letter A: open "em algumas sílabas átonas, como as que terminam em -l (salmuira)"
    ("salmuira", "s̺aɫˈmujɾɐ"), ("caldico", "kaɫˈdiku"),
    # table A: "[ɐ] cachico, Madalena"
    ("cachico", "kɐˈtʃiku"),
])
def test_unstressed_a_before_a_coda_l_is_open(word, want):
    assert ipa(word) == want


@pytest.mark.parametrize("word, want", [
    # footnote 13: "Numas localidades, como Ifanes, verifica-se a redução de [je] para [e]"
    ("tiêrra", "ˈterɐ"), ("tierra", "ˈterɐ"), ("bien", "ˈbẽ"), ("tiempo", "ˈtẽpu"),
    # footnote 19 (mie, tenie, die): "monotongação em [e] (Ifanes)"
    ("mie", "ˈme"), ("tenie", "tɨˈne"), ("die", "ˈde"), ("dies", "ˈdes̺"),
    # the footnotes name no change for ⟨uo⟩ in Ifanes
    ("puôrta", "ˈpwoɾtɐ"),
])
def test_ifanes_has_e_for_the_diphthong_ie(word, want):
    assert ipa(word, "mwl-x-ifanes") == want


@pytest.mark.parametrize("word, want", [
    # footnote 13: "em Sendim existe [i] em lugar de [je] e [u] em lugar de [wo]"
    ("tiêrra", "ˈtirɐ"), ("puôrta", "ˈpuɾtɐ"), ("fuônte", "ˈfũtɨ"),
    # footnote 19: "monotongação em [i] (Sendim)"
    ("mie", "ˈmi"), ("tenie", "tɨˈni"),
])
def test_sendim_has_i_and_u(word, want):
    assert ipa(word, "mwl-x-sendim") == want


def test_a_nasal_letter_after_an_open_o_keeps_the_nasality():
    # rule 2.3.1 lists "óndia" among the proparoxytones; table O: "[õ] honra, selombra"
    assert ipa("óndia") == "ˈõdjɐ"
    assert ipa("dóndio") == "ˈdõdiu"


def test_the_reading_of_vasconcelos_is_the_second_candidate():
    spec = G2P("mwl").spec
    assert spec.graphemes["ie"][:2] == ["je", "jɪ"]
    assert spec.graphemes["uô"][:2] == ["wo", "ʊ"]
    assert spec.graphemes["é"][:2] == ["ɛ", "e"]
    assert spec.graphemes["ó"][:2] == ["ɔ", "o"]


@pytest.mark.parametrize("word, want", [
    # letter N: "indica a nasalidade da vogal em fim de vocábulo"; the a of a final -an is [ɐ̃] (cantan)
    ("cantan", "ˈkɐ̃tɐ̃"), ("fian", "ˈfiɐ̃"), ("crian", "ˈkɾiɐ̃"), ("cámbian", "ˈkɐ̃bjɐ̃"),
    ("atuan", "ɐˈtuɐ̃"), ("aguan", "ˈaɣwɐ̃"),
])
def test_a_final_n_after_ia_and_ua_is_the_nasality_of_the_a(word, want):
    assert ipa(word) == want


@pytest.mark.parametrize("word, want", [
    # the forms of one verb have the stress of atua
    ("atua", "ɐˈtuɐ"), ("atuas", "ɐˈtuɐs̺"), ("ruas", "ˈruɐs̺"),
    # away from the word end the u is the glide
    ("Juana", "ˈʒwanɐ"), ("atual", "ɐˈtwaɫ"), ("atuar", "ɐˈtwaɾ"), ("persuade", "pɨɾˈs̺waðɨ"),
])
def test_ua_is_two_syllables_only_at_the_word_end(word, want):
    assert ipa(word) == want


@pytest.mark.parametrize("word", ["cárie", "série", "spécie", "superfície", "cáries", "séries"])
def test_ifanes_keeps_the_central_value_of_a_final_ie_after_the_stress(word):
    # footnote 19 names mie, tenie, die: each has the stress on the ie
    assert ipa(word, "mwl-x-ifanes") == ipa(word, "mwl")
    assert ipa(word, "mwl").replace("s̺", "").endswith("ɪə")

