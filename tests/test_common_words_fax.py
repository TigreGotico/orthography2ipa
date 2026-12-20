"""A Fala (fax) in the orthography of the Universidad de Extremadura.

The expected strings come from the examples and rulings of Carrasco González
(2024, Limite 18, pp. 99-105), not from the engine. Stress follows the
written accent, or else the Castilian rule that p. 105 (Acentuación 2) names:
a word that ends in a vowel, n or s is stressed on the penultimate syllable,
any other word on the last one. The base spec reads the norm as lagarteiru
and mañegu speakers do. fax-x-valverd, fax-x-lagart and fax-x-manhegu state
the differences of their villages.
"""
from functools import lru_cache

import pytest

from orthography2ipa import G2P, registry

LECTS = ["fax", "fax-x-valverd", "fax-x-lagart", "fax-x-manhegu"]

# word -> IPA of the base spec; § and page are those of Carrasco González (2024).
BASE = {
    # p. 100, rule 1: stressed ⟨é ó⟩ are the mid vowels [e o]
    "casa": "ˈkaza",          # §7.1 p. 102: intervocalic ⟨s⟩ is [z]
    "véllu": "ˈbeʎu",         # p. 100 rule 1; ⟨v⟩ [b], ⟨ll⟩ [ʎ] §9 p. 103
    "amigu": "aˈmiɣu",        # p. 100 rule 1; ⟨g⟩ between vowels lenites
    "pórta": "ˈpoɾta",        # p. 100 rule 1
    "adultu": "aˈðultu",      # p. 100 rule 1; ⟨d⟩ between vowels lenites
    "léiti": "ˈlejti",        # p. 100 rule 1, p. 104 Acentuación 1.2: éi is a diphthong
    "péitu": "ˈpejtu",        # p. 100 rule 2
    "póicu": "ˈpojku",        # p. 100 rule 2, p. 104 Acentuación 1.2: [oi]
    "meu": "ˈmew",            # p. 100 rule 2
    "cuchinu": "kuˈtʃinu",    # p. 101 rule 4: atonic u, penultimate stress (p. 105)
    "vélla": "ˈbeʎa",         # p. 101 rule 4
    "passal": "paˈsal",       # §7.1 p. 102: ⟨ss⟩ is [s]; final ⟨l⟩ is stressed (p. 105)
    "sédi": "ˈseði",          # §7.1 p. 102: initial ⟨s⟩ is [s]
    "mósca": "ˈmoska",        # §7.1 p. 102: ⟨s⟩ after a vowel and before a consonant is [s]
    "quéiju": "ˈkejʒu",       # §7.2 p. 102: ⟨j⟩ is [ʒ]
    "quéixa": "ˈkejʃa",       # §7.2 p. 102: ⟨x⟩ is [ʃ]
    "naranjéira": "naɾanˈʒejɾa",  # §7.3 p. 102-103: ⟨j⟩ after ⟨n⟩
    "naridzis": "naˈɾiðis",   # §7.5 p. 103: ⟨dz⟩ is [d], lenited between vowels
    "dzagal": "daˈɣal",       # §7.5 p. 103: ⟨dz⟩ is [d]
    "zapatu": "θaˈpatu",      # §7.5 p. 103: ⟨z⟩ before a is [θ]
    "ya": "ˈʝa",             # §8 p. 103: ⟨y⟩ is [ʝ]
    "collél": "koˈʎel",       # §9 p. 103: ⟨ll⟩ is [ʎ]
    "puñu": "ˈpuɲu",          # §9 p. 103: ⟨ñ⟩ is [ɲ]
    "unha": "ˈuŋa",          # §9 p. 103: ⟨nh⟩ is [ŋ]
    "hómi": "ˈomi",           # §10 p. 104: ⟨h⟩ is silent
    "viñu": "ˈbiɲu",          # §10 p. 104: ⟨v⟩ is [b]
    "cabra": "ˈkabɾa",        # §10 p. 104: ⟨b⟩ is [b]
    "caixa": "ˈkajʃa",        # §11 p. 104: ⟨x⟩ is [ʃ]
    "estréla": "esˈtɾela",    # Acentuación 1.1 p. 104: tonic é; atonic e is [e] here
    "deixal": "dejˈʃal",      # §6 p. 102, Acentuación 1.2 p. 104: [ei] in San Martín
    "déixu": "ˈdejʃu",        # Acentuación 1.2 p. 104: [ei] in San Martín and Eljas
    "jhóta": "ˈχota",         # §7.4 p. 103: ⟨jh⟩ is [χ]
    # Grupo Xálima (2018)
    "caça": "ˈkaθa",          # p. 53: ⟨ç⟩ is [θ]
    "poçu": "ˈpoθu",          # p. 39: ⟨ç⟩ is [θ]
    "nossa": "ˈnosa",         # p. 38: ⟨ss⟩ is /s/
    "fumu": "ˈfumu",          # p. 37: F- is kept
    "chãs": "ˈtʃas",          # p. 51: [ˈtʃás] in Eljas and San Martín
    "coraçõs": "koɾaˈθos",    # p. 52: cora[ˈθo]s in Eljas and San Martín; p. 37 «palabras agudas»
    "coraçõ": "koɾaˈθõ",      # p. 37: coraçõ is an oxytone
    "chã": "ˈtʃã",            # p. 37: chã is an oxytone; p. 51 [ˈtʃãŋs] writes ã
    "irmã": "iɾˈmã",          # p. 37: a final ⟨ã⟩ is stressed
    "cantau": "kanˈtaw",      # p. 56: cantau; p. 55 the -ado ending
    "cidai": "θiˈðaj",        # p. 55 cidai; Costas González 1992, p. 94 cidai
    "animais": "aniˈmajs",    # p. 37 animais, with the plural of -al
    "metai": "meˈtaj",        # p. 55: metai
    "bebéu": "beˈβew",        # p. 100 rule 2: éu is a tonic diphthong
    "cuéllu": "ˈkweʎu",       # p. 100 rule 2: ué is a rising diphthong
    "o hómi da casa": "o ˈomi da ˈkaza",  # p. 101 rule 5: o and da are atonic
    "o cantau de que": "o kanˈtaw de ke",  # p. 101 rule 5: o, de and que are atonic
}

# differences of a village from the base
DELTA = {
    "fax-x-valverd": {
        "casa": "ˈkasa",              # §7.1 p. 102: Valverde [s]
        "o hómi da casa": "o ˈomi da ˈkasa",  # §7.1 p. 102: Valverde [s]
        "quéiju": "ˈkejʃu",           # §7.2 p. 102: Valverde [ʃ]
        "naranjéira": "naɾanˈʃejɾa",  # §7.2 p. 102: ⟨j⟩ is [ʃ]; no [dʒ] (§7.3)
        "naridzis": "naˈɾiθis",       # §7.5 p. 103: Valverde [θ]
        "dzagal": "θaˈɣal",           # §7.5 p. 103: Valverde [θ]
        "chãs": "ˈtʃãŋs",             # Grupo Xálima p. 51: [ˈtʃãŋs]
        "coraçõs": "koɾaˈθõŋs",       # Grupo Xálima p. 52: cora[ˈθõŋ]s
        "coraçõ": "koɾaˈθõ",
    },
    "fax-x-lagart": {
        "naranjéira": "naɾanˈdʒejɾa",  # §7.3 p. 102-103: Eljas [dʒ]
        "deixal": "diˈʃal",            # §6 p. 102, p. 104: Eljas [i]
    },
    "fax-x-manhegu": {
        "naranjéira": "naɾanˈdʒejɾa",  # §7.3 p. 102-103: San Martín [dʒ]
    },
}

CASES = [(lect, word, DELTA.get(lect, {}).get(word, ipa))
         for lect in LECTS for word, ipa in BASE.items()]


@lru_cache(maxsize=None)
def engine(lect):
    return G2P(lect)


@pytest.mark.parametrize("lect, word, ipa", CASES,
                         ids=[f"{lect}-{word}" for lect, word, _ in CASES])
def test_word(lect, word, ipa):
    assert engine(lect).transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("deixaba", "diˈʃaβa"),  # §6 p. 102: Eljas [i]
    ("deixí", "diˈʃi"),      # §6 p. 102: Eljas [i]
])
def test_lagarteiru_atonic_ei_is_i(word, ipa):
    assert engine("fax-x-lagart").transcribe(word) == ipa


@pytest.mark.parametrize("word", ["deixaba", "deixí"])
def test_manhegu_atonic_ei_is_a_diphthong(word):
    # Acentuación 1.2 p. 104: deixal is [ei] in San Martín
    assert engine("fax-x-manhegu").transcribe(word).startswith("dej")


def test_accented_ei_is_a_diphthong_in_every_lect():
    # Acentuación 1.2 p. 104: déixu is [ei] in San Martín and Eljas
    assert [engine(lect).transcribe("déixu") for lect in LECTS] == ["ˈdejʃu"] * 4


def test_lect_aliases():
    assert registry.resolve("fax-x-valverdeiru") == "fax-x-valverd"
    assert registry.resolve("fax-x-lagarteiru") == "fax-x-lagart"


def test_lect_quality_and_location():
    for lect, latitude in [("fax-x-valverd", 40.2221), ("fax-x-lagart", 40.21648),
                           ("fax-x-manhegu", 40.21241)]:
        spec = registry.get(lect)
        assert spec.quality == "research"
        assert spec.location.latitude == latitude


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word, ipa", [
    ("nari", "naˈɾi"),      # thesis entry 174 NARÍ [na.ˈɾi]; the norm writes no accent
    ("carcil", "ˈkaɾθil"),  # Carrasco González 2023 writes cárcil
])
@pytest.mark.xfail(strict=True, reason=(
    "the 2024 norm never accents a tonic a, i or u, so the Castilian default "
    "cannot recover the stress of narí and cárcil"))
def test_unaccented_word_with_unexpected_stress(lect, word, ipa):
    assert engine(lect).transcribe(word) == ipa


@pytest.mark.xfail(strict=True, reason=(
    "the stress mark falls after the onset ⟨nh⟩ [ŋ]: the syllable judge treats "
    "[ŋ] as a coda segment, and gl-ES has the same defect"))
def test_stress_mark_stands_before_the_onset_nh():
    assert engine("fax").transcribe("dinheiru") == "diˈŋejɾu"


# Lexicon thesis (fala_lexico_diferencial_valdexalima_tesis.pdf), entry 38: VIEIRU [ˈbjei̯.ɾu].
# An accented ⟨éi⟩ after a glide stays one diphthong (Carrasco 2024, p. 104, Acentuación 1.2).
@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word, ipa", [("viéiru", "ˈbjejɾu"), ("buéi", "ˈbwej")])
def test_accented_ei_after_a_glide(lect, word, ipa):
    assert engine(lect).transcribe_word(word) == ipa


def test_atonic_le_and_por():
    # Carrasco 2024, p. 101, rule 5 example: «non [nun] le deixaban»; the tesoro p. 56 names por.
    assert engine("fax").transcribe("le deixaban por a casa") == "le dejˈʃaβan poɾ a ˈkaza"


@pytest.mark.xfail(strict=True, reason=(
    "A final -ais is stressed (chegais, cidais), but the imperfect chegabais is paroxytone "
    "(Costas González 1992, pp. 94 and 105); the spelling does not show the difference."))
def test_imperfect_abais_is_paroxytone():
    assert engine("fax").transcribe_word("chegabais") == "tʃeˈɣaβajs"


# A rising glide before a falling diphthong makes one syllable.
@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word, ipa", [
    ("cuairil", "kwajˈɾil"),        # lexicon thesis entry 186: [kwai̯.ˈɾil]
    ("universiai", "unibeɾˈsjaj"),  # Grupo Xálima 2018, p. 54
    ("anunciau", "anunˈθjaw"),      # participle in -au from a lost d (p. 56 cantau)
    ("fieitais", "fjejˈtajs"),      # Costas González 1992, p. 91
])
def test_glide_before_falling_diphthong(lect, word, ipa):
    assert engine(lect).transcribe_word(word) == ipa
