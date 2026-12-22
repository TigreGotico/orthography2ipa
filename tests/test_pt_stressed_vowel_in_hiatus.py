"""European Portuguese stressed ⟨e⟩ in ⟨-eem⟩ and stressed ⟨o⟩ in ⟨-oa -oas⟩.

Sources are the notes of ``PT_EEM_CLOSE`` and the ``PT_STRESSED_O_HIATUS`` rules:

* Acordo Ortográfico 1990, Base IX, point 7: the verb forms creem, deem,
  leem, veem and their compounds have a close stressed ⟨e⟩ in hiatus with
  ⟨-em⟩, so the circumflex is dropped. The circumflex spelling (dêem) is the
  same word.
* TigreGotico/infopedia-pt-ipa@e8f7acad51983577baa894b589ca564251aa0979:
  pessoa pəˈsoɐ, boa ˈboɐ, leoa ˈljoɐ, coroa kuˈroɐ, lagoa lɐˈɡoɐ,
  canoa kɐˈnoɐ, lisboa liʒˈboɐ (73 of 73 comparable words close). Priberam
  prints |ô| for lagoa, pessoa, coroa and boa.
"""
import pytest

from orthography2ipa import G2P

EEM = {
    "deem": "ˈdeɐ̃j̃",
    "leem": "ˈleɐ̃j̃",
    "veem": "ˈveɐ̃j̃",
    "creem": "ˈkɾeɐ̃j̃",
    "antedeem": "ɐ̃tɨˈdeɐ̃j̃",
    "descreem": "dɨʃˈkɾeɐ̃j̃",
    "releem": "ʁɨˈleɐ̃j̃",
    "reveem": "ʁɨˈveɐ̃j̃",
    "preveem": "pɾɨˈveɐ̃j̃",
}
CIRCUMFLEX = {
    "deem": "dêem", "leem": "lêem", "veem": "vêem", "creem": "crêem",
    "antedeem": "antedêem", "descreem": "descrêem", "releem": "relêem",
    "reveem": "revêem", "preveem": "prevêem",
}
EEM_CONTROLS = {
    "tem": "ˈtɐ̃j̃", "têm": "ˈtɐ̃j̃", "vem": "ˈvɐ̃j̃", "vêm": "ˈvɐ̃j̃",
    "bem": "ˈbɐ̃j̃", "também": "tɐ̃ˈbɐ̃j̃", "quem": "ˈkɐ̃j̃",
    "ontem": "ˈõtɐ̃j̃", "viagem": "ˈvjaʒɐ̃j̃",
}
OA = {
    "pessoa": "pɨˈsoɐ",
    "boa": "ˈboɐ",
    "leoa": "ˈljoɐ",
    "coroa": "kuˈɾoɐ",
    "lagoa": "lɐˈɡoɐ",
    "canoa": "kɐˈnoɐ",
    "lisboa": "liʒˈboɐ",
    "pessoas": "pɨˈsoɐʃ",
    "boas": "ˈboɐʃ",
    "coroas": "kuˈɾoɐʃ",
}
OA_CONTROLS = {
    "avó": "ɐˈvɔ", "avô": "ɐˈvo", "só": "ˈsɔ", "nós": "ˈnɔʃ",
}
# Porto and Braga diphthongise the stressed vowel themselves.
NORTH = {
    "pt-PT-x-porto": {"boa": "ˈbwɔɐ", "coroa": "kuˈɾwɔɐ", "deem": "ˈdjeẽj̃"},
    "pt-PT-x-braga": {"boa": "ˈbwɔɐ", "coroa": "kuˈɾwɔɐ", "deem": "ˈdjeẽj̃"},
}


@pytest.fixture(scope="module")
def pt():
    return G2P("pt-PT")


@pytest.mark.parametrize("word,ipa", EEM.items())
def test_eem_is_close(pt, word, ipa):
    assert pt.transcribe(word) == ipa


@pytest.mark.parametrize("word", EEM)
def test_eem_equals_circumflex_spelling(pt, word):
    assert pt.transcribe(word) == pt.transcribe(CIRCUMFLEX[word])


@pytest.mark.parametrize("word,ipa", EEM_CONTROLS.items())
def test_em_controls_unchanged(pt, word, ipa):
    assert pt.transcribe(word) == ipa


@pytest.mark.parametrize("word,ipa", OA.items())
def test_oa_is_close(pt, word, ipa):
    assert pt.transcribe(word) == ipa


@pytest.mark.parametrize("word,ipa", OA_CONTROLS.items())
def test_oa_controls_unchanged(pt, word, ipa):
    assert pt.transcribe(word) == ipa


@pytest.mark.parametrize("word", ["coroa", "pessoa", "boas", "leoa"])
def test_pt_br_unchanged(word):
    expected = {"coroa": "koˈɾoɐ", "pessoa": "peˈsoɐ", "boas": "ˈboɐs", "leoa": "leˈoɐ"}
    assert G2P("pt-BR").transcribe(word) == expected[word]


@pytest.mark.parametrize("lang,word", [(l, w) for l, d in NORTH.items() for w in d])
def test_northern_lects_keep_their_diphthong(lang, word):
    assert G2P(lang).transcribe(word) == NORTH[lang][word]


@pytest.mark.parametrize("word,ipa", [("Aberdeen", "ɐbɨɾˈdɛɛn"), ("Queen", "ˈkɛɛn")])
def test_een_names_unchanged(pt, word, ipa):
    assert pt.transcribe(word) == ipa
