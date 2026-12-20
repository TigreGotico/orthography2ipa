"""ext: OSCEC spellings of estremeñu to IPA.

Expected values come from the letter table of Carmona García (2017), Ortografía
del extremeño (OSCEC), id carmona_garcia2017_oscec. §n is the section, p. n the
printed page (equal to the PDF page). Stress follows §§65-66, 71 (pp. 57-59).
The engine keeps the Spanish lenition of b, d and g after a vowel, the Spanish
[ŋ] before a velar and the Spanish [r] after n, l and s.
"""
import pytest

from orthography2ipa.g2p import G2P

G = G2P("ext")

CASES = [
    # §7 p. 14-15 and p. 14 vidi /ˈbid̪I/: b, d lenition, final unstressed i is [ɪ]
    ("vidi", "ˈbiðɪ"),
    # §7 p. 15, §23 p. 30: y is [ʝ]
    ("maya", "ˈmaʝa"),
    # §7 p. 15: ñ is [ɲ]
    ("daña", "ˈdaɲa"),
    # §§15-17 pp. 23-24: j is [h]
    ("paja", "ˈpaha"),
    # §21 p. 29: z is [ð]; ⟨ei⟩ is a falling diphthong; p. 14 final i is [ɪ]
    ("azeiti", "aˈðei̯tɪ"),
    # §7 p. 15, §14 p. 22: f is [ɸ]; ⟨í⟩ carries the stress
    ("felís", "ɸeˈlis"),
    # §14 p. 22, §33 p. 37: [ɸ] and a single r after a consonant is [ɾ]
    ("frol", "ˈɸɾol"),
    # §8 p. 16: c before a is [k]; p. 14 final u is [ʊ]; n before k is [ŋ]
    ("brancu", "ˈbɾaŋkʊ"),
    # §8 p. 16, §20 p. 28: ç is [θ]; v between vowels is [β]
    ("cabeça", "kaˈβeθa"),
    ("caçal", "kaˈθal"),
    # §8 p. 16: g before i is [h]; §33 p. 37: r before a consonant is [ɾ]
    ("giernu", "ˈhjeɾnʊ"),
    # §8 p. 16: g before e is [h]; §35 pp. 38-39: s before a consonant is [h]
    ("gestu", "ˈhehtʊ"),
    # §8 p. 16, §9 p. 17: gu before i is [ɡ]; §34 p. 37: s between vowels is [z]
    ("guisu", "ˈɡizʊ"),
    ("casa", "ˈkaza"),
    # §9 p. 17, §26 p. 33: ss is [s]
    ("massa", "ˈmasa"),
    # §9 p. 17: rr is [r]
    ("perru", "ˈperʊ"),
    ("carru", "ˈkarʊ"),
    # §9 p. 17, §24 p. 31: ll is [ʎ]
    ("llavi", "ˈʎaβɪ"),
    # §65 pp. 57-58: a final l makes the word oxytone
    ("dotol", "doˈtol"),
    ("salil", "saˈlil"),
    ("hermosu", "heɾˈmozʊ"),
    # §23 p. 30: y before u; g between vowels is lenited
    ("yugu", "ˈʝuɣʊ"),
    # §§15-17 pp. 23-24: x is [h]
    ("xaramagu", "haɾaˈmaɣʊ"),
    # §7 p. 15: z is [ð]
    ("zurdu", "ˈðuɾðʊ"),
    # §8 p. 16: c before e is [θ]
    ("celebru", "θeˈleβɾʊ"),
    # p. 14: final iu is [jʊ]
    ("estudiu", "ehˈtuðjʊ"),
    # §§15-17 pp. 23-24: h is [h]; s between vowels is [z]
    ("hesa", "ˈheza"),
    ("huegu", "ˈhweɣʊ"),
    # §66 p. 58: a written accent marks the stress
    ("méndigu", "ˈmendiɣʊ"),
    ("libertá", "liβeɾˈta"),
    ("javalín", "haβaˈlin"),
    # §71 p. 59 'No se acentúan' a: an unmarked final falling diphthong is stressed
    ("museu", "muˈzeu̯"),
    ("hazei", "haˈðei̯"),
    ("tirai", "tiˈɾai̯"),
    # §71 p. 59: a triphthong carries no accent
    ("quairu", "ˈkai̯ɾʊ"),
]


@pytest.mark.parametrize("word, ipa", CASES)
def test_oscec_word(word, ipa):
    assert G.transcribe_word(word) == ipa


def test_conjunction_i_is_an_atonic_clitic():
    # §55 (printed number 58), p. 50: the copulative conjunction is always written i.
    assert G.transcribe("el perru i la gata") == "el ˈperʊ i la ˈɣata"


def test_r_after_aspirated_s_is_a_trill():
    # §33 a, p. 37: r after s is /r/ (israelín, desrabillau); §35 pp. 38-39: coda s aspirates.
    assert G.transcribe_word("desrabillau") == "dehraβiˈʎau̯"
