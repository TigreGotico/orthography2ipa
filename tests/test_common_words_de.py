"""de-DE: coda devoicing, ⟨chs⟩ as [ks], native word-initial ⟨v⟩ as [f] and r-vocalisation.

Expected values are the DWDS Aussprache entries saved under
Papers/Languages/Germanic/German/dwds_<word>.html, mapped to the spec's
conventions: a stress mark is added, [ʀ] and [ɐ̯] are [ʁ], [g] is [ɡ], [χ] is
[x], [ʦ] is [ts], and a syllabic [n̩] or [l̩] is [ən] or [əl]. DWDS [ɐ̯] stays
[ɐ̯]. Final devoicing and r-vocalisation are the stated rules of the Wuppertal
handout (PDF p. 2); ⟨chs⟩ and ⟨v⟩ rest on
the DWDS examples, the word lists of the Amtliches Regelwerk 2018 (printed
p. 29-30, § 27, 29, 30, 31) and a count over the cached wikipron gold (see the
rule notes in de-DE.json).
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


@pytest.mark.parametrize(
    "word",
    ["Achse", "Achsel", "Büchse", "Dachs", "drechseln", "Echse", "Flachs",
     "Luchs", "Ochse", "sechs", "Weichsel", "wichsen"],
)
def test_regelwerk_chs_stems_are_ks(word):
    """Regelwerk 2018, printed p. 30, § 31 word list."""
    assert "ks" in _t(word)
    assert "ç" not in _t(word)


def test_chs_exceptions_leave_inflected_stem_alone():
    """wach + st has a morpheme boundary; the entries match whole words."""
    assert "ks" not in _t("wachst")


@pytest.mark.parametrize(
    "word, ipa",
    [("Vater", "ˈfaːtɐ"), ("Vogel", "ˈfoːɡəl"), ("vier", "ˈfiːɐ̯"), ("vor", "ˈfoːɐ̯"),
     ("Volk", "ˈfɔlk"), ("voll", "ˈfɔl")],
)
def test_native_initial_v_is_f(word, ipa):
    """DWDS Vater [ˈfaːtɐ], Vogel [ˈfoːɡl̩], vier [fiːɐ̯], Volk [fɔlk],
    voll [fɔl]."""
    assert _t(word) == ipa


def test_native_initial_v_is_f_before_ie():
    """DWDS Vieh [fiː]. The silent ⟨h⟩ is outside this test (issue 2984)."""
    assert _t("Vieh").startswith("ˈfiː")


def test_ver_prefix_is_f_and_vocalised():
    """DWDS Verein [fɛɐ̯ˈʔaɪ̯n]. The glottal stop and the secondary stress are
    outside this test. The prefix ver- keeps [ɛ] and takes [ɐ̯], not [fɐ]."""
    assert _t("Verein").startswith("ˈfɛɐ̯")
    assert _t("verstehen").startswith("ˈfɛɐ̯")


@pytest.mark.parametrize(
    "word, start",
    [("Stelle", "ˈʃt"), ("Stunde", "ˈʃt"), ("spielen", "ˈʃp"),
     ("starren", "ˈʃt"), ("Stadt", "ˈʃt"), ("Sport", "ˈʃp")],
)
def test_word_initial_st_sp_are_esh(word, start):
    """Regelwerk 2018, printed p. 29, § 27: [ʃ] at the start of the stem before
    [p] or [t] is written s (spielen, starren, Stelle, Stunde)."""
    assert _t(word).startswith(start)


@pytest.mark.parametrize(
    "word, part",
    [("Perspektive", "ˈpɛʁsp"), ("Konstruktion", "nstʁ")],
)
def test_loan_internal_sp_st_stay_s(word, part):
    """Duden Aussprachewörterbuch, printed p. 73: Perspektive
    [pɛrspɛkˈtiːvə], Konstruktion [kɔnstrʊkˈtsi̯oːn]."""
    assert part in _t(word)


@pytest.mark.parametrize(
    "word", ["Stuhl", "Zahl", "sehr", "froh", "Vieh", "sieht", "ziehst", "Kuh"]
)
def test_dehnungs_h_before_consonant_or_at_the_end_is_silent(word):
    """Duden Aussprachewörterbuch, printed p. 11: ⟨h⟩ inside a word has no
    sound of its own (Stuhl [ˈʃtuːl]); DWDS Vieh [fiː]."""
    assert "h" not in _t(word)


@pytest.mark.parametrize("word", ["Gehalt", "behalten", "Uhu"])
def test_h_at_a_morpheme_start_keeps_its_sound(word):
    """The h begins a stem or a syllable after a prefix, so it is sounded."""
    assert "h" in _t(word)


@pytest.mark.parametrize(
    "word, ipa",
    [("Vater", "ˈfaːtɐ"), ("Mutter", "ˈmʊtɐ"), ("besser", "ˈbɛsɐ"),
     ("Kinder", "ˈkɪndɐ"), ("Keller", "ˈkɛlɐ"), ("Mutters", "ˈmʊtɐs"),
     ("Federn", "ˈfeːdɐn")],
)
def test_unstressed_er_is_schwa_a(word, ipa):
    """DWDS Mutter [ˈmʊtɐ], besser [ˈbɛsɐ], Vater [ˈfaːtɐ]; the handout gives
    Keller [kɛlɐ]. Kinder, Mutters and Federn follow the same pattern: no DWDS
    entry is saved for them."""
    assert _t(word) == ipa


@pytest.mark.parametrize(
    "word, ipa",
    [("abwerfe", "ˈapvɛʁfə"), ("Absperrung", "ˈapspɛʁʊŋ"),
     ("überlegs", "ˈyːbɛʁləks"), ("Universität", "univɛʁziˈtɛt"),
     ("Assertion", "asɛʁˈtsi̯oːn"), ("Bergwerk", "ˈbɛʁkvɛʁk"),
     ("Feldberg", "ˈfɛldbɛʁk"), ("Kammerherr", "ˈkamɛʁhɛʁ"),
     ("Kopfschmerz", "ˈkɔpfʃmɛʁts"), ("Gartenzwerg", "ˈɡaʁtəntsvɛʁk")],
)
def test_stressed_er_inside_a_word_stays_er(word, ipa):
    """DWDS Universität [ˌunivɛɐ̯ziˈtɛːt]: ⟨er⟩ is not an unstressed -er before
    a final ⟨n s t⟩, so the rule for [ɐ] does not apply. The short vowel keeps
    [ʁ] (Duden, printed p. 69). The endings -werk, -berg, -herr, -schmerz and
    -zwerg end in other letters."""
    assert _t(word) == ipa


@pytest.mark.parametrize("word, ipa", [("Uhr", "ˈuːɐ̯"), ("vier", "ˈfiːɐ̯")])
def test_r_after_long_vowel_is_nonsyllabic_a(word, ipa):
    """DWDS Uhr [uːɐ̯], vier [fiːɐ̯]."""
    assert _t(word) == ipa


@pytest.mark.parametrize("word, ipa", [("Wort", "ˈvɔʁt"), ("Berg", "ˈbɛʁk")])
def test_r_after_short_vowel_stays_r(word, ipa):
    """DWDS Wort [vɔʁt], Berg [bɛʁk]. The handout does not limit vocalisation
    to long vowels; issue 2988 records the conflict."""
    assert _t(word) == ipa


@pytest.mark.parametrize(
    "word",
    ["Veilchen", "Vettel", "Vetter", "viel", "vielleicht", "Vlies", "Vogt",
     "von", "vor", "vorn", "Frevel"],
)
def test_regelwerk_listed_native_words_have_f(word):
    """Amtliches Regelwerk 2018, printed p. 30, § 29 word list."""
    assert "v" not in _t(word)
    assert "f" in _t(word)


@pytest.mark.parametrize("word", ["Vase", "Klavier", "November", "privat"])
def test_loan_v_stays_v(word):
    """Regelwerk § 30: ⟨v⟩ is [v] in loans (privat, Vase). The default stays
    [v]; only ver- and the listed words are [f]."""
    assert "f" not in _t(word)
    assert "v" in _t(word)


@pytest.mark.parametrize(
    "word, ipa",
    [("Tag", "ˈtaːk"), ("Zug", "ˈtsuːk"), ("Chef", "ˈʃɛf"), ("Chefs", "ˈʃɛfs")],
)
def test_listed_long_vowel_and_french_ch_words(word, ipa):
    """DWDS Tag [taːk], Zug [ʦuːk], Chef [ʃɛf]. Vowel length before one final
    consonant letter is lexical (Regelwerk 2018, printed p. 18), so these are
    word entries. ⟨ch⟩ is [ʃ] in Chef (Regelwerk, printed p. 31, § 2.8)."""
    assert _t(word) == ipa


@pytest.mark.parametrize(
    "word, ipa",
    [("Vater", "ˈfaːtɐ"), ("Stadt", "ˈʃtat"), ("sechs", "ˈzɛks"),
     ("Vase", "ˈvaːzə"), ("Tage", "ˈtaːɡə"), ("Städte", "ˈʃtɛtə"),
     ("Bücher", "ˈbyːçɐ"), ("Wachs", "ˈvaks"), ("lachst", "ˈlaxst")],
)
def test_common_word_controls(word, ipa):
    """DWDS Stadt [ʃtat], Wachs [vaks], Vater [ˈfaːtɐ]. Vase has ⟨v⟩ for [v] in
    a loan (Regelwerk § 30); Städte keeps [t] (Regelwerk, printed p. 18, Stadt
    against statt); lachst has a boundary before ⟨st⟩, so ⟨ch⟩ is [x], not
    [ks]. Tage and Bücher: open syllable and ach/ich-Laut rules."""
    assert _t(word) == ipa


@pytest.mark.xfail(strict=True, reason="de-DE vowel length in a monosyllable, issue 2973")
@pytest.mark.parametrize(
    "word, ipa",
    [("Buch", "ˈbuːx"),
     ("Rad", "ˈʁaːt"), ("Weg", "ˈveːk"), ("Bad", "ˈbaːt"), ("Lob", "ˈloːp"),
     ("Tür", "ˈtyːɐ̯")],
)
def test_xfail_stem_vowel_length(word, ipa):
    assert _t(word) == ipa


@pytest.mark.xfail(strict=True, reason="de-DE Mond and Obst vowel length, issue 2974")
@pytest.mark.parametrize("word, ipa", [("Mond", "ˈmoːnt"), ("Obst", "ˈoːpst")])
def test_xfail_mond_obst_vowel_length(word, ipa):
    assert _t(word) == ipa


# The cases below come from the ipadict gold (word list of ipadict_de.txt).
# No rule source is saved yet; each issue names the pending work.
@pytest.mark.xfail(strict=True, reason="stem-initial st and sp after a prefix, issue 2983")
@pytest.mark.parametrize("word, cluster", [("anspringe", "ʃp"), ("aufstauet", "ʃt"), ("verspotten", "ʃp")])
def test_xfail_stem_initial_st_sp(word, cluster):
    assert cluster in _t(word)


@pytest.mark.xfail(strict=True, reason="silent Dehnungs-h, issue 2984")
@pytest.mark.parametrize("word", ["ausliehest", "gehen", "sehen"])
def test_xfail_silent_dehnungs_h(word):
    assert "h" not in _t(word)


@pytest.mark.xfail(strict=True, reason="be- and ge- prefix vowel, issue 2985")
@pytest.mark.parametrize("word, start", [("begeißelt", "bə"), ("gedorrtes", "ɡə")])
def test_xfail_prefix_schwa(word, start):
    assert _t(word).lstrip("ˈ").startswith(start)


@pytest.mark.xfail(strict=True, reason="word-initial e read as schwa, issue 2986")
def test_xfail_initial_e_is_not_schwa():
    assert not _t("edukation").lstrip("ˈ").startswith("ə")


@pytest.mark.xfail(strict=True, reason="unstressed close vowel read lax, issue 2987")
@pytest.mark.parametrize("word, start", [("mikrometer", "mi"), ("lukrativer", "lu")])
def test_xfail_unstressed_close_vowel_is_tense(word, start):
    assert _t(word).lstrip("ˈ").startswith(start)


@pytest.mark.xfail(strict=True, reason="compound-internal unstressed -er, issue 2997")
@pytest.mark.parametrize("word, ipa", [("Wandermäuse", "ˈvandɐmɔʏzə"), ("Futterhaus", "ˈfʊtɐhaʊs")])
def test_xfail_compound_internal_er(word, ipa):
    assert _t(word) == ipa


@pytest.mark.parametrize(
    "word",
    ["modern", "intern", "extern", "Konzern", "Komintern", "insofern",
     "inwiefern", "Möchtegern", "divers", "konvers", "pervers", "Dessert",
     "Kuvert"],
)
def test_stressed_final_er_words_keep_er(word):
    """Each word has [ɛʁ] in the cached wikipron gold and only that."""
    assert "ɛʁ" in _t(word)
    assert "ɐ" not in _t(word)


@pytest.mark.parametrize(
    "word, ending",
    [("Mutter", "tɐ"), ("Federn", "dɐn"), ("Kindern", "dɐn"), ("Mutters", "tɐs")],
)
def test_unstressed_final_er_n_s_t_is_a(word, ending):
    assert _t(word).endswith(ending)


@pytest.mark.parametrize("word", ["Handschuh", "Landschaft", "Freundschaft"])
def test_native_dsch_is_tesh(word):
    """The gold has [tʃ] for ⟨dsch⟩ in native words (112 words against 23)."""
    assert "tʃ" in _t(word)


@pytest.mark.parametrize("word", ["Fidschi", "Aserbaidschan", "Kambodscha", "Maharadscha"])
def test_listed_dsch_loans_have_dezh(word):
    """The gold has [dʒ] for these loans."""
    assert "dʒ" in _t(word)


@pytest.mark.xfail(strict=True, reason="compound that ends in a stressed stem, issue 2997")
@pytest.mark.parametrize("word", ["Doppelstern", "Mischkonzern", "Zellkern", "Fixstern"])
def test_xfail_compound_ending_in_stressed_stem(word):
    assert "ɛʁn" in _t(word)


@pytest.mark.xfail(strict=True, reason="dsch in loans that are not listed, issue 2998")
@pytest.mark.parametrize("word", ["Handschar", "Kambodschaner"])
def test_xfail_unlisted_dsch_loans(word):
    assert "dʒ" in _t(word)


@pytest.mark.xfail(strict=True, reason="gd and coda fricatives, issue 2999")
@pytest.mark.parametrize(
    "word, check",
    [("Magd", lambda s: s.endswith("kt")), ("Jagd", lambda s: s.endswith("kt")),
     ("Nervsäge", lambda s: "v" not in s), ("Aktivsatz", lambda s: "v" not in s)],
)
def test_xfail_gd_and_coda_fricatives(word, check):
    assert check(_t(word))
