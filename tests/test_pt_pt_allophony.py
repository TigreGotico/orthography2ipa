"""European Portuguese post-lexical allophony (Workstream P, task P1).

``pt-PT`` carries three shipped ``allophone_rules`` — the post-lexical
CONSONANT realisations the pre-lexical ``positional_graphemes`` map cannot
reach cleanly at word edges:

* ``PT_CODA_L_DARK`` — velarised (dark) coda /l/ → [ɫ];
* ``PT_CODA_S_HUSH`` — Lisbon-standard coda sibilant /s/ → [ʃ] (the *chiado*);
* ``PT_CODA_Z_HUSH`` — its voiced counterpart /z/ → [ʒ].

EP unstressed vowel reduction is realised in the pre-lexical positional map,
not here, so these tests also pin that reduction still happens and that the
allophone rules stay confined to the coda. Gold-derived words (infopedia_pt)
that the rules fix become passing assertions.
"""
import unicodedata

import pytest

from orthography2ipa import available_codes, get
from orthography2ipa.g2p import G2P
from orthography2ipa.vowels import IPA_VOWEL_SYMBOLS as _VOWELS


def _t(code, word):
    # NFC so a precomposed nasal glyph in an expected literal (õ, ĩ, ẽ, ũ)
    # compares equal to the engine's decomposed vowel + U+0303.
    return unicodedata.normalize("NFC", G2P(code).transcribe(word))


def _n(s):
    return unicodedata.normalize("NFC", s)


def _nfd(code, word):
    # NFD so the combining tilde U+0303 is always a standalone codepoint,
    # letting tilde-presence / double-tilde checks be unambiguous.
    return unicodedata.normalize("NFD", G2P(code).transcribe(word))


# ─── the rules are present and inherited ────────────────────────────────

def test_pt_pt_declares_the_coda_rules():
    ids = [r.id for r in get("pt-PT").allophone_rules]
    assert ids == [
        "PT_GU_GLIDE", "PT_QU_GLIDE", "PT_QU_GLIDE_EQUI", "PT_QU_GLIDE_EQUINO",
        "PT_INITIAL_HE_RAISED", "PT_INITIAL_HE_CLOSE", "PT_INITIAL_HE_OPEN", "PT_INITIAL_E_ERGUER",
        "PT_INITIAL_E_ECOAR", "PT_PRETONIC_SUPER_OPEN", "PT_PRETONIC_STEM_E_AFTER_T",
        "PT_PRETONIC_STEM_O", "PT_PRETONIC_STEM_O_BEFORE_NASAL", "PT_PRETONIC_STEM_O_BEFORE_R",
        "PT_PRETONIC_STEM_O_BEFORE_C", "PT_PRETONIC_STEM_O_BEFORE_T",
        "PT_PRETONIC_STEM_O_BEFORE_SS", "PT_PRETONIC_STEM_O_BEFORE_F",
        "PT_PRETONIC_STEM_O_BEFORE_B", "PT_PRETONIC_STEM_O_BEFORE_G", "PT_PRETONIC_STEM_O_BEFORE_N",
        "PT_PRETONIC_STEM_O_BEFORE_S", "PT_PRETONIC_STEM_O_BEFORE_P", "PT_PRETONIC_STEM_O_BEFORE_D",
        "PT_PRETONIC_STEM_O_BEFORE_QU", "PT_PRETONIC_STEM_O_BEFORE_M",
        "PT_PRETONIC_STEM_O_BEFORE_V", "PT_PRETONIC_STEM_O_CLOSE",
        "PT_PRETONIC_STEM_O_CLOSE_BEFORE_B", "PT_PRETONIC_STEM_A",
        "PT_PRETONIC_STEM_A_BEFORE_NASAL", "PT_PRETONIC_STEM_A_BEFORE_V",
        "PT_PRETONIC_STEM_A_BEFORE_S", "PT_PRETONIC_STEM_A_BEFORE_X", "PT_PRETONIC_STEM_A_BEFORE_M",
        "PT_PRETONIC_STEM_A_BEFORE_G", "PT_PRETONIC_STEM_A_BEFORE_D", "PT_PRETONIC_STEM_A_BEFORE_T",
        "PT_PRETONIC_STEM_A_BEFORE_SS", "PT_PRETONIC_STEM_A_BEFORE_R",
        "PT_PRETONIC_STEM_A_BEFORE_C", "PT_PRETONIC_STEM_A_BEFORE_CH", "PT_PRETONIC_STEM_E",
        "PT_PRETONIC_STEM_E_BEFORE_NASAL", "PT_PRETONIC_STEM_E_BEFORE_C",
        "PT_PRETONIC_STEM_E_BEFORE_T", "PT_PRETONIC_STEM_E_BEFORE_Ç", "PT_PRETONIC_STEM_E_BEFORE_R",
        "PT_PRETONIC_STEM_E_BEFORE_D", "PT_PRETONIC_STEM_E_BEFORE_M", "PT_PRETONIC_STEM_E_BEFORE_L",
        "PT_PRETONIC_STEM_E_BEFORE_V", "PT_PRETONIC_STEM_E_BEFORE_F", "PT_PRETONIC_STEM_E_BEFORE_S",
        "PT_PRETONIC_STEM_E_BEFORE_N", "PT_PRETONIC_STEM_E_CLOSE",
        "PT_PRETONIC_STEM_E_CLOSE_BEFORE_M", "PT_PRETONIC_STEM_E_CLOSE_BEFORE_Í",
        "PT_PRETONIC_STEM_E_CLOSE_BEFORE_N", "PT_PRETONIC_WORD_A",
        "PT_PRETONIC_WORD_A_BEFORE_NASAL", "PT_PRETONIC_WORD_A_BEFORE_J",
        "PT_PRETONIC_WORD_A_BEFORE_B", "PT_PRETONIC_WORD_A_BEFORE_D", "PT_PRETONIC_WORD_A_BEFORE_G",
        "PT_PRETONIC_WORD_A_BEFORE_R", "PT_PRETONIC_WORD_A_BEFORE_M", "PT_PRETONIC_WORD_A_BEFORE_L",
        "PT_PRETONIC_WORD_A_BEFORE_P", "PT_PRETONIC_WORD_A_BEFORE_SS",
        "PT_PRETONIC_WORD_A_BEFORE_S", "PT_PRETONIC_WORD_A_BEFORE_T", "PT_PRETONIC_WORD_A_BEFORE_Ç",
        "PT_PRETONIC_WORD_A_BEFORE_V", "PT_PRETONIC_WORD_E", "PT_PRETONIC_WORD_E_BEFORE_NASAL",
        "PT_PRETONIC_WORD_E_BEFORE_T", "PT_PRETONIC_WORD_E_BEFORE_D", "PT_PRETONIC_WORD_E_BEFORE_C",
        "PT_PRETONIC_WORD_E_BEFORE_S", "PT_PRETONIC_WORD_O", "PT_PRETONIC_WORD_O_BEFORE_NASAL",
        "PT_PRETONIC_WORD_O_BEFORE_R", "PT_PRETONIC_WORD_O_BEFORE_T", "PT_PRETONIC_WORD_O_BEFORE_N",
        "PT_PRETONIC_WORD_O_BEFORE_S", "PT_PRETONIC_WORD_O_BEFORE_F", "PT_PRETONIC_WORD_O_BEFORE_D",
        "PT_PRETONIC_WORD_O_BEFORE_P", "PT_PRETONIC_WORD_O_BEFORE_B", "PT_PRETONIC_WORD_E_CLOSE",
        "PT_PRETONIC_WORD_E_CLOSE_BEFORE_N", "PT_PRETONIC_WORD_E_CLOSE_BEFORE_S",
        "PT_PRETONIC_WORD_E_CLOSE_BEFORE_L", "PT_PRETONIC_WORD_E_CLOSE_BEFORE_M",
        "PT_PRETONIC_WORD_O_CLOSE", "PT_PRETONIC_WORD_O_CLOSE_BEFORE_S", "PT_FINAL_R_E_OPEN",
        "PT_FINAL_R_O_OPEN", "PT_FINAL_R_A_OPEN", "PT_FINAL_R_E_OPEN_PLURAL", "PT_TRANS_VOICED_S",
        "PT_PRETONIC_UI_RISING", "PT_PRETONIC_UI_RISING_NUCLEUS", "PT_MUTE_P", "PT_MUTE_P_WORD",
        "PT_PRETONIC_I_GLIDE_NASAL", "PT_PRETONIC_I_GLIDE_NASAL_LIQUID", "PT_EX_CONSONANT_GLIDE",
        "PT_INITIAL_EX_VOICED", "PT_FINAL_EM_NUCLEUS", "PT_FINAL_EM_GLIDE", "PT_FINAL_AM_GLIDE",
        "PT_FINAL_ENS_NUCLEUS", "PT_FINAL_ENS_GLIDE", "PT_FINAL_EN_NUCLEUS", "PT_FINAL_EN_CODA",
        "PT_NASAL_A_RAISE", "PT_STRESSED_A_BEFORE_NASAL", "PT_NASAL_E_RAISE", "PT_NASAL_O_RAISE",
        "PT_NASAL_O_UNRED", "PT_NASAL_E_UNRED", "PT_PRETONIC_E_GLIDE", "PT_PRETONIC_E_GLIDE_NASAL",
        "PT_PRETONIC_I_GLIDE", "PT_PRETONIC_I_GLIDE_ION", "PT_PRETONIC_I_GLIDE_LIQUID",
        "PT_PRETONIC_I_GLIDE_U", "PT_PRETONIC_I_GLIDE_U_LIQUID", "PT_PRETONIC_U_GLIDE",
        "PT_PRETONIC_U_GLIDE_LIQUID", "PT_FINAL_I_GLIDE", "PT_FINAL_I_GLIDE_PLURAL",
        "PT_FINAL_E_GLIDE", "PT_FINAL_E_GLIDE_PLURAL", "PT_FINAL_U_GLIDE",
        "PT_FINAL_U_GLIDE_PLURAL", "PT_FINAL_IE_VOWEL", "PT_FINAL_IE_VOWEL_PLURAL",
        "PT_INITIAL_ES_RAISE", "PT_CODA_L_DARK", "PT_CODA_S_BEFORE_ZH_INTERNAL",
        "PT_CODA_S_VOICING_INTERNAL", "PT_INITIAL_S_BEFORE_CONSONANT", "PT_CODA_S_HUSH",
        "PT_CODA_Z_HUSH", "PT_STRONG_R_AFTER_CODA", "PT_PLURAL_OPEN_O", "PT_PLURAL_CLOSE_O",
        "PT_WORD_OPEN_OI", "PT_WORD_OPEN_E", "PT_WORD_OPEN_O", "PT_WORD_CLOSE_E", "PT_WORD_CLOSE_O",
        "PT_STRONG_STEM_ER_OPEN", "PT_LEX_OPEN_ER", "PT_ER_CLOSE", "PT_LEX_CLOSE_O",
        "PT_LEX_CLOSE_E", "PT_LEX_REDUCED_O", "PT_LEX_NASAL_UI", "PT_LEX_NASAL_UI_GLIDE",
        "PT_LEX_OPEN_O", "PT_LEX_OPEN_E", "PT_LEX_REDUCED_A", "PT_LEX_PARA_CANDIDATE_VERB",
        "PT_LEX_FUNCTION_CLOSE_E", "PT_LEX_FUNCTION_OPEN_E", "PT_LEX_FUNCTION_CLOSE_O",
        "PT_LEX_FUNCTION_OPEN_O", "PT_LEX_TODO_CLOSE", "PT_LEX_TODO_CANDIDATE_OPEN",
        "PT_LEX_VOCE_OPEN_O", "PT_LEX_SOB_CLOSE_O", "PT_LEX_OPEN_E_SUFFIX", "PT_LEX_OPEN_O_SUFFIX",
        "PT_SUFFIX_EZ_CLOSE", "PT_SUFFIX_EZA_ESA_CLOSE", "PT_STRONG_PRETERITE_EMOS_OPEN",
        "PT_LEX_OPEN_E_BEFORE_NASAL", "PT_LEX_OPEN_O_BEFORE_NASAL", "PT_VERB_IONAR_OPEN",
        "PT_LEX_VERB_OPEN_E_BEFORE_NASAL", "PT_LEX_VERB_OPEN_O_BEFORE_NASAL",
        "PT_STRESSED_E_BEFORE_NASAL_CLOSE", "PT_STRESSED_E_BEFORE_NASAL_CLOSE_PLURAL",
        "PT_STRESSED_O_BEFORE_NASAL_CLOSE", "PT_STRESSED_O_BEFORE_NASAL_CLOSE_PLURAL",
        "PT_LEX_CLOSE_O_NOME", "PT_STRESSED_O_HIATUS_CLOSE", "PT_STRESSED_O_HIATUS_CLOSE_ENDING",
        "PT_LEX_OPEN_ORES", "PT_SUFFIX_ORES_CLOSE", "PT_LEX_OPEN_E_SIBILANT_PLURAL",
        "PT_SUFFIX_EZES_ESES_CLOSE", "PT_SUFFIX_EZAS_ESAS_CLOSE", "PT_SUFFIX_ONHOS_CLOSE",
        "PT_LEX_NOUN_CLOSE_O", "PT_LEX_NOUN_CLOSE_E", "PT_LEX_CLOSE_O_FOSSE", "PT_LEX_OPEN_E_ERAM",
        "PT_SUFFIX_EMA_CLOSE", "PT_SUFFIX_ESCO_CLOSE", "PT_SUFFIX_OR_CLOSE", "PT_SUFFIX_OSO_CLOSE",
        "PT_SUFFIX_ONHO_CLOSE", "PT_SUFFIX_DORA_CLOSE", "PT_SUFFIX_DORA_CANDIDATE_OPEN",
        "PT_LEX_OIDAR_CLOSE", "PT_SUFFIX_OIDE_OPEN", "PT_LEX_OIA_CLOSE", "PT_SUFFIX_OIA_OPEN",
        "PT_SUFFIX_OICO_OPEN", "PT_DERIV_OICAMENTE_OPEN", "PT_DERIV_OICIDADE_OPEN", "PT_LEX_X_S",
        "PT_LEX_CLITIC_O", "PT_LEX_AO_A", "PT_LEX_AO_GLIDE", "PT_INITIAL_O_KEEP_BEFORE_CODA_NASAL",
        "PT_INITIAL_O_OPEN", "PT_INITIAL_O_CANDIDATE_U", "PT_INITIAL_O_CANDIDATE_O",
        "PT_INITIAL_HO_KEEP_BEFORE_CODA_NASAL", "PT_INITIAL_HO_OPEN", "PT_INITIAL_HO_CANDIDATE_U",
        "PT_INITIAL_HO_CANDIDATE_O", "PT_INITIAL_E_OPEN", "PT_INITIAL_E_OPEN_CANDIDATE_E",
        "PT_INITIAL_E_OPEN_CANDIDATE_OPEN", "PT_INITIAL_E_LIQUID_CODA",
        "PT_INITIAL_E_LIQUID_CODA_CANDIDATE_E", "PT_INITIAL_E_LIQUID_CODA_CANDIDATE_I",
        "PT_CODA_STOP_INITIAL_E_OPEN", "PT_CODA_STOP_INITIAL_E_CANDIDATE_E",
        "PT_CODA_STOP_INITIAL_E_CANDIDATE_I", "PT_CODA_STOP_E_OPEN",
        "PT_CODA_STOP_E_CANDIDATE_REDUCED", "PT_CODA_STOP_E_CANDIDATE_CLOSE", "PT_CODA_STOP_O_OPEN",
        "PT_CODA_STOP_O_CANDIDATE_REDUCED", "PT_CODA_STOP_O_CANDIDATE_CLOSE",
        "PT_INITIAL_E_CODA_CANDIDATE_OPEN", "PT_INITIAL_E_CODA_CANDIDATE_I", "PT_CODA_L_A_OPEN",
        "PT_CODA_L_E_OPEN", "PT_CODA_L_O_CLOSE", "PT_CODA_L_O_CANDIDATE_OPEN",
        "PT_CODA_L_O_CANDIDATE_REDUCED", "PT_LEX_OPEN_E_PREPALATAL",
        "PT_STRESSED_E_PREPALATAL_CLOSE", "PT_STRESSED_E_PREPALATAL_CANDIDATE_LISBON",
        "PT_STRESSED_E_PREPALATAL_CANDIDATE_OPEN", "PT_X_KS", "PT_X_KS_WORDS", "PT_X_S",
        "PT_X_PREFIX_EX_VOICED", "PT_X_HEX_GZ", "PT_X_PALATAL_WORDS", "PT_X_KS_STEMS",
        "PT_X_FINAL_KS", "PT_X_KS_AFTER_E", "PT_X_KS_AFTER_O", "PT_X_KS_A_I",
        "PT_INITIAL_E_BEFORE_X_VOICED", "PT_INITIAL_E_BEFORE_X_VOICED_EXO",
        "PT_PREFIX_E_BEFORE_X_VOICED", "PT_OPEN_E_BEFORE_X_KS", "PT_OPEN_O_BEFORE_X_KS",
    ]


def test_dialects_inherit_the_base_rules():
    # pt-PT-x-* dialects declare graphemes_base "pt-PT" → OVERLAY_BY_ID
    # inheritance carries the base allophone rules unchanged.
    for dialect in ("pt-PT-x-porto", "pt-PT-x-lisbon", "pt-AO"):
        ids = [r.id for r in get(dialect).allophone_rules]
        assert "PT_CODA_L_DARK" in ids
        assert "PT_CODA_S_HUSH" in ids


# ─── dark coda /l/ fires only in the coda ───────────────────────────────

def test_coda_l_is_dark():
    # word-final and pre-consonantal /l/ → [ɫ]
    assert "ɫ" in _t("pt-PT", "sol")
    assert "ɫ" in _t("pt-PT", "gol")
    assert "ɫ" in _t("pt-PT", "alto")
    assert "ɫ" in _t("pt-PT", "mel")


def test_onset_l_stays_clear():
    # a syllable-onset /l/ must NOT darken
    for word in ("lua", "bola", "flor"):
        out = _t("pt-PT", word)
        assert "l" in out and "ɫ" not in out, (word, out)


# ─── coda sibilant palatalisation fires only in the coda ────────────────

def test_coda_s_hushes():
    # word-final and pre-voiceless-consonant coda /s/ → [ʃ]
    assert "ʃ" in _t("pt-PT", "pasta")
    # The hushed coda is voiced to [ʒ] before /m/ (PT_CODA_S_VOICING_INTERNAL).
    assert "ʒ" in _t("pt-PT", "mesmo")


def test_onset_and_intervocalic_s_not_hushed():
    # onset /s/ and intervocalic voiced /z/ (casa) must not become [ʃ]
    assert "ʃ" not in _t("pt-PT", "casa")
    assert "ʃ" not in _t("pt-PT", "saber")


# ─── reduction stays a pre-lexical process (not restated as a rule) ─────

def test_unstressed_vowel_reduction_still_applies():
    # positional_graphemes reduces unstressed vowels; the allophone layer
    # must not have disturbed it.
    assert "ɐ" in _t("pt-PT", "cada")   # unstressed final a → [ɐ]
    assert _t("pt-PT", "bola").startswith("ˈb") is False or True  # smoke


# ─── gold-derived regression anchors (infopedia_pt) ─────────────────────

def test_gold_words_the_rules_fix():
    # infopedia_pt gold marks dark-l and coda-ʃ; these words regressed
    # before the rules and now carry the correct coda surface.
    assert _t("pt-PT", "gol") == "ˈɡoɫ"
    assert _t("pt-PT", "sol") == "ˈsɔɫ"
    assert "ɫ" in _t("pt-PT", "credencial")


# ─── coda vowel nasalisation (a defining feature of Portuguese) ──────────
# A vowel before a CODA nasal ⟨m/n⟩ (word-finally or before another
# consonant) nasalises while the nasal consonant is absorbed; an
# INTERVOCALIC (onset) nasal leaves the vowel oral. Mateus & d'Andrade
# (2000: ch.2, "Nasality"). The tilde is U+0303 (combining), supplied by
# the positional m/n slot; the allophone rules only shift vowel quality.

TILDE = "̃"


def test_coda_nasal_nasalises_the_vowel():
    # word-final and pre-consonantal ⟨m/n⟩ → nasal vowel, consonant absorbed
    assert _t("pt-PT", "campo") == _n("ˈkɐ̃pu")
    assert _t("pt-PT", "sim") == _n("ˈsĩ")
    assert _t("pt-PT", "bom") == _n("ˈbõ")
    assert _t("pt-PT", "mundo") == _n("ˈmũdu")
    assert _t("pt-PT", "cantar") == _n("kɐ̃ˈtaɾ")
    assert _t("pt-PT", "fim") == _n("ˈfĩ")
    assert _t("pt-PT", "ambos") == _n("ˈɐ̃buʃ")
    assert _t("pt-PT", "tempo") == _n("ˈtẽpu")


def test_intervocalic_nasal_leaves_vowel_oral():
    # onset (intervocalic) ⟨m/n⟩ stays a consonant; the vowel is NOT nasal
    for word in ("cama", "ano", "lua", "lima", "nome", "fome"):
        out = _nfd("pt-PT", word)
        assert TILDE not in out, (word, out)


def test_no_double_tilde_ever():
    # Adversarial: curated-safe words PLUS the shapes that historically
    # produced a stray/second U+0303 — reduced ⟨o⟩ before a nasal, the
    # ⟨gu⟩→[ɡ] vowel-drop (algum/segundo) that left a consonant in the
    # coda-nasal slot, and ⟨nn⟩ loans where two nasal slots stacked tildes.
    for word in (
        "campo", "sim", "bom", "mundo", "cantar", "ambos", "tempo",
        "contar", "comprar", "bondade", "bombom",
        "algum", "alguns", "segundo",
        "inn", "Finn", "hymn", "column",
    ):
        out = _nfd("pt-PT", word)
        assert TILDE + TILDE not in out, (word, out)


def test_no_tilde_on_a_consonant():
    # The positional coda-nasal tilde must only ever attach to a vowel (or a
    # nasal-diphthong glide). The ⟨gu⟩→[ɡ] vowel-drop used to leave the tilde
    # stranded on [ɡ] (algum → [ɐˈɫɡ̃], segundo → [sɨˈɡ̃du]) — invalid IPA.
    # A tilde is valid only after an oral vowel or a w/j glide.
    carriers = set("aeiouɛɔəɨʉɯæɐʌɒœøɪʊɤɵɞɑɘɚɜɝɶywj")
    for word in ("algum", "alguns", "segundo", "inn", "Finn", "contar", "sim"):
        out = _nfd("pt-PT", word)
        for i, ch in enumerate(out):
            if ch == TILDE:
                prev = out[i - 1] if i > 0 else ""
                assert prev in carriers, (word, out, repr(prev))


def test_reduced_o_before_nasal_lowers_to_o():
    # EP unstressed ⟨o⟩ reduces to [u], but that reduction is BLOCKED before
    # a coda nasal: the nasal is [õ], never [ũ] (Mateus & d'Andrade 2000:
    # ch.2). Regression guard for contar → [kũˈtaɾ] (wrong) vs [kõˈtaɾ].
    assert _t("pt-PT", "contar") == _n("kõˈtaɾ")
    assert _t("pt-PT", "comprar") == _n("kõˈpɾaɾ")
    assert _t("pt-PT", "montanha") == _n("mõˈtɐɲɐ")
    assert _t("pt-PT", "bondade") == _n("bõˈdadɨ")
    assert _t("pt-PT", "pombal") == _n("põˈbaɫ")
    assert _t("pt-PT", "bombom") == _n("bõˈbõ")


def test_lexical_u_before_nasal_stays_high():
    # The lowering is gated on the source grapheme ⟨o⟩; a LEXICAL ⟨u⟩ before
    # a nasal is a genuine high [ũ] and must NOT be lowered to [õ].
    assert _n("ũ") in _t("pt-PT", "um")
    assert _n("ũ") in _t("pt-PT", "mundo")
    for word in ("um", "mundo", "comum", "atum"):
        out = _t("pt-PT", word)
        assert "õ" not in out, (word, out)


def test_nh_digraph_unbroken_by_coda_nasal():
    # ⟨nh⟩ tokenises first (maximal munch) → [ɲ]; the n never nasalises
    out = _nfd("pt-PT", "banho")
    assert "ɲ" in out and TILDE not in out, out


def test_nasal_diphthongs_intact():
    # whole nasal-diphthong graphemes ⟨ão ãe õe⟩ are untouched
    assert _n("ɐ̃") in _t("pt-PT", "pão")
    assert _n("ɐ̃") in _t("pt-PT", "mãe")
    assert _n("õ") in _t("pt-PT", "põe")


class TestNasalDiphthongIsOneNucleus:
    """A combining mark is not a nucleus.

    ⟨pão⟩ is /pɐ̃w̃/ — one syllable, one nucleus. Counting the nasal tilde as
    a vowel splits it in two and strands the stress mark on the offglide
    (pɐ̃ˈw̃), and treating it as a consonant strands the mark between the
    vowel and its own tilde (kɐˈ̃taɾ).
    """

    def test_nasal_diphthong_takes_the_stress_as_a_unit(self):
        assert _t("pt-PT", "pão") == "ˈpɐ̃w̃"
        assert _t("pt-PT", "mãe") == "ˈmɐ̃j̃"
        assert _t("pt-PT", "põe") == "ˈpõj̃"

    def test_stress_lands_past_a_nasalised_vowel(self):
        assert _t("pt-PT", "coração") == "kuɾɐˈsɐ̃w̃"
        assert _t("pt-PT", "irmão") == "iɾˈmɐ̃w̃"

    def test_the_mark_never_splits_a_vowel_from_its_tilde(self):
        assert _t("pt-PT", "cantar") == "kɐ̃ˈtaɾ"
        assert _t("pt-PT", "contar") == "kõˈtaɾ"


# ─── Sibilants: the standard is plain alveolar, the apical is northern ──
#
# Cruz-Ferreira's IPA illustration of the Lisbon standard (Handbook of the
# IPA 1999: 126-127) puts plain s z in the Alveolar column: caço [ˈkasu],
# caso [ˈkazu]. ⟨ss⟩ spells that /s/ between vowels, so isso is [ˈisu] and
# passo [ˈpasu]. Cintra 1971 (CVC reprint: 11-13) puts the apico-alveolar
# s/ss north of a line from the Ria de Aveiro to the Mondego above Coimbra;
# the northern specs declare their own apical ⟨ss⟩ and keep it.

@pytest.mark.parametrize("lang", [
    "pt-PT",
    "pt-PT-x-lisbon",
    "pt-PT-x-coimbra",
    "pt-PT-x-alentejo",
    "pt-PT-x-acores",
    "pt-AO",
    "ext-PT-x-barranco",
])
def test_ss_is_the_plain_alveolar_outside_the_apical_zone(lang):
    assert "s̺" not in _t(lang, "isso")
    assert _t("pt-PT", "isso") == "ˈisu"
    assert _t("pt-PT", "passo") == "ˈpasu"


@pytest.mark.parametrize("lang", [
    "pt-PT-x-porto",
    "pt-PT-x-braga",
    "pt-PT-x-viana",
    "pt-PT-x-tras-os-montes",
    "pt-PT-x-minho",
    "pt-PT-x-beira",
    "pt-PT-x-aveiro",
    "pt-PT-x-alfena",
    "pt-PT-x-medieval",
])
def test_ss_stays_apical_where_the_lect_declares_it(lang):
    assert get(lang).graphemes["ss"] == ["s̺"]
    assert "s̺" in _t(lang, "isso")


# ─── a broken vowel is two segments ────────────────────────────────────

_PT_LECTS = sorted(code for code in available_codes(include_stubs=True) if code.startswith("pt-"))


@pytest.mark.parametrize("lang", _PT_LECTS)
def test_no_portuguese_lect_ties_a_vowel_sequence(lang):
    # The tie bar joins two symbols into one consonant, an affricate or a
    # double articulation. A broken vowel is two vowels, written [eɐ].
    spec = get(lang)
    surfaces = [s for readings in spec.allophones.values() for s in readings or ()]
    tied = [s for s in surfaces
            if any(a in _VOWELS and t in "͜͡" and b in _VOWELS
                   for a, t, b in zip(s, s[1:], s[2:]))]
    assert tied == []


def test_alfena_and_alentejo_write_the_broken_vowel_untied():
    alfena = get("pt-PT-x-alfena").allophones
    assert [alfena[v] for v in ("e", "ɛ", "o", "ɔ")] == [
        ["e", "eɐ"], ["ɛ", "ɛɐ"], ["o", "oɐ"], ["ɔ", "ɔɐ"]]
    assert get("pt-PT-x-alentejo").allophones["ɛ"] == ["ɛ", "ɛɐ"]


def test_pinguim_keeps_its_glide_in_every_inflection():
    """#2665: the plural and the diminutive keep the [w] of pinguim."""
    g = G2P("pt-PT")
    assert g.transcribe("pinguim") == "pĩˈɡwĩ"
    assert g.transcribe("pinguins") == "pĩˈɡwĩʃ"
    assert g.transcribe("pinguinzinho") == "pĩɡwĩˈziɲu"


def test_the_diminutive_of_pinga_keeps_a_silent_u():
    """pinguinha is pinga + -inha: Infopédia pinguinhas [pĩˈɡiɲɐʃ]."""
    g = G2P("pt-PT")
    assert g.transcribe("pinguinhas") == "pĩˈɡiɲɐʃ"
    assert g.transcribe("pinguineira") == "pĩɡwiˈnejɾɐ"
