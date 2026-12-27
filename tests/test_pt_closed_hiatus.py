"""A tonic ⟨i u⟩ after a vowel, closed by the next consonant, is a hiatus.

Acordo Ortográfico 1990, Base X, 2.º: "As vogais tónicas/tônicas grafadas i e
u das palavras oxítonas e paroxítonas não levam acento agudo quando,
antecedidas de vogal com que não formam ditongo, constituem sílaba com a
consoante seguinte, como é o caso de nh, l, m, n, r e z: bainha, moinho,
rainha; adail, paul, Raul; Aboim, Coimbra, ruim; ainda, constituinte,
oriundo, ruins, triunfo; atrair, demiurgo, influir, influirmos; juiz, raiz,
etc."

So in each example word the ⟨i u⟩ is the stressed vowel of its own syllable,
and the vowel before it is the nucleus of the syllable before. The
transcription carries the stress mark between the two vowels, and the ⟨i u⟩
is a full vowel, not the glide [j w]. Vowel quality is each variety's own and
is not checked here.

Base X, 1.º excludes a following ⟨s⟩ ("excetuando o caso de s"), so a plural
in ⟨-ais⟩ keeps its diphthong. An ⟨i u⟩ followed by a consonant that opens the
next syllable stays a glide (muito, leite, saiba), and so does one before
⟨rr⟩, which spells one consonant (bairro).
"""
from __future__ import annotations

import re
import unicodedata

import pytest

from orthography2ipa import G2P

AO_BASE_X_2 = [
    "bainha", "moinho", "rainha",
    "adail", "paul", "Raul",
    "Aboim", "Coimbra", "ruim",
    "ainda", "constituinte", "oriundo", "ruins", "triunfo",
    "atrair", "demiurgo", "influir", "influirmos",
    "juiz", "raiz",
]

#: A vowel, the stress mark, then a full [i] or [u], oral or nasal, matched
#: on the decomposed transcription. The glide readings [j w j̃ w̃] do not
#: match, and neither does a mark placed on an earlier syllable.
_HIATUS_STRESS = re.compile("[aɐeɛəɨioɔuʊɪ]̃?ˈ[iu]")


def _hiatus_stressed(ipa: str) -> bool:
    return bool(_HIATUS_STRESS.search(unicodedata.normalize("NFD", ipa)))

LANGS = ["pt-PT", "pt-BR", "pt-PT-x-lisbon", "pt-BR-x-sp", "pt-AO", "pt-UY"]

#: Infopédia (Porto Editora), pt-PT: the pretonic ⟨i⟩ before the stressed ⟨u⟩
#: is the glide [j] (PT_PRETONIC_I_GLIDE_U), so the mark precedes the onset.
#: Infopédia writes ⟨r ə⟩ where the spec writes ⟨ɾ ɨ⟩.
#: The pretonic ⟨o u⟩ before a stressed vowel is [w] (PT_PRETONIC_U_GLIDE):
#: Infopédia "'mwiɲu", "kõʃti'twĩtɨ", "'ʒwiʃ"; WikiPron "kwĩbɾɐ". Neither
#: lists Aboim, which follows the rule. Infopédia "ĩ'flwir".
PT_GLIDE = {
    "oriundo": "ɔˈɾjũdu", "demiurgo": "dɨˈmjuɾɡu", "moinho": "ˈmwiɲu",
    "constituinte": "kõʃtiˈtwĩtɨ", "juiz": "ˈʒwiʃ", "Coimbra": "ˈkwĩbɾɐ",
    "Aboim": "ɐˈbwĩ", "influir": "ĩˈflwiɾ", "influirmos": "ĩˈflwiɾmuʃ",
}
PT_PT_LECTS = {"pt-PT", "pt-PT-x-lisbon"}


def _expect(lang, word, ipa):
    if lang in PT_PT_LECTS and word in PT_GLIDE:
        assert ipa == PT_GLIDE[word]
    else:
        assert _hiatus_stressed(ipa), ipa


@pytest.mark.parametrize("lang", LANGS)
@pytest.mark.parametrize("word", AO_BASE_X_2)
def test_closed_hiatus_vowel_is_stressed(lang, word):
    _expect(lang, word, G2P(lang).transcribe_word(word))


@pytest.mark.parametrize("lang", ["pt-PT", "pt-BR"])
@pytest.mark.parametrize("word", AO_BASE_X_2)
def test_closed_hiatus_with_the_plugin(lang, word, plugin_engine):
    _expect(lang, word, plugin_engine(lang).transcribe_word(word))


@pytest.mark.parametrize("lang", ["pt-PT", "pt-BR"])
@pytest.mark.parametrize("word", AO_BASE_X_2)
def test_bundled_syllabifier_splits_the_hiatus(lang, word):
    # The ⟨i u⟩ after the vowel opens a syllable of its own: ra-i-nha, ra-ul.
    g2p = G2P(lang)
    sylls = g2p._interpreter.syllables(word.lower())
    vowel = next(k for k in range(1, len(word))
                 if word[k] in "iu" and word[k - 1].lower() in "aeiou")
    starts, at = set(), 0
    for syll in sylls:
        starts.add(at)
        at += len(syll)
    assert vowel in starts, sylls


@pytest.mark.parametrize("lang", ["pt-PT", "pt-BR"])
@pytest.mark.parametrize("word", AO_BASE_X_2)
def test_plugin_and_bundled_paths_agree(lang, word, plugin_engine):
    assert G2P(lang).transcribe_word(word) == plugin_engine(lang).transcribe_word(word)


#: Falling diphthongs the rule does not reach, with the stressed syllable
#: that holds the glide.
CONTROLS = [
    ("animais", r"ˈmaj"),   # ⟨i⟩ + ⟨s⟩: Base X, 1.º excepts s
    ("muito", r"ˈm[uũ]j"),  # ⟨t⟩ opens the next syllable
    ("leite", r"ˈlej"),
    ("pai", r"paj"),
    ("saiba", r"ˈsaj"),     # ⟨b⟩ opens the next syllable
    ("bairro", r"ˈbaj"),    # ⟨rr⟩ spells one consonant
    ("jaime", r"ˈʒaj"),     # ⟨m⟩ before a vowel opens the next syllable
    ("quinze", r"ˈk"),      # the ⟨u⟩ of ⟨qu⟩ is no vowel
    ("braille", r"ˈbɾaj"),  # ⟨ll⟩ is a geminate, so ⟨l⟩ does not close the ⟨i⟩
]


@pytest.mark.parametrize("lang", ["pt-PT", "pt-BR"])
@pytest.mark.parametrize("word,stressed", CONTROLS)
def test_diphthongs_outside_the_rule_keep_the_glide(lang, word, stressed):
    assert re.search(stressed, G2P(lang).transcribe_word(word))


@pytest.mark.parametrize("lang", ["pt-PT", "pt-BR"])
@pytest.mark.parametrize("word,stressed", CONTROLS)
def test_controls_with_the_plugin(lang, word, stressed, plugin_engine):
    assert re.search(stressed, plugin_engine(lang).transcribe_word(word))


@pytest.mark.parametrize("lang", ["pt-PT", "pt-BR"])
@pytest.mark.parametrize("word", ["lourdes"])
def test_ou_is_outside_the_rule(lang, word):
    # Base X, 2.º gives no ⟨ou⟩ example, and the words of this shape are
    # loans and foreign names. The bundled path keeps ⟨ou⟩ one nucleus and
    # stresses it. The silabificador plugin divides lo-ur-des, so this
    # control holds for the bundled splitter only.
    ipa = G2P(lang).transcribe_word(word)
    assert re.match(r"ˈlo", ipa), ipa


@pytest.mark.parametrize("word, ipa", [
    # Infopédia: rwĩˈdad(ə), kwĩsiˈdir, triũˈfal, rəĩpriˈmir
    ("ruindade", "ʁwĩˈdadɨ"), ("coincidir", "kwĩsiˈdiɾ"), ("triunfal", "tɾiũˈfaɫ"),
    ("reimprimir", "ʁɨĩpɾiˈmiɾ"),
    # No hiatus where a vowel follows the nasal, and in ⟨qui gui⟩
    ("queimar", "kejˈmaɾ"), ("quinta", "ˈkĩtɐ"), ("seguinte", "sɨˈɡĩtɨ"),
])
def test_an_atonic_vowel_before_a_nasal_coda_is_a_nucleus(word, ipa):
    assert G2P("pt-PT").transcribe_word(word) == ipa


def test_an_atonic_closed_vowel_keeps_the_glide_in_pt_br():
    # Base XIV, 1.º: the spelling does not tell an atonic ⟨i u⟩ in hiatus
    # from a diphthong (arruinar, faiscar).
    assert G2P("pt-BR").transcribe_word("ruindade").startswith("ʁuj̃ˈda")


def test_ext_barrancos_and_galician_do_not_declare_the_rule():
    from orthography2ipa import get
    for code in ("gl-ES", "ext-PT-x-barranco", "mwl", "pt-PT-x-medieval"):
        stress = get(code).stress
        assert stress is None or stress.closed_hiatus is None, code


def test_pt_specs_declare_the_rule():
    from orthography2ipa import get
    for code in ("pt-PT", "pt-BR", "pt-PT-x-lisbon", "pt-BR-x-sp", "pt-UY"):
        rule = get(code).stress.closed_hiatus
        assert rule.pairs == ("ai", "au", "ei", "eu", "iu", "oi", "ui")
        assert (*rule.onsets, *rule.atonic_onsets)[0] == "nh"
        assert rule.codas == ("l", "m", "n", "r", "z")


# Infopédia (Porto Editora), pt-PT pronunciations: the atonic ⟨i⟩ of a
# derivative of bainha keeps the hiatus before ⟨nh⟩.
INFOPEDIA_ATONIC_NH = {"bainhar": "bɐiˈɲaɾ", "embainhar": "ẽbɐiˈɲaɾ"}


@pytest.mark.parametrize("word,ipa", sorted(INFOPEDIA_ATONIC_NH.items()))
def test_atonic_i_before_nh_keeps_the_hiatus_in_pt_pt(word, ipa):
    assert G2P("pt-PT").transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", sorted(INFOPEDIA_ATONIC_NH.items()))
def test_atonic_i_before_nh_with_the_plugin(word, ipa, plugin_engine):
    assert plugin_engine("pt-PT").transcribe_word(word) == ipa


@pytest.mark.parametrize("lang", ["pt-PT", "pt-BR"])
def test_geminate_after_the_glide_keeps_the_diphthong(lang):
    # pt-PT splits brai.lle and pt-BR brail.le; both keep ⟨ai⟩ in one syllable.
    sylls = G2P(lang)._interpreter.syllables("braille")
    assert sylls[0].startswith("brai"), sylls
