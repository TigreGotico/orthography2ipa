"""ext: OSCEC spellings of estremeñu to IPA.

Expected values come from the letter table of Carmona García (2017), Ortografía
del extremeño (OSCEC), id carmona_garcia2017_oscec. §n is the section, p. n the
printed page (equal to the PDF page). Stress follows §§65-66, 71 (pp. 57-60).
The engine keeps the Spanish lenition of b, d and g after a vowel, the Spanish
[ŋ] before a velar and the Spanish [r] after n, l and s.
"""
import pytest

from orthography2ipa.g2p import G2P

G = G2P("ext")

CASES = [
    # §7 pp. 14-15: b, d lenition; p. 14 vidi /ˈbid̪I/: final unstressed i is [ɪ] (inferred)
    ("vidi", "ˈbiðɪ"),
    # §7 p. 15, §23 p. 31: y is [ʝ]
    ("maya", "ˈmaʝa"),
    # §7 p. 15: ñ is [ɲ]
    ("daña", "ˈdaɲa"),
    # §7 p. 15, §16 p. 24: j is [h]
    ("paja", "ˈpaha"),
    # §21 p. 29: z is [ð]; ⟨ei⟩ is a falling diphthong; p. 14 azeiti /aˈðeit̪I/: final i is [ɪ]
    ("azeiti", "aˈðei̯tɪ"),
    # §7 p. 15, §14 p. 22: f is [ɸ]; ⟨í⟩ carries the stress
    ("felís", "ɸeˈlis"),
    # §14 p. 22, §33 p. 37: [ɸ] and a single r after a consonant is [ɾ]
    ("frol", "ˈɸɾol"),
    # §8 a p. 16: c before a is [k]; p. 39 aptu [ˈaʰt̪ʰʊ]: final unstressed u is [ʊ]; n before k is [ŋ]
    ("brancu", "ˈbɾaŋkʊ"),
    # §8 p. 16, §20 p. 28: ç is [θ]; v between vowels is [β]
    ("cabeça", "kaˈβeθa"),
    ("caçal", "kaˈθal"),
    # §8 p. 16: g before i is [h]; §33 p. 37: r before a consonant is [ɾ]
    ("giernu", "ˈhjeɾnʊ"),
    # §8 p. 16: g before e is [h]; §35 p. 39: s before a consonant is [h] (inferred)
    ("gestu", "ˈhehtʊ"),
    # §8 p. 16, §9 p. 17: gu before i is [ɡ]; §34 p. 37: s between vowels is [z]
    ("guisu", "ˈɡizʊ"),
    ("casa", "ˈkaza"),
    # §9 p. 17, §26 p. 33: ss is [s]
    ("massa", "ˈmasa"),
    # §9 p. 17: rr is [r]
    ("perru", "ˈperʊ"),
    ("carru", "ˈkarʊ"),
    # §9 p. 17, §24 p. 32: ll is [ʎ]
    ("llavi", "ˈʎaβɪ"),
    # §65 a p. 57: oxytone words (ordenaol, zahoril)
    ("dotol", "doˈtol"),
    ("salil", "saˈlil"),
    ("hermosu", "heɾˈmozʊ"),
    # §23 p. 31: y before u; g between vowels is lenited
    ("yugu", "ˈʝuɣʊ"),
    # §7 p. 15, §17 p. 24: x is [h]
    ("xaramagu", "haɾaˈmaɣʊ"),
    # §7 p. 15: z is [ð]
    ("zurdu", "ˈðuɾðʊ"),
    # §8 p. 16: c before e is [θ]
    ("celebru", "θeˈleβɾʊ"),
    # §8 d p. 16 estudiu; the final unstressed u is [ʊ] (pp. 39, 89, 138)
    ("estudiu", "ehˈtuðjʊ"),
    # §15 p. 23: h is [h]; §34 p. 37: s between vowels is [z]
    ("hesa", "ˈheza"),
    ("huegu", "ˈhweɣʊ"),
    # §66 p. 58: a written accent marks the stress
    ("méndigu", "ˈmendiɣʊ"),
    ("libertá", "liβeɾˈta"),
    ("javalín", "haβaˈlin"),
    # §71 p. 60 'No se acentúan' a: an unmarked final falling diphthong is stressed
    ("museu", "muˈzeu̯"),
    ("hazei", "haˈðei̯"),
    ("tirai", "tiˈɾai̯"),
    # §68 p. 59: ou is a diphthong (outubri); §71 a p. 60
    ("outubri", "ou̯ˈtuβɾɪ"),
    ("estou", "ehˈtou̯"),
    ("dou", "ˈdou̯"),
    # §69 p. 59: pueu is a triphthong, stressed on the open vowel e; §71 b p. 60
    ("pueu", "ˈpweu̯"),
    # §71 b p. 60 Paraguai; the last syllable is stressed and carries no accent
    ("Paraguai", "paɾaˈɣwai̯"),
    # §19 d p. 27: qu before a is [kw]; §69 p. 59: quaira is a triphthong word
    ("quandu", "ˈkwandʊ"),
    ("quairu", "ˈkwai̯ɾʊ"),
    ("quairil", "kwai̯ˈɾil"),
    # p. 87 [pɾoβ̞iˈtu]: a stressed final u is [u]; a stressed final i is [i] by symmetry
    ("vi", "ˈbi"),
    # §66 d p. 58: tirurí, escravitú are oxytones with a written accent
    ("tirurí", "tiɾuˈɾi"),
    ("escravitú", "ehkɾaβiˈtu"),
    # §56 p. 49, §68 p. 59: final ii and uu are single nuclei [i̯i], [u̯u]
    ("especii", "ehˈpeθi̯i"),
    ("motuu", "ˈmotu̯u"),
    ("antiguu", "anˈtiɣu̯u"),
]


@pytest.mark.parametrize("word, ipa", CASES)
def test_oscec_word(word, ipa):
    assert G.transcribe_word(word) == ipa


def test_conjunction_i_is_an_atonic_clitic():
    # §55 p. 50: the copulative conjunction is always written i; p. 89 'i ˈð̪o': it is unstressed.
    assert G.transcribe("el perru i la gata") == "el ˈperʊ i la ˈɣata"


def test_r_after_aspirated_s_is_a_trill():
    # §33 a, p. 37: r after s is /r/ (israelín, desrabillau); §35 p. 39: coda s aspirates (inferred).
    assert G.transcribe_word("desrabillau") == "dehraβiˈʎau̯"


def test_s_between_vowels_across_a_word_boundary_is_voiced():
    # §8 d p. 16: mas acá, las ovejas; §34 p. 37: las ojas.
    assert G.transcribe("mas acá") == "ˈmaz aˈka"
    assert G.transcribe("las ovejas") == "laz oˈβehas"
    assert G.transcribe("las ojas") == "laz ˈohas"


def test_s_before_a_consonant_across_a_word_boundary_stays_s():
    # §34 p. 37: s at the end of a syllable is /s/; p. 89 keeps final [s] before a pause.
    assert G.transcribe("mas casa") == "ˈmas ˈkaza"


ACCENTED_DIPHTHONGS = [
    # §71 b p. 60: abrigüeis is in the same list as Paraguai (no accent, stress on ei)
    ("abrigüeis", "aβɾiˈɣwei̯s"),
    # p. 39 cáussula; p. 41 alvéitari; p. 89 salteáus: the accent is on the first vowel of a falling diphthong
    ("cáussula", "ˈkau̯sula"),
    ("alvéitari", "alˈβei̯taɾɪ"),
    ("salteáus", "salteˈau̯s"),
    # §51 p. 43: piiendu, piiera have a semiconsonant i; §56 p. 49 limits [i̯i] to the end of a word
    ("piiendu", "piˈjendʊ"),
    ("piiera", "piˈjeɾa"),
]


@pytest.mark.parametrize("word, ipa", ACCENTED_DIPHTHONGS)
def test_diphthong_spelling(word, ipa):
    assert G.transcribe_word(word) == ipa


def test_object_clitic_lu_is_atonic():
    # §77 p. 62: palrá-lu, the infinitive before an l-clitic; lu is the unstressed object pronoun
    assert G.transcribe("palrá-lu") == "palˈra lʊ"


ROUND_FOUR = [
    # p. 82: «te hay descubiertu»; a final ⟨y⟩ after a vowel closes a falling diphthong
    ("hay", "ˈhai̯"),
    ("muy", "ˈmui̯"),
    # §74 d p. 61: hiei, hieis, hiein are one syllable, like veis, leis, creis
    ("hiei", "ˈʝei̯"),
    ("hieis", "ˈʝei̯s"),
    # §66 c p. 58: saliáis carries the accent on á
    ("saliáis", "saˈljai̯s"),
    # §56 p. 49: final ⟨uu⟩ is [u̯u]; the plural keeps it
    ("antiguus", "anˈtiɣu̯us"),
]


@pytest.mark.parametrize("word, ipa", ROUND_FOUR)
def test_round_four_words(word, ipa):
    assert G.transcribe_word(word) == ipa


@pytest.mark.parametrize("text, ipa", [
    # §77 p. 62 and §102 p. 77: the enclitic series mi mus, ti vus, lu/llu, la/lla, li/lli is atonic
    ("cogé-li", "koˈhe lɪ"),
    ("sacá-lla", "saˈka ʎa"),
    # p. 49: the proclitic mos
    ("mos pegarun", "mos peˈɣaɾun"),
])
def test_enclitics_are_atonic(text, ipa):
    assert G.transcribe(text) == ipa


@pytest.mark.xfail(strict=True, reason=(
    "p. 43 puts puiendu with piiendu: the i is semiconsonantal, [puˈjendʊ]; "
    "the ⟨ui⟩ grapheme gives [wi]."))
def test_puiendu_semiconsonant_i():
    assert G.transcribe_word("puiendu") == "puˈjendʊ"
