"""Mirandese vowel sequences: diphthongs, hiatus and the stress they decide.

Sources: Convenção Ortográfica da Língua Mirandesa (1999), "Grafia dos ditongos"
(PDF pp. 18-19), "Acento" (PDF pp. 20-21), the letter table (PDF pp. 9-11) and
"Representação da nasalidade" (PDF p. 19); the native word list
TigreGotico/mirandese_g2p.
"""
import pytest

from orthography2ipa import G2P
from orthography2ipa.pipeline import Pipeline

_G = {}


def ipa(word, code="mwl"):
    if code not in _G:
        _G[code] = G2P(code, pipeline=Pipeline(lexicon={}))
    return _G[code].transcribe(word)


@pytest.mark.parametrize("word, want", [
    # a falling diphthong before a vowel keeps its syllable and the stress
    ("meia", "ˈmejɐ"), ("maio", "ˈmaju"), ("praia", "ˈpɾajɐ"), ("feio", "ˈfeju"),
    ("maias", "ˈmajɐs̺"),              # mirandese_g2p: maias [ˈmajɐs̺]
    ("camboio", "kɐ̃ˈboju"),          # letter table: [j] ... coixo, camboio
    ("proua", "ˈpɾowɐ"), ("eideia", "ejˈðejɐ"), ("correio", "kuˈreju"),
    # the Convenção's list of falling diphthongs, with a written accent
    ("páixaro", "ˈpajʃɐɾu"), ("heirói", "ejˈɾɔj"), ("yêuga", "ˈjewɣɐ"),
    ("puial", "puˈjaɫ"), ("guira", "ˈɡujɾɐ"),
    ("Dius", "ˈdiws̺"), ("rius", "ˈriws̺"), ("nius", "ˈniws̺"),
])
def test_falling_diphthong(word, want):
    assert ipa(word) == want


@pytest.mark.parametrize("word, want", [
    # rule 2.1.1: a final iu after a vowel is the stressed diphthong
    ("caiu", "kɐˈiw"), ("saiu", "s̺ɐˈiw"),
    # a written accent on the second vowel makes a hiatus
    ("caídos", "kɐˈiðus̺"), ("paíç", "pɐˈis̻"), ("raízes", "rɐˈiz̻ɨs̺"),
    ("biúba", "biˈuβɐ"), ("pertués", "pɨɾtuˈɛs̺"),
    # a sequence that is not a diphthong is a hiatus
    ("poeta", "puˈetɐ"), ("patear", "pɐtɨˈaɾ"),
])
def test_hiatus(word, want):
    assert ipa(word) == want


@pytest.mark.parametrize("word, want", [
    # rule 2.3.1: "palavras esdrúxulas e pseudo esdrúxulas (próssimo, Márcio,
    # própio, notícia, defrência, óndia, fácele, carátele)"
    ("notícia", "nuˈtis̻jɐ"), ("defrência", "dɨˈfɾẽs̻jɐ"), ("óndia", "ˈõdjɐ"),
    ("Márcio", "ˈmaɾs̻iu"), ("própio", "ˈpɾɔpiu"),
    ("bergáncia", "bɨɾˈɣɐ̃s̻jɐ"),        # mirandese_g2p: the same string
    ("notícias", "nuˈtis̻jɐs̺"), ("própios", "ˈpɾɔpius̺"),
    # no accent mark: the stress is on the i (words in the Portuguese spelling)
    ("maria", "mɐˈɾiɐ"), ("matias", "mɐˈtiɐs̺"),
])
def test_final_ia_and_io(word, want):
    assert ipa(word) == want


def test_the_circumflex_marks_the_stress():
    # "o acento circunflexo, que indica a qualidade não aberta de e e de o (tiêrra, muôrte)"
    assert G2P("mwl").spec.stress.marked_vowels.count("ê") == 1
    assert ipa("defrência").index("ˈ") == 2
    assert ipa("recuôlha") == "rɨˈkwoʎɐ"


@pytest.mark.parametrize("word, want", [
    ("dies", "ˈdɪəs̺"), ("mies", "ˈmɪəs̺"), ("dues", "ˈdʊəs̺"), ("sues", "ˈs̺ʊəs̺"),
    ("pies", "ˈpjes̺"),
])
def test_plural_of_final_ie_and_ue(word, want):
    assert ipa(word) == want


@pytest.mark.parametrize("word, want", [
    # Vasconcelos (1901, vol. II, pp. 35-36): Send. "ti, tis, mi, di" and "ru, tu, su, dus"
    # against central "tìệ, tìệs, mìệ, dìệ" and "rùệ, tùệ, sùệ, dùệs".
    ("tie", "ˈti"), ("ties", "ˈtis̺"), ("mie", "ˈmi"), ("die", "ˈdi"),
    ("rue", "ˈru"), ("tue", "ˈtu"), ("sue", "ˈs̺u"), ("dues", "ˈdus̺"), ("sues", "ˈs̺us̺"),
])
def test_sendim_final_ie_and_ue(word, want):
    assert ipa(word, "mwl-x-sendim") == want


@pytest.mark.parametrize("word, want", [
    # "recomenda-se o emprego de til sobre o u (ũa, algũa, etc.). Se isso não for
    # possível por dificuldades técnicas, admite-se a sua omissão"
    ("ua", "ˈũŋɐ"), ("uas", "ˈũŋɐs̺"), ("algua", "ɐɫˈɣũŋɐ"), ("nua", "ˈnũŋɐ"), ("dua", "ˈdũŋɐ"),
])
def test_ua_with_no_tilde(word, want):
    assert ipa(word) == want
    assert ipa(word, "mwl-x-sendim") == want


@pytest.mark.parametrize("word, want", [
    ("habie", "ɐˈβɪə"), ("tenie", "tɨˈnɪə"), ("mie", "ˈmɪə"), ("rue", "ˈrʊə"),
    ("tamien", "tɐˈmjẽ"), ("tierra", "ˈtjerɐ"), ("puorta", "ˈpwoɾtɐ"),
    ("muito", "ˈmujtu"), ("aire", "ˈajɾɨ"), ("cantei", "kɐ̃ˈtej"), ("falou", "fɐˈlow"),
    ("morriu", "muˈriw"), ("chapéu", "tʃɐˈpɛw"), ("lhéngua", "ˈʎẽɡwɐ"),
    ("yegua", "ˈjeɣwɐ"), ("stubírun", "s̺tuˈβiɾũ"),
])
def test_other_words_keep_their_reading(word, want):
    assert ipa(word) == want


@pytest.mark.parametrize("code", ["mwl-x-sendim", "mwl-x-ifanes"])
def test_the_other_lects_take_the_stress_block(code):
    assert ipa("meia", code) == "ˈmejɐ"
    assert ipa("caiu", code) == "kɐˈiw"
    assert ipa("Dius", code) == "ˈdiws̺"
    assert ipa("guira", code) == "ˈɡujɾɐ"


@pytest.mark.parametrize("word, want", [
    # Convenção, PDF p. 18: "os ditongos crescentes ua (qual, quarto, guapa)";
    # the u of ⟨qu gu⟩ is part of the consonant letter group
    ("qual", "ˈkwaɫ"), ("guapa", "ˈɡwapɐ"), ("auga", "ˈawɣɐ"),
    # rule 2.3.1 marks a word with the stress before two final vowels, so a
    # final ⟨ua⟩ with no accent mark has the stress on the u
    ("atua", "ɐˈtuɐ"), ("situa", "s̺iˈtuɐ"),
    # with the accent mark, the ⟨ua⟩ after the stress is one syllable
    ("státua", "ˈs̺tatwɐ"), ("mútua", "ˈmutwɐ"), ("tábua", "ˈtaβwɐ"),
    ("cuntínua", "kũˈtinwɐ"),
])
def test_final_ua(word, want):
    assert ipa(word) == want


@pytest.mark.parametrize("word, want", [
    # a rising letter pair before a falling diphthong of the Convenção list
    # (PDF pp. 18-19: ai, ei, ou) is one syllable; the stress is on its vowel
    ("criou", "ˈkɾjow"), ("criei", "ˈkɾjej"), ("criai", "ˈkɾjaj"),
    ("atuou", "ɐˈtwow"), ("atuei", "ɐˈtwej"), ("cuntinuou", "kũtiˈnwow"),
    ("nueira", "ˈnwejɾɐ"), ("biaige", "ˈbjajʒɨ"), ("aguaitar", "ɐɣwajˈtaɾ"),
    # ⟨qu gu⟩ and a falling diphthong before the pair are not part of it
    ("aqueilha", "ɐˈkejʎɐ"), ("quaije", "ˈkwajʒɨ"), ("proueito", "pɾoˈwejtu"),
    ("cacaueiro", "kɐkaˈwejɾu"),
])
def test_rising_pair_before_a_falling_diphthong(word, want):
    assert ipa(word) == want


def test_the_full_vowel_is_the_second_reading_of_a_triphthong_spelling():
    spec = G2P("mwl").spec
    assert spec.graphemes["uei"] == ["wej", "uej"]
    assert spec.graphemes["iei"] == ["jej", "iej"]
    assert spec.graphemes["iai"] == ["jaj", "iaj"]
    assert spec.graphemes["uai"] == ["waj", "uaj"]
