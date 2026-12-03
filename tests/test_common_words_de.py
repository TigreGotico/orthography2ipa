"""de-DE: coda devoicing, ⟨chs⟩ as [ks] and native word-initial ⟨v⟩ as [f].

Expected values are the DWDS Aussprache entries saved under
Papers/Languages/Germanic/German/dwds_<word>.html, mapped to the spec's
conventions: a stress mark is added, [ʀ] and [ɐ̯] are [ʁ], [g] is [ɡ], [χ] is
[x], [ʦ] is [ts], and a syllabic [n̩] or [l̩] is [ən] or [əl]. Final devoicing
is the stated rule of the Wuppertal handout (PDF p. 2); ⟨chs⟩ and ⟨v⟩ rest on
the DWDS examples and a count over the cached wikipron gold (see the rule
notes in de-DE.json).
"""
import pytest

from orthography2ipa.g2p import G2P

G = G2P("de-DE")


def _t(word):
    return G.transcribe_word(word)


@pytest.mark.parametrize(
    "word, final",
    [("Hund", "t"), ("Rad", "t"), ("Kind", "t"), ("Weg", "k"),
     ("Tag", "k"), ("Bad", "t"), ("Lob", "p")],
)
def test_word_final_stop_is_voiceless(word, final):
    """DWDS Hund [hʊnt], Rad [ʀaːt], Kind [kɪnt], Weg [veːk], Tag [taːk],
    Bad [baːt], Lob [loːp]."""
    assert _t(word)[-1] == final


def test_stop_before_voiceless_obstruent_is_coda():
    """DWDS Obst [oːpst]: ⟨b⟩ before ⟨st⟩ is in the coda."""
    assert _t("Obst").endswith("pst")


@pytest.mark.parametrize(
    "word, ipa",
    [("Tage", "ˈtaːɡə"), ("Hunde", "ˈhʊndə"), ("Räder", "ˈʁɛdɐ")],
)
def test_vowel_suffix_keeps_stop_voiced(word, ipa):
    """LMU slides: Tage [ta:ɡə] against Tag [ta:k]. The same holds for
    Hunde and Räder: the stop begins the second syllable."""
    assert _t(word) == ipa


@pytest.mark.parametrize(
    "word, stop",
    [("Handtuch", "nt"), ("Radweg", "tv"), ("Mädchen", "ɛt")],
)
def test_coda_before_consonant_across_a_boundary(word, stop):
    """The stop ends the first syllable of a compound or diminutive, so the
    cited coda rule devoices it. No DWDS entry is saved for these words."""
    assert stop in _t(word)


@pytest.mark.parametrize("word", ["Bruder", "Dreck", "Glas", "Gnade"])
def test_onset_cluster_keeps_stop_voiced(word):
    """⟨br dr gl gn⟩ begin a syllable, so the stop is not in the coda."""
    assert _t(word)[1] in "bdɡ"


@pytest.mark.parametrize(
    "word, ipa",
    [("Fuchs", "ˈfʊks"), ("Lachs", "ˈlaks"), ("Wachs", "ˈvaks"),
     ("wachsen", "ˈvaksən"), ("Wechsel", "ˈvɛksəl")],
)
def test_chs_is_ks_in_the_cited_words(word, ipa):
    """DWDS Fuchs [fʊks], Lachs [laks], Wachs [vaks], wachsen [ˈvaksn̩],
    Wechsel [ˈvɛksl̩]."""
    assert _t(word) == ipa


def test_chs_exceptions_leave_inflected_stem_alone():
    """wach + st has a morpheme boundary; the entries match whole words."""
    assert "ks" not in _t("wachst")


@pytest.mark.parametrize(
    "word, ipa",
    [("Vater", "ˈfaːtɐ"), ("Vogel", "ˈfoːɡəl"), ("vier", "ˈfiːʁ"),
     ("Volk", "ˈfɔlk"), ("voll", "ˈfɔl")],
)
def test_native_initial_v_is_f(word, ipa):
    """DWDS Vater [ˈfaːtɐ], Vogel [ˈfoːɡl̩], vier [fiːɐ̯], Volk [fɔlk],
    voll [fɔl]."""
    assert _t(word) == ipa


@pytest.mark.parametrize("word", ["Verein", "Vieh"])
def test_native_initial_v_is_f_before_er_and_ie(word):
    """DWDS Verein [fɛɐ̯ˈʔaɪ̯n], Vieh [fiː]. The glottal stop, the secondary
    stress and the silent ⟨h⟩ of Vieh are outside this test."""
    assert _t(word).startswith("ˈf")


@pytest.mark.parametrize("word", ["Vase", "Klavier", "November"])
def test_loan_v_stays_v(word):
    assert "f" not in _t(word)
    assert "v" in _t(word)


@pytest.mark.xfail(strict=True, reason="de-DE vowel length in a monosyllable, issue 2973")
@pytest.mark.parametrize(
    "word, ipa",
    [("Tag", "ˈtaːk"), ("Zug", "ˈtsuːk"), ("Buch", "ˈbuːx"),
     ("Rad", "ˈʁaːt"), ("Weg", "ˈveːk"), ("Bad", "ˈbaːt"), ("Lob", "ˈloːp")],
)
def test_xfail_stem_vowel_length(word, ipa):
    assert _t(word) == ipa


@pytest.mark.xfail(strict=True, reason="de-DE Mond and Obst vowel length, issue 2974")
@pytest.mark.parametrize("word, ipa", [("Mond", "ˈmoːnt"), ("Obst", "ˈoːpst")])
def test_xfail_mond_obst_vowel_length(word, ipa):
    assert _t(word) == ipa
