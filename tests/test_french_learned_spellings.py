"""French spellings whose reading a rule of the fr-FR spec gives.

Each block is cited by page from Martinon, *Comment on prononce le français*
(Larousse, 1913), read in the archive.org scan
(https://archive.org/details/commentonprononc00martuoft), or by entry from the
TLFi (https://www.cnrtl.fr/definition/, section "Prononciation et
orthographe"). The expected IPA is written here, never read back from the
engine, and each rule has counter-cases. A reading that belongs to one stem
(village, baptême, aiguille) is in the French fragment of o2i-lexicons.
"""
import pytest

import orthography2ipa as o2i


def _t(text, code="fr-FR"):
    return o2i.transcribe(text, code)


# Martinon (1913: 137-139): final ⟨-éen⟩ and ⟨-yen⟩ have the vowel of vin,
# in the plural too. 138: ⟨-ient⟩ and ⟨-ience⟩ have the vowel of vent.
@pytest.mark.parametrize("text, expected", [
    ("moyen", "mwajɛ̃"), ("moyens", "mwajɛ̃"), ("européen", "øʁɔpeɛ̃"),
    ("science", "sjɑ̃s"), ("orient", "ɔʁjɑ̃"), ("patient", "pasjɑ̃"),
    ("patience", "pasjɑ̃s"), ("client", "klijɑ̃"),
    ("quotient", "kɔsjɑ̃"),
    # Counter-cases: the forms of tenir and venir, and plain ⟨-ien⟩.
    ("tient", "tjɛ̃"), ("vient", "vjɛ̃"), ("bien", "bjɛ̃"),
    ("contient", "kɔ̃tjɛ̃"), ("obtient", "ɔptjɛ̃"),
])
def test_en_after_i_y_and_e_acute(text, expected):
    assert _t(text) == expected


# Martinon (1913: 187-189): after an obstruent and a liquid ⟨i⟩ stays a vowel.
@pytest.mark.parametrize("text, expected", [
    ("oublier", "ublije"), ("ouvrier", "uvʁije"), ("prière", "pʁijɛʁ"),
    ("adrien", "adʁijɛ̃"),
    ("premier", "pʁəmje"), ("dernier", "dɛʁnje"), ("chien", "ʃjɛ̃"),
])
def test_i_after_a_cluster_is_a_vowel(text, expected):
    assert _t(text) == expected


# Martinon (1913: 333-338): ⟨t⟩ before ⟨i⟩ and a vowel is [s] in learned
# words and in ⟨-tion-⟩, never after ⟨s⟩.
@pytest.mark.parametrize("text, expected", [
    ("national", "nasjɔnal"), ("initial", "inisjal"),
    ("ambitieux", "ɑ̃bisjø"), ("tertiaire", "tɛʁsjɛʁ"),
    ("vénitien", "venisjɛ̃"), ("égyptien", "eʒipsjɛ̃"),
    ("démocratie", "demɔkʁasi"), ("bestiaux", "bɛstjo"),
    ("antiallergique", "ɑ̃tjalɛʁʒik"),
    ("chrétien", "kʁetjɛ̃"), ("soutien", "sutjɛ̃"), ("entretien", "ɑ̃tʁətjɛ̃"),
    ("question", "kɛstjɔ̃"), ("gestionnaire", "ʒɛstjɔnɛʁ"),
    ("partie", "paʁti"), ("amitié", "amitje"), ("bénitier", "benitje"), ("étions", "etjɔ̃"),
])
def test_t_before_i_and_a_vowel(text, expected):
    assert _t(text) == expected


# Martinon (1913: 74, 132): word-initial ⟨emm-⟩ and ⟨enn-⟩ keep the nasal
# vowel, but not in ennemi; elsewhere ⟨e⟩ before ⟨nn⟩ or ⟨mm⟩ is open.
@pytest.mark.parametrize("text, expected", [
    ("emmener", "ɑ̃məne"), ("ennui", "ɑ̃nɥi"), ("ennoblir", "ɑ̃nɔbliʁ"),
    ("moyenne", "mwajɛn"), ("gemme", "ʒɛm"), ("femme", "fam"), ("ennemi", "ɛnəmi"),
    ("évidemment", "evidamɑ̃"), ("récemment", "ʁesamɑ̃"),
])
def test_e_before_a_doubled_nasal(text, expected):
    assert _t(text) == expected


# TLFi, OBTENIR, OBSERVER, ABSURDE: [p] before a voiceless consonant.
# SUBSISTER is [sybziste]: the ⟨b⟩ stays voiced there.
# Martinon (1913: 210): ⟨b⟩ is mute in a final ⟨-omb⟩.
@pytest.mark.parametrize("text, expected", [
    ("absolument", "apsɔlymɑ̃"), ("obtenir", "ɔptəniʁ"),
    ("obscur", "ɔpskyʁ"), ("plomb", "plɔ̃"), ("subsister", "sybsiste"),
    ("objet", "ɔbʒɛ"), ("table", "tabl"), ("club", "klyb"),
    ("jambe", "ʒɑ̃b"), ("tombes", "tɔ̃b"), ("plombs", "plɔ̃"),
])
def test_b_before_a_voiceless_consonant(text, expected):
    assert _t(text) == expected


# Martinon (1913: 270): ⟨ill⟩ is [il] at the start of a word.
@pytest.mark.parametrize("text, expected", [
    ("illusion", "ilyzjɔ̃"), ("illégal", "ileɡal"),
    ("famille", "famij"), ("fille", "fij"), ("billet", "bijɛ"),
])
def test_ill_with_l(text, expected):
    assert _t(text) == expected


# Martinon (1913: 275): ⟨mn⟩ is [n] in automne, and [mn] in automnal and in
# the recent words.
@pytest.mark.parametrize("text, expected", [
    ("automnes", "otɔn"), ("automne", "otɔn"), ("automnal", "otɔmnal"),
    ("hymne", "imn"), ("calomnie", "kalɔmni"), ("indemne", "ɛ̃dɛmn"),
    ("amnistie", "amnisti"),
])
def test_mn(text, expected):
    assert _t(text) == expected


# Martinon (1913: 215, 330): final ⟨-spect⟩ is [spɛ]; other final ⟨-ct⟩ sound.
# TLFi, INSTINCT [ɛ̃stɛ̃], DISTINCT [distɛ̃] or [distɛ̃:kt], AMICT [ami].
@pytest.mark.parametrize("text, expected", [
    ("respect", "ʁɛspɛ"), ("aspects", "aspɛ"), ("instinct", "ɛ̃stɛ̃"),
    ("distinct", "distɛ̃"), ("distincte", "distɛ̃kt"),
    ("amict", "ami"), ("amicts", "ami"),
    ("contact", "kɔ̃takt"), ("direct", "diʁɛkt"), ("strict", "stʁikt"),
])
def test_final_ct(text, expected):
    assert _t(text) == expected


# Martinon (1913: 72): the article keeps [e] and its mute consonant inside
# lesquels and mesdames; auxquels is built the same way.
@pytest.mark.parametrize("text, expected", [
    ("lesquels", "lekɛl"), ("desquels", "dekɛl"), ("auxquels", "okɛl"),
    ("mesdames", "medam"), ("presque", "pʁɛsk"), ("escale", "ɛskal"),
])
def test_the_article_inside_a_word(text, expected):
    assert _t(text) == expected


# TLFi, VRAI [vʁɛ], MAI [mɛ]. Martinon (1913: 79-80): final ⟨ai⟩ is open in a
# word of one syllable, but not in j'ai, gai and quai; 86: faisons has a schwa.
@pytest.mark.parametrize("text, expected", [
    ("vrai", "vʁɛ"), ("mai", "mɛ"), ("quai", "ke"), ("gai", "ɡe"),
    ("faisons", "fəzɔ̃"), ("faisait", "fəzɛ"), ("satisfaisant", "satisfəzɑ̃"),
    ("j'ai", "ʒe"), ("chanterai", "ʃɑ̃təʁe"), ("fais", "fɛ"),
    ("maison", "mɛzɔ̃"),
])
def test_ai(text, expected):
    assert _t(text) == expected


# Martinon (1913: 86, 94-95, 232, 304): forms of avoir in ⟨eu-⟩ are [y]; œufs
# and bœufs are [ø bø] in the plural; tous is [tus] as a pronoun.
@pytest.mark.parametrize("text, expected", [
    ("eu", "y"), ("il eut", "il y"), ("ils eurent", "ilz‿yʁ"),
    ("œuf", "œf"), ("œufs", "ø"), ("bœuf", "bœf"), ("bœufs", "bø"), ("oeufs", "ø"),
    ("ils sont tous là", "il sɔ̃ tus la"), ("tous les jours", "tu le ʒuʁ"),
    ("yeux", "jø"), ("feu", "fø"), ("moine", "mwan"),
])
def test_closed_class_words(text, expected):
    assert _t(text) == expected


# Martinon (1913: 319): ⟨s⟩ is [s] after a nasal vowel, and [z] in trans-
# before a vowel.
@pytest.mark.parametrize("text, expected", [
    ("ainsi", "ɛ̃si"), ("bienséance", "bjɛ̃seɑ̃s"),
    ("transhumance", "tʁɑ̃zymɑ̃s"), ("transition", "tʁɑ̃zisjɔ̃"), ("transatlantique", "tʁɑ̃zatlɑ̃tik"),
    ("transi", "tʁɑ̃si"), ("transept", "tʁɑ̃sɛp"), ("penser", "pɑ̃se"),
    ("maison", "mɛzɔ̃"), ("parasite", "paʁazit"),
])
def test_s_between_vowels(text, expected):
    assert _t(text) == expected


# Martinon (1913: 249): the ⟨h⟩ of inhabile and malheur is mute, so the ⟨n⟩
# opens the syllable; the ⟨h⟩ of enhardir is aspirated.
@pytest.mark.parametrize("text, expected", [
    ("bonheur", "bɔnœʁ"), ("bonhomme", "bɔnɔm"), ("inhumain", "inymɛ̃"),
    ("inhabile", "inabil"), ("enhardir", "ɑ̃aʁdiʁ"), ("bonté", "bɔ̃te"),
    ("inviter", "ɛ̃vite"),
])
def test_n_before_a_mute_h(text, expected):
    assert _t(text) == expected


# Martinon (1913: 190): ⟨ay⟩ before ⟨s⟩ is two syllables, as in pays.
@pytest.mark.parametrize("text, expected", [
    ("paysan", "peizɑ̃"), ("paysage", "peizaʒ"), ("payer", "pɛje"),
    ("dépayser", "depeize"),
])
def test_ay_before_s(text, expected):
    assert _t(text) == expected


# The regional specs keep their own vowels in the words above: the nasal
# appendix of the Midi and the fronted nasal vowels of Quebec
# (tests/test_french_regional_features.py cites both).
@pytest.mark.parametrize("tag, text, expected", [
    ("fr-FR-x-midi", "moyen", "mwajɛŋ"),
    ("fr-FR-x-midi", "client", "klijaŋ"), ("fr-FR-x-midi", "science", "sjansə"),
    ("fr-FR-x-midi", "bon ami", "bɔn‿ami"), ("fr-FR-x-midi", "mon ami", "mɔn‿ami"),
    ("fr-CA", "moyen", "mwajẽ"), ("fr-CA", "client", "klijã"),
])
def test_regional_vowels(tag, text, expected):
    assert _t(text, tag) == expected
