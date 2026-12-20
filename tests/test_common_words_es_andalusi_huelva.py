"""Common words of western Andalusian Spanish and two Huelva villages.

Every expected form follows the ALEA VI maps (Llorente, Alvar & Mondéjar 1973),
read from the page images, and Salvador Plans (1981, p. 228). The cite
«map N (PDF p. P)» names the map and the page of the facsimile PDF. A word
stands alone before a pause, so a final -r, -l, -d and -s is lost.
"""
import pytest

from orthography2ipa.g2p import G2P

# es-ES-x-andalusi-w: /x/ = [h] (map 1716, PDF p. 189); final -l, -r lost
# (maps 1699, 1700, PDF p. 181); final -d lost (map 1690, PDF p. 173); final
# -s lost before a pause (map 1718, PDF p. 190); seseo (spec default).
WEST = [
    ("casa", "ˈkasa"),
    ("cielo", "ˈsjelo"),
    ("zapato", "saˈpato"),
    ("sol", "ˈso"),
    ("mujer", "muˈhe"),
    ("comer", "koˈme"),
    ("árbol", "ˈaɾβo"),
    ("pared", "paˈɾe"),
    ("verdad", "beɾˈða"),
    ("hijo", "ˈiho"),
    ("gente", "ˈhente"),
    ("jamón", "haˈmoŋ"),
    ("llave", "ˈʝaβe"),
    ("caballo", "kaˈβaʝo"),
    ("calle", "ˈkaʝe"),
    ("mismo", "ˈmihmo"),
]

# es-ES-x-encinas (H 100): distinción (map 1705, PDF p. 184); /ʎ/ apart from
# /ʝ/ (Salvador Plans 1981, p. 228); /x/ = [ɦ] (map 1716, PDF p. 189); final
# -l, -r, -d lost (maps 1699, 1700, 1690).
ENCINAS = [
    ("casa", "ˈkasa"),
    ("cielo", "ˈθjelo"),
    ("zapato", "θaˈpato"),
    ("sol", "ˈso"),
    ("mujer", "muˈɦe"),
    ("comer", "koˈme"),
    ("árbol", "ˈaɾβo"),
    ("pared", "paˈɾe"),
    ("verdad", "beɾˈða"),
    ("hijo", "ˈiɦo"),
    ("gente", "ˈɦente"),
    ("jamón", "ɦaˈmoŋ"),
    ("llave", "ˈʎaβe"),
    ("caballo", "kaˈβaʎo"),
    ("calle", "ˈkaʎe"),
    ("mismo", "ˈmihmo"),
]

# es-ES-x-sansilv (H 501): ceceo (map 1705, PDF p. 184); /x/ = [h] (map 1716,
# PDF p. 189); final -l, -r, -d lost; /l/, /ɾ/ before a consonant are [ɹ]
# (map 1720, PDF p. 191).
SANSILV = [
    ("casa", "ˈkaθa"),
    ("cielo", "ˈθjelo"),
    ("zapato", "θaˈpato"),
    ("sol", "ˈθo"),
    ("mujer", "muˈhe"),
    ("comer", "koˈme"),
    ("árbol", "ˈaɹβo"),
    ("pared", "paˈɾe"),
    ("verdad", "beɹˈða"),
    ("hijo", "ˈiho"),
    ("gente", "ˈhente"),
    ("jamón", "haˈmoŋ"),
    ("llave", "ˈʝaβe"),
    ("caballo", "kaˈβaʝo"),
    ("calle", "ˈkaʝe"),
    ("mismo", "ˈmihmo"),
]

# A final -s is [s] before a vowel (map 1707, PDF p. 185: voiceless s at H 100
# and most Huelva points; the interdental in the ceceo zone, H 501) and is lost
# before a pause (map 1718, PDF p. 190). Before a consonant it is [h] (Lipski
# 2018, p. 501).
SENTENCES = [
    ("es-ES-x-andalusi-w", "los ojos", "los ˈoho"),
    ("es-ES-x-andalusi-w", "las casas", "lah ˈkasa"),
    ("es-ES-x-encinas", "los ojos", "los ˈoɦo"),
    ("es-ES-x-encinas", "las casas", "lah ˈkasa"),
    ("es-ES-x-sansilv", "los ojos", "loθ ˈoho"),
    ("es-ES-x-sansilv", "las casas", "lah ˈkaθa"),
]


@pytest.mark.parametrize("word, expected", WEST)
def test_western_andalusian_word(word, expected):
    assert G2P("es-ES-x-andalusi-w").transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", ENCINAS)
def test_encinasola_word(word, expected):
    assert G2P("es-ES-x-encinas").transcribe_word(word) == expected


@pytest.mark.parametrize("word, expected", SANSILV)
def test_san_silvestre_word(word, expected):
    assert G2P("es-ES-x-sansilv").transcribe_word(word) == expected


@pytest.mark.parametrize("lang, text, expected", SENTENCES)
def test_final_s_in_a_sentence(lang, text, expected):
    assert G2P(lang).transcribe(text) == expected


def test_encinasola_keeps_yo_apart_from_calle():
    assert G2P("es-ES-x-encinas").transcribe_word("yo") == "ˈʝo"
