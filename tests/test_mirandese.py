"""Mirandese (mwl) and its sub-dialects Sendinês and Ifanês.

Mirandese is an Asturleonese language (parent ``ast-PT-x-medieval``), NOT a
Portuguese dialect. These tests pin the research-grounded features taken from
the *Convenção Ortográfica da Língua Mirandesa* (Ferreira & Raposo 1999),
Leite de Vasconcelos' *Estudos de Philologia Mirandesa* (1900) and the
TigreGotico/mirandese_g2p expert gold:

* the hallmark sibilant system — apical ⟨s⟩ /s̺ z̺/ vs dorso-dental
  ⟨c,ç,z⟩ /s z/, ⟨x⟩ /ʃ/, ⟨j,g⟩ /ʒ/, ⟨ch⟩ affricate /tʃ/;
* initial ⟨l⟩ [l], ⟨lh⟩ [ʎ] and ⟨nh⟩ [ɲ];
* the Leonese diphthongs ⟨iê/ie⟩ [je/jɛ] and ⟨uô/uo⟩ [wo/wɔ];
* Sendinês deltas: monophthongisation to /i/,/u/ and ⟨lh⟩→/l/;
* Ifanês (Raiano/Northern): phonologically tracks Central Mirandese.
"""
from orthography2ipa import get
from orthography2ipa.g2p import G2P


def _t(code):
    return G2P(code)


# --- the sibilant system (hallmark) -----------------------------------------

def test_apical_s_marked_dorsal_c_z_plain():
    """Apical ⟨s⟩ carries the ̺ diacritic; predorsal ⟨c,ç,z⟩ carry the ̻ diacritic."""
    spec = get("mwl")
    assert spec.graphemes["ç"] == ["s̻"]
    assert spec.graphemes["z"] == ["z̻"]
    assert "s̻" in spec.graphemes["c"]
    # apical series keeps the ̺ diacritic (word-initial / coda)
    s_pos = spec.positional_graphemes["s"]
    from orthography2ipa.types import GraphemePosition
    assert s_pos[GraphemePosition.WORD_INITIAL] == ["s̺"]
    assert s_pos[GraphemePosition.INTERVOCALIC] == ["z̺"]


def test_predorsal_sibilant_transcription():
    g = _t("mwl")
    # ⟨c⟩ before front vowel and ⟨ç⟩ -> laminal /s̻/. The word-final ⟨-io⟩ ending
    # stays in hiatus [iu] (not the rising glide [jo]), per the mirandese_g2p
    # human gold (brício -> [ˈbɾisiʉ]); see the io/iu word_final positional.
    assert g.transcribe("brício") == "ˈbɾis̻iu"
    assert g.transcribe("rapaç").endswith("s̻")
    # ⟨z⟩ -> laminal /z̻/
    assert g.transcribe("bizarro") == "biˈz̻aru"


def test_apical_s_transcription():
    g = _t("mwl")
    # word-initial and coda ⟨s⟩ -> apical /s̺/
    assert "s̺" in g.transcribe("tascar")


def test_postalveolars_and_affricate():
    spec = get("mwl")
    assert spec.graphemes["x"] == ["ʃ"]
    assert spec.graphemes["j"] == ["ʒ"]
    assert spec.graphemes["ch"] == ["tʃ"]  # still an affricate, unlike EP
    # the Convenção (alphabet table and letter Y, PDF pp. 11, 17) gives the glide
    # [j]; LdV §13 p. 191, "Como o y castelhano normal em yo" = [ʝ], is the
    # second candidate
    assert spec.graphemes["y"] == ["j", "ʝ"]


# --- initial l and the lh / nh digraphs ----------------------------------

def test_initial_l_is_plain_l():
    g = _t("mwl")
    # LdV §13 p. 188: l is "Como em português na palavra lapa"; the Latin
    # initial L that became [ʎ] is written lh (§111 p. 259)
    assert g.transcribe("luç") == "ˈlus̻"
    assert g.transcribe("lhuç") == "ˈʎus̻"


def test_lh_and_nh_digraphs():
    spec = get("mwl")
    assert spec.graphemes["lh"] == ["ʎ"]
    assert spec.graphemes["nh"] == ["ɲ"]


def test_vnh_trigraph_keeps_palatal_nasal():
    """The greedy nasal-vowel digraph must not swallow the /ɲ/ of ⟨nh⟩."""
    g = _t("mwl")
    assert g.transcribe("danho") == "ˈdaɲu"
    assert "ɲ" in g.transcribe("canhona")


# --- Leonese diphthongs -----------------------------------------------------

def test_leonese_diphthongs_central():
    g = _t("mwl")
    # ⟨ie⟩ → [je] and ⟨uo⟩ → [wo] (Convenção, footnote 13); the nuclei of LdV,
    # ẹ̌ "tiẹ̌rra" (p. 173) and ọ̌ "pọ̌rta" (p. 226), are the second candidates
    # (see tests/test_mirandese_ldv_spec.py)
    assert g.transcribe("tierra") == "ˈtjerɐ"
    assert g.transcribe("puorta") == "ˈpwoɾtɐ"


# --- allophony (B8) ---------------------------------------------------------

def test_no_rule_keeps_a_nasal_consonant_before_a_stop():
    # Convenção, letters M and N: the letter marks the nasality of the vowel
    ids = {r.id for r in get("mwl").allophone_rules}
    assert not {"MWL_NASAL_LABIAL", "MWL_NASAL_VELAR"} & ids
    absorb = next(r for r in get("mwl").allophone_rules if r.id == "AST_NASAL_ABSORB")
    assert {"p", "b", "t", "d", "k", "ɡ"} <= set(absorb.followed_by_phoneme)


def test_spirants_declared_in_inventory():
    """The voiced-stop spirants are declared in the allophone inventory."""
    spec = get("mwl")
    assert "β" in spec.allophones["b"]
    assert "ð" in spec.allophones["d"]


def test_intervocalic_d_is_a_spirant_by_default():
    """LdV §13 p. 188: the spirant d is "Intervocalico, e depois de s, ç (z)
    e r", "analogo ao th brando inglês"."""
    assert _t("mwl").transcribe("nada") == "ˈnaðɐ"
    assert _t("mwl").transcribe("rabudo") == "rɐˈβuðu"


# --- Sendinês deltas --------------------------------------------------------

def test_sendim_monophthongisation():
    g = _t("mwl-x-sendim")
    # iê/ie -> /i/, uô/uo -> /u/
    assert g.transcribe("puorta") == "ˈpuɾtɐ"


def test_sendim_ser_third_person_is_i():
    # Convenção p. 18, fn 13: "em Sendim existe [i] em lugar de [je]";
    # mirandese_g2p Sendinês rows: ye "(ˈj)i", yê "ˈji".
    g = _t("mwl-x-sendim")
    assert g.transcribe("ye") == "ˈi"
    assert g.transcribe("yê") == "ˈi"
    assert _t("mwl").transcribe("ye") == "ˈje"


def test_sendim_depalatalisation():
    g = _t("mwl-x-sendim")
    # ⟨lh⟩ -> /l/ and no initial-l palatalisation (isolate the lateral: use
    # words without an intervocalic voiced stop so the /b/-spirant rule does
    # not muddy the assertion)
    # LdV §111 p. 259: the initial L stays in Sendinês (lado); p. 226 gives
    # ulho, so a medial ⟨lh⟩ stays [ʎ]
    assert g.transcribe("lhado") == "ˈlaðu"
    assert g.transcribe("alhá") == "ɐˈʎa"
    assert g.transcribe("luç") == "ˈlus̻"


def test_sendim_inherits_sibilants():
    # graphemes_base=mwl -> Sendinês keeps the Central sibilant system
    assert get("mwl-x-sendim").graphemes["ç"] == ["s̻"]


# --- Ifanês (Raiano / Northern) ---------------------------------------------

def test_ifanes_tracks_central():
    """Ifanês keeps the diphthong [wo] and /ʎ/ of Central Mirandese; its one
    segmental delta is [e] for ⟨ie⟩ (Convenção, footnote 13)."""
    gi, gc = _t("mwl-x-ifanes"), _t("mwl")
    for w in ["puorta", "lhobo", "luç", "danho", "bizarro"]:
        assert gi.transcribe(w) == gc.transcribe(w)
    assert gi.transcribe("tierra") == "ˈterɐ"


def test_ifanes_promoted_to_research():
    assert get("mwl-x-ifanes").quality == "research"
    assert get("mwl-x-sendim").quality == "research"


# --- intervocalic voiced-stop spirantisation --------------------------------
# Ibero-Romance lenition: /b d ɡ/ → [β ð ɣ] between vowels, except after a
# pause or a nasal (Mateus & d'Andrade 2000:11; Ferreira & Raposo 1999; mwl
# Wikipedia phonology). Grounded per-phoneme on the TigreGotico/mirandese_g2p
# expert gold: /b/ is spirant-dominant intervocalically (β:9/b:5) so it is
# rewritten; intervocalic ⟨g⟩ is already spirantised at the positional layer;
# intervocalic /d/ is stop-dominant (d:13/ð:7, Asturleonese /d/-occlusion) and
# is deliberately left as a stop.

def test_intervocalic_b_spirantises_to_beta():
    g = _t("mwl")
    # /b/ between vowels lenites to [β] (gold: haber→ɐˈβeɾ, rabudo→rɐˈβudu)
    assert g.transcribe("haber") == "ɐˈβeɾ"
    assert g.transcribe("rabudo") == "rɐˈβuðu"
    assert g.transcribe("nuobo") == "ˈnwoβu"


def test_word_initial_and_post_nasal_b_stays_a_stop():
    g = _t("mwl")
    # word-initial ⟨b⟩ is a stop; only the intervocalic one lenites
    assert g.transcribe("bibal") == "biˈβaɫ"
    # ⟨b⟩ after a nasal vowel keeps the stop (Convenção, letter B: "após vogal
    # nasal (ambeija)"), with no nasal consonant before it
    assert g.transcribe("ambos") == "ˈɐ̃bus̺"
    assert g.transcribe("cambo") == "ˈkɐ̃bu"


def test_d_after_a_nasal_or_l_is_a_stop():
    # LdV §13 p. 188: the stop d exists "depois de nasal ou de consoante que
    # não seja s, ç ou r" (mundo, caldo)
    g = _t("mwl")
    assert g.transcribe("mundo") == "ˈmũdu"
    assert g.transcribe("caldo") == "ˈkaɫdu"


def test_intervocalic_g_spirantises_via_positional_layer():
    # intervocalic ⟨g⟩ → [ɣ] is handled at the positional_graphemes layer, so
    # no allophone rule is needed and none double-applies after a glide
    g = _t("mwl")
    assert g.transcribe("mogadouro") == "muɣɐˈðowɾu"
    # A plain vowel + ⟨gu⟩ gives the spirant (agua [ˈaɣwɐ], ciguonha
    # [s̻iˈɣwoɲɐ] in mwl; mwl-x-sendim gives [s̻iˈɣuɲɐ], its uo → u); a
    # glide + ⟨gu⟩ gives the stop, as the native gold has it (eigual
    # [ɐjˈɡwal], zeigual [zɐjˈɡwal]). The glide blocks the spirant before
    # [w] but not before a vowel: the same gold has frauga [ˈfɾawɣɐ]
    # (MWL_SPIRANT_G_BEFORE_R).
    assert g.transcribe("eigual") == "ejˈɡwaɫ"


def test_the_spirant_rules_are_declared():
    ids = [r.id for r in get("mwl").allophone_rules]
    for rule in ("MWL_SPIRANT_B", "MWL_SPIRANT_B_AFTER_CONSONANT",
                 "MWL_SPIRANT_D", "MWL_SPIRANT_G"):
        assert rule in ids


def test_spirantisation_is_pan_mirandese():
    # /b/ spirantisation is inherited by the sub-dialects (graphemes_base=mwl)
    assert _t("mwl-x-sendim").transcribe("haber") == "ɐˈβeɾ"
    assert _t("mwl-x-ifanes").transcribe("haber") == "ɐˈβeɾ"
    assert "MWL_SPIRANT_B" in [r.id for r in get("mwl-x-sendim").allophone_rules]


class TestConvencaoWave:
    """Convenção Ortográfica da Língua Mirandesa (1999) orthography-table
    units, validated against the native-speaker gold
    (TigreGotico/mirandese_g2p)."""

    @staticmethod
    def _t(w):
        import orthography2ipa
        return orthography2ipa.transcribe(w, "mwl").replace("ˈ", "")

    def test_am_prefix_nasalises_before_voiceless_stop(self):
        # AN/AM = /ɐ̃/ before a voiceless stop, with no nasal consonant (Convenção, letter M)
        assert self._t("amportante").startswith("ɐ̃p")

    def test_amb_nasalises_vowel_before_voiced_stop(self):
        # stem-internal ⟨amb/anb/ang/and⟩: the nasal digraph nasalises the
        # vowel, and the stop stays a stop "após vogal nasal" (Convenção, letter B)
        assert self._t("ambos") == "ɐ̃bus̺"

    def test_ui_is_a_falling_diphthong(self):
        # fui [fuj] — the falling-diphthong system is preserved
        assert self._t("fui") == "fuj"

    def test_gu_keeps_glide_before_a(self):
        # guapo [ɡwapu], eigual [ɐjˈɡwal] in the gold
        assert self._t("guapo") == "ɡwapu"

    def test_gu_is_bare_stop_before_front_vowels(self):
        assert "ɡw" not in self._t("guerra")


def test_mwl_coda_liquid_stress_placement():
    """A liquid that heads a medial ⟨rC/lC⟩ cluster is the coda of the
    preceding syllable, so the stress mark lands on the true onset:
    burmeilho -> [buɾˈmejʎu], not [buˈɾmejʎu] (coda_liquid_capture)."""
    g = _t("mwl")
    assert g.spec.stress.coda_liquid_capture is True
    assert g.transcribe_word("burmeilho") == "buɾˈmejʎu"
    assert g.transcribe_word("armano") == "ɐɾˈmanu"
    # a rising ⟨lh⟩+glide onset (mu-lhier) is NOT a falling cluster: kept intact
    assert g.transcribe_word("mulhier") == "muˈʎjeɾ"
    # a valid rising obstruent+liquid onset (⟨bl⟩) is not captured
    assert g.transcribe_word("arble").startswith("ˈaɾβl")
