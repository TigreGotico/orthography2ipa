"""pt-PT words against their Infopédia headwords (TigreGotico/portuguese-unified-pronunciation-lexicon, region pt-PT).

The expected readings are the dictionary's, in the notation of the spec: [ɨ] for the printed schwa, with a final [ɨ].
"""
import re

import pytest

from orthography2ipa import G2P, get

WORDS = [
    # open pretonic vowel, a fact of the word (Vigário 2003: 72)
    ("direção", "diɾɛˈsɐ̃w̃"), ("diretor", "diɾɛˈtoɾ"), ("proteção", "pɾutɛˈsɐ̃w̃"), ("detetive", "dɨtɛˈtivɨ"),
    ("esquecer", "ɨʃkɛˈseɾ"), ("aquecer", "ɐkɛˈseɾ"), ("procurar", "pɾɔkuˈɾaɾ"), ("normal", "nɔɾˈmaɫ"),
    ("sozinho", "ˌsɔˈziɲu"), ("motel", "mɔˈtɛɫ"), ("padaria", "padɐˈɾiɐ"), ("invadir", "ĩvaˈdiɾ"),
    ("amanhã", "amɐˈɲɐ̃"), ("ação", "aˈsɐ̃w̃"), ("ator", "aˈtoɾ"), ("sobreviver", "sobɾɨviˈveɾ"),
    # the final vowel of a first compound element (Vigário 2003: 71, ex. 83)
    ("autocarro", "awtɔˈkaʁu"), ("microfone", "mikɾɔˈfɔnɨ"), ("supermercado", "supɛɾmɨɾˈkadu"),
    # a final syllable that a sonorant closes (Vigário 2003: 71, 86-87)
    ("líder", "ˈlidɛɾ"), ("cadáver", "kɐˈdavɛɾ"), ("revólver", "ʁɨˈvɔɫvɛɾ"), ("dólar", "ˈdɔlaɾ"),
    ("açúcar", "ɐˈsukɐɾ"),
    # consonants and glides
    ("trânsito", "ˈtɾɐ̃zitu"), ("transação", "tɾɐ̃zaˈsɐ̃w̃"), ("decepção", "dɨsɛˈsɐ̃w̃"), ("óptico", "ˈɔtiku"),
    ("instituição", "ĩʃtitwiˈsɐ̃w̃"), ("suicídio", "swiˈsidju"),
    ("cientista", "sjẽˈtiʃtɐ"), ("ambiental", "ɐ̃bjẽˈtaɫ"), ("orientar", "ɔɾjẽˈtaɾ"),
]


@pytest.mark.parametrize("word,ipa", WORDS)
def test_headword(word, ipa):
    # Infopédia prints [i] and [ɨ] for the vowel of an initial ⟨es⟩ + consonant
    assert G2P("pt-PT").transcribe_word(word).replace("iʃk", "ɨʃk", 1) == ipa


@pytest.mark.parametrize("word,ipa", [
    ("levar", "lɨˈvaɾ"), ("segundo", "sɨˈɡũdu"), ("computador", "kõputɐˈdoɾ"), ("morar", "muˈɾaɾ"),
    ("falar", "fɐˈlaɾ"), ("cuidado", "kujˈdadu"), ("muito", "ˈmũj̃tu"), ("cliente", "kliˈẽtɨ"),
    ("conselho", "kõˈseʎu"),
])
def test_word_outside_the_lists_is_reduced(word, ipa):
    assert G2P("pt-PT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word", ["líderes", "repórteres", "revólveres", "cadáveres"])
def test_plural_keeps_the_low_vowel(word):
    assert G2P("pt-PT").transcribe_word(word).endswith("ɛɾɨʃ")


@pytest.mark.parametrize("word,ipa", [
    # Cunha & Cintra, p. 434: open [ɛ] in the stem-stressed forms of medir, pedir, despedir, impedir
    ("pede", "ˈpɛd͡ʒi"), ("meça", "ˈmɛsɐ"), ("impeçam", "ĩˈpɛsɐ̃w̃"), ("despeço", "desˈpɛsu"),
    # Cunha & Cintra, p. 267: disposto, disposta
    ("disposto", "d͡ʒisˈpostu"), ("disposta", "d͡ʒisˈpɔstɐ"), ("expostos", "esˈpɔstus"),
    # Michaelis
    ("trânsito", "ˈtɾɐ̃zitu"), ("transar", "tɾɐ̃ˈzaɾ"), ("transexual", "tɾɐ̃seksuˈaw"),
    ("novecentos", "nɔveˈsẽtus"), ("rodapé", "ʁɔdaˈpɛ"),
    ("sinceramente", "sĩˌsɛɾaˈmẽt͡ʃi"), ("corretamente", "koˌʁɛtaˈmẽt͡ʃi"), ("secreta", "seˈkɾɛtɐ"),
    # the verb decides, not the letters
    ("cabeça", "kaˈbesɐ"), ("preço", "ˈpɾesu"),
])
def test_brazilian_word(word, ipa):
    assert G2P("pt-BR").transcribe_word(word) == ipa


@pytest.mark.parametrize("lang,word,ipa", [
    # Acordo Ortográfico 1990, Base XX, 1.º: a-tlético; Infopédia ɐˈtlɛtɐ, Michaelis aˈtlɛtɐ
    ("pt-PT", "atleta", "ɐˈtlɛtɐ"), ("pt-BR", "atleta", "aˈtlɛtɐ"), ("pt-BR", "atlântico", "aˈtlɐ̃t͡ʃiku"),
    # ⟨tch⟩ is one affricate
    ("pt-PT", "tchau", "ˈt͡ʃaw"), ("pt-BR", "tchau", "ˈt͡ʃaw"), ("pt-BR", "match", "ˈmat͡ʃ"),
    ("pt-BR-x-cuiaba", "tchau", "ˈt͡ʃaw"),
    # Michaelis ˈʃɔɾt, ˈflɛʃ; en.wiktionary smartphone with [f]
    ("pt-BR", "short", "ˈʃɔɾt"), ("pt-BR", "flash", "ˈflaʃ"), ("pt-BR", "iphone", "iˈfõni"),
    ("pt-BR", "bangladesh", "bɐ̃ɡlaˈdɛʃi"),
    # Michaelis ũˈɡwẽtu; Infopédia ʀəʒmũˈɡẽtu
    ("pt-PT", "unguento", "ũˈɡwẽtu"), ("pt-BR", "unguento", "ũˈɡwẽtu"), ("pt-PT", "resmunguento", "ʁɨʒmũˈɡẽtu"),
    # Vigário 2003, p. 93, ex. 135 and 136
    ("pt-PT", "erguer", "iɾˈɡeɾ"), ("pt-PT", "ecoar", "eˈkwaɾ"),
    # Vigário 2003, p. 93: an initial front vowel is never [ɨ]; the values are those of Infopédia
    ("pt-PT", "herói", "iˈɾɔj"), ("pt-PT", "hesitar", "iziˈtaɾ"), ("pt-PT", "hebreu", "iˈbɾew"),
    ("pt-PT", "herança", "eˈɾɐ̃sɐ"), ("pt-PT", "helicóptero", "ɛliˈkɔptɨɾu"),
    ("pt-PT", "henrique", "ẽˈʁikɨ"), ("pt-AO", "herói", "eˈɾɔj"),
])
def test_loan_letters_and_clusters(lang, word, ipa):
    assert G2P(lang).transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    # Infopédia prints a close nasal vowel, a reduced final vowel or a sounded ⟨p⟩ in these words
    ("pentatleta", "pẽtɐˈtlɛtɐ"), ("hipocondria", "ipɔkõˈdɾiɐ"), ("madagáscar", "mɐdɐˈɡaʃkɐɾ"),
    ("concepto", "kõˈsɛptu"), ("envergue", "ẽˈvɛɾɡɨ"),
])
def test_stem_does_not_reach_another_sound(word, ipa):
    assert G2P("pt-PT").transcribe_word(word) == ipa


@pytest.mark.parametrize("lang, word, ipa", [
    # The Portal da Língua Portuguesa keeps the vowel for Luanda and Maputo and prints a glide for Lisbon.
    ("pt-PT", "ambiental", "ɐ̃bjẽˈtaɫ"), ("pt-AO", "ambiental", "ɐ̃biẽˈtaɫ"), ("pt-AO", "ajuizar", "aʒujˈzaɾ"),
    ("pt-MZ", "ambiental", "ɐ̃biẽˈtaɫ"),
])
def test_glide_before_a_nasal_vowel_by_variety(lang, word, ipa):
    assert G2P(lang).transcribe_word(word) == ipa


# A list of open vowels must not reach an inflected form or a compound whose headword has the reduced vowel.
# Infopédia: medicamento [mədikɐˈmẽtu], recordar [ʀəkurˈdar], molhado [muˈʎadu], acordar [ɐkurˈdar], nadar [nɐˈdar],
# adulterar, topar [tuˈpar], nacional [nɐsjuˈnaɫ], americano [ɐməriˈkɐnu], ceder [səˈder]. The theme vowel of -aria is [ɐ].
@pytest.mark.parametrize("word, ipa", [
    ("gostariam", "ɡuʃtɐˈɾiɐ̃w̃"), ("estariam", "iʃtɐˈɾiɐ̃w̃"), ("medicamentos", "mɨdikɐˈmẽtuʃ"),
    ("recorda", "ʁɨˈkɔɾdɐ"), ("reclama", "ʁɨˈklɐmɐ"), ("molhados", "muˈʎaduʃ"), ("acordei", "ɐkuɾˈdej"),
    ("nadamos", "nɐˈdɐmuʃ"), ("adulterada", "ɐduɫtɨˈɾadɐ"), ("topamos", "tuˈpɐmuʃ"), ("cedi", "sɨˈdi"),
    ("organizacional", "ɔɾɡɐnizɐsjuˈnaɫ"), ("interamericano", "ĩtɨɾɐmɨɾiˈkɐnu"),
])
def test_reduced_vowel_of_the_headword_stays_in_its_forms(word, ipa):
    assert G2P("pt-PT").transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("velhinhos", "vɛˈʎiɲuʃ"), ("adotados", "ɐdɔˈtaduʃ"), ("ativas", "aˈtivɐʃ"), ("afetadas", "ɐfɛˈtadɐʃ"),
    ("travestis", "tɾavɛʃˈtiʃ"), ("cretcheu", "kɾɛˈt͡ʃew"), ("ketchup", "kɛˈt͡ʃɐp"),
])
def test_open_vowel_of_the_headword_stays_in_its_forms(word, ipa):
    assert G2P("pt-PT").transcribe(word) == ipa


def test_european_rules_do_not_reach_a_creole_or_galician():
    assert G2P("pap").transcribe("transado") == "transado"
    assert G2P("kea").transcribe("erguer") == "eɾˈɡueɾ"
    galician = G2P("pt-PT", dialect_profile="galician")
    assert [galician.transcribe(w) for w in ("herói", "hesitar", "ajuizar")] == ["eˈɾɔj", "esiˈtaɾ", "aʃujˈsaɾ"]


@pytest.mark.parametrize("word, ipa", [
    ("evasivas", "ivaˈzivɐʃ"), ("invadidas", "ĩvaˈdidɐʃ"), ("telespectadores", "tɛlɛʃpɛktɐˈdoɾɨʃ"),
    ("projetássemos", "pɾuʒɛˈtasɨmuʃ"), ("estetoscópios", "iʃtɛtɔʃˈkɔpjuʃ"),
])
def test_a_list_opens_no_vowel_after_the_stress(word, ipa):
    assert G2P("pt-PT").transcribe_word(word) == ipa


def test_each_list_rule_acts_before_the_stress():
    lists = [r for r in get("pt-PT").allophone_rules if re.match("PT_PRETONIC_(STEM|WORD|WIKT)_", r.id)]
    assert len(lists) > 50
    assert {r.stress for r in lists} == {"pretonic"}


@pytest.mark.parametrize("word, ipa", [
    # pt.wiktionary: ˈtɔɾaks
    ("record", "ˈʁɛkɔɾd"), ("tórax", "ˈtɔɾaks"),
    ("críquete", "ˈkɾikɛtɨ"),
])
def test_loan_keeps_the_open_vowel_of_its_last_syllable(word, ipa):
    assert G2P("pt-PT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("motéis", "mɔˈtɛjʃ"), ("carrosséis", "kɐʁɔˈsɛjʃ"), ("voteis", "vuˈtejʃ"), ("tomaras", "tuˈmaɾɐʃ"),
    ("espetinho", "iʃpɨˈtiɲu"), ("bobinho", "buˈbiɲu"), ("dopamos", "duˈpɐmuʃ"), ("dosamos", "duˈzɐmuʃ"),
    ("historienta", "iʃtuˈɾjẽtɐ"), ("enxergue", "ẽˈʃɛɾɡɨ"), ("enxerguei", "ẽʃɨɾˈɡej"),
    ("espetador", "iʃpɛtɐˈdoɾ"), ("espetadores", "iʃpɛtɐˈdoɾɨʃ"),
])
def test_accented_plural_diminutive_and_verb_form(word, ipa):
    assert G2P("pt-PT").transcribe_word(word) == ipa


@pytest.mark.parametrize("lang", ["pt-AO", "pt-MZ", "pt-CV", "pt-GW", "pt-ST", "pt-TL", "pt-MO"])
def test_erguer_keeps_its_first_vowel_outside_europe(lang):
    assert G2P(lang).transcribe_word("erguer").startswith("e")


def test_no_list_of_a_rule_has_a_duplicate():
    for code in ("pt-PT", "pt-BR"):
        for rule in get(code).allophone_rules:
            for items in (rule.word, rule.word_contains_grapheme):
                assert len(items or ()) == len(set(items or ())), rule.id


def test_european_lists_do_not_reach_barranquenho():
    # The Barranquenho dictionary (benchmark set barranquenho_dict) prints these reduced vowels.
    barranquenho = G2P("ext-PT-x-barranco")
    assert [barranquenho.transcribe(w) for w in ("aleluia", "batizu", "doninha", "inquietadu")] == [
        "ɐlɛˈlujɐ", "bɐˈtizu", "duˈniɲɐ", "ĩkiɨˈtadu"]


@pytest.mark.parametrize("word, ipa", [
    ("internet", "ĩtɛɾˈnɛt"), ("habitat", "abiˈtat"), ("laptop", "lapˈtɔp"), ("campus", "ˈkɐ̃puʃ"),
    ("status", "ˈstatuʃ"), ("laser", "ˈlejzɐɾ"), ("lasers", "ˈlejzɐɾʃ"), ("tsunamis", "tsuˈnamiʃ"), ("jacuzzis", "ʒaˈkuziʃ"),
    ("habitats", "abiˈtatʃ"), ("bantu", "ˈbɐ̃tu"), ("scanner", "ˈskɐ̃nɛɾ"),
    ("jacuzzi", "ʒaˈkuzi"), ("taliban", "taliˈbɐ̃"), ("portfolio", "pɔɾtˈfɔlju"),
])
def test_a_loan_has_the_stress_of_infopedia(word, ipa):
    """`stress_words` of pt-PT. Infopédia: internet ĩtɛrˈnɛt, bantu ˈbɐ̃tu, campus ˈkɐ̃puʃ, laser ˈlɐjzɐr. pt.wiktionary: habitat, scanner."""
    assert G2P("pt-PT").transcribe_word(word) == ipa
