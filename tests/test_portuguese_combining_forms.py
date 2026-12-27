"""A combining form before an independent second part keeps its open vowels (Infopédia, region pt-PT)."""
import pytest

from orthography2ipa import G2P


@pytest.fixture(scope="module")
def g2p():
    return G2P("pt-PT")


@pytest.mark.parametrize("word, expected", [
    ("fotocópia", "fɔtɔˈkɔpjɐ"),
    ("neolítico", "nɛɔˈlitiku"),
    ("microfone", "mikɾɔˈfɔnɨ"),
    ("telecomunicar", "tɛlɛkumuniˈkaɾ"),
    ("policlínica", "pɔliˈklinikɐ"),
    ("radiomaníaco", "ʁɐdjɔmɐˈniɐku"),
    ("metacarpiano", "mɛtɐkɐɾˈpjɐnu"),
    ("motociclo", "mɔtɔˈsiklu"),
    ("autorrádio", "awtɔˈʁadju"),
    ("alossómico", "ɐlɔˈsɔmiku"),
    ("anemoterápico", "ɐnɨmɔtɨˈɾapiku"),
    ("antropomórfico", "ɐ̃tɾɔpɔˈmɔɾfiku"),
])
def test_open_vowels(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("biófobo", "biˈɔfubu"),
    ("antiácido", "ɐ̃tiˈasidu"),
    ("antiálgico", "ɐ̃tiˈaɫʒiku"),
    ("bioindicador", "biɔĩdikɐˈdoɾ"),
    ("piá", "piˈa"),
    ("butiá", "butiˈa"),
    ("autoimune", "awtɔiˈmunɨ"),
    ("bioimagem", "biɔiˈmaʒɐ̃j̃"),
    ("sesquióxido", "sɛʃkiˈɔksidu"),
])
def test_a_prefix_keeps_its_i_before_a_vowel(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", [
    ("fotografia", "futuɡɾɐˈfiɐ"),
    ("neologia", "njuluˈʒiɐ"),
    ("autoridade", "awtuɾiˈdadɨ"),
    ("autor", "awˈtoɾ"),
    ("autora", "awˈtoɾɐ"),
    ("automóvel", "awtuˈmɔvɛɫ"),
    ("polícia", "puˈlisjɐ"),
    ("policial", "puliˈsjaɫ"),
    ("psicologia", "psikuluˈʒiɐ"),
    ("filosofia", "filuzuˈfiɐ"),
])
def test_reduced_vowels(g2p, word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word, ipa", [
    # the plural of an element is no compound; Infopédia: ciclo ˈsiklu, hidro ˈidru
    ("ciclos", "ˈsikluʃ"), ("hidros", "ˈidɾuʃ"), ("fotossíntese", "fɔtɔˈsĩtɨzɨ"),
    # a nasal ⟨on⟩ has no open vowel; Infopédia: bɾõkɔ-, ɔdõtɔ-
    ("broncodilatador", "bɾõkɔdilɐtɐˈdoɾ"), ("odontotécnico", "ɔdõtɔˈtɛkniku"),
    ("miopia", "mjuˈpiɐ"), ("miopatia", "miɔpɐˈtiɐ"),
    # a foreign ⟨ein⟩ is no hiatus
    ("weinstein", "ˈwej̃ʃtej̃"), ("reinstalar", "ʁɨĩʃtɐˈlaɾ"),
])
def test_what_is_no_combining_form(word, ipa):
    assert G2P("pt-PT").transcribe_word(word) == ipa


@pytest.mark.parametrize("text, ipa", [
    # Cunha & Cintra p. 431: solto [ɔ] and levo [ɛ] in the verb
    ("solta-me", "ˈsɔɫtɐ mɨ"), ("começo-o", "kuˈmɛsu u"), ("governo-me", "ɡuˈvɛɾnu mɨ"),
    ("espeto-me", "iʃˈpɛtu mɨ"), ("solta-ma", "ˌsɔɫtɐ ˈmɐ"), ("começo-to", "kuˌmɛsu ˈtu"),
    # the ⟨s⟩ of the verb has its usual sandhi
    ("soltas-me", "ˈsɔɫtɐʒ mɨ"), ("soltas-o", "ˈsɔɫtɐz u"), ("soltas-te", "ˈsɔɫtɐʃ tɨ"),
    ("cercas-nos", "ˈsɛɾkɐʒ nuʃ"), ("cercas-as", "ˈsɛɾkɐz ɐʃ"),
    ("solta", "ˈsoɫtɐ"), ("o começo", "u kuˈmesu"),
])
def test_a_verb_before_a_pronoun_keeps_its_open_vowel(text, ipa):
    assert G2P("pt-PT").transcribe(text) == ipa


@pytest.mark.parametrize("code, word, ipa", [
    ("kea", "indemnisa", "ĩdẽˈnisa"), ("mcm", "indemnização", "indemniˈzao"), ("idb", "omni", "ˈomni"),
])
def test_a_creole_has_no_european_vowel_before_mn(code, word, ipa):
    assert G2P(code).transcribe_word(word) == ipa


@pytest.mark.parametrize("code", ["pt-PT", "pt-PT-x-porto", "pt-PT-x-alentejo"])
def test_poliester(code):
    # Infopédia pɔˈljɛʃtɛr
    assert G2P(code).transcribe_word("poliéster") == "pɔˈljɛʃtɛɾ"


@pytest.mark.parametrize("code, ipa", [("kea", "ˈsoɫta ˈme"), ("idb", "ˈsoɭta ˈme"), ("mcm", "ˈsolta ˈme")])
def test_a_creole_has_no_european_verb_vowel_before_a_pronoun(code, ipa):
    assert G2P(code).transcribe("solta-me") == ipa
