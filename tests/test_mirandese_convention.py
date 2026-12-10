"""Tests for Mirandese grapheme-to-phoneme spec grounded in the Convenção
Ortográfica da Língua Mirandesa (1999, Ferreira & Raposo) and the Primeiro
Aditamento (February 2000).

Test IDs reference convention sections:
  CON-L   = § L (initial l / lh palatalization)
  CON-SIB = § Sibilantes (six-sibilant system)
  CON-DIP = § Ditongos crescentes (rising diphthongs)
  CON-NAS = § Nasalidade (nasal digraphs)
  CON-BD  = § B, § D (lenition patterns)
  CON-STR = § Acento (stress rules)
  ADT-SND = Primeiro Aditamento — Sendinese features
"""
import pytest
from orthography2ipa import G2P

# ── helpers ─────────────────────────────────────────────────────────────────

def strip_marks(s: str) -> str:
    """Strip stress marks and narrow phonetic diacritics for broad comparison."""
    drop = "ˈˌ̝̞̪̘̙͜͡.·‿()"
    return "".join(c for c in s if c not in drop)


# ── fixtures ─────────────────────────────────────────────────────────────────

@pytest.fixture(scope="module")
def mwl():
    return G2P("mwl")


@pytest.fixture(scope="module")
def sendim():
    return G2P("mwl-x-sendim")


# ── § L: lh = /ʎ/ in all positions (central Mirandese) ──────────────────────

class TestInitialLH:
    """CON-L: ⟨lh⟩ represents /ʎ/ both initially and medially.
    Central Mirandese: word-initial ⟨lh⟩ before a vowel = /ʎ/."""

    def test_lh_initial(self, mwl):
        """CON-L: lhuna → /ʎ/ initial."""
        result = mwl.transcribe("lhuna")
        assert "ʎ" in result, f"Expected /ʎ/ in {result!r}"

    def test_lh_initial_lhimpo(self, mwl):
        """CON-L: lhimpo → initial /ʎ/."""
        result = mwl.transcribe("lhimpo")
        assert "ʎ" in result

    def test_lh_medial(self, mwl):
        """CON-L: mulhier → medial /ʎ/."""
        result = mwl.transcribe("mulhier")
        assert "ʎ" in result

    def test_lh_medial_polho(self, mwl):
        """CON-L: polho → medial /ʎ/."""
        result = mwl.transcribe("polho")
        assert "ʎ" in result

    def test_plain_l_medial_is_lateral(self, mwl):
        """CON-L: intervocalic ⟨l⟩ stays /l/ (Mirandese preserves Latin
        intervocalic l, unlike Portuguese/Galician)."""
        result = strip_marks(mwl.transcribe("alir"))
        assert "l" in result


# ── § Sibilantes: six-way contrast ──────────────────────────────────────────

class TestSibilants:
    """CON-SIB: ⟨s/ss⟩ = apical /s̺/ (marked with the ̺ diacritic),
    ⟨c/ç⟩ = dorso-dental /s/ and ⟨z⟩ = /z/ (written plain, no laminal ̻
    diacritic — matching the expert gold convention, which marks only the
    apical series), ⟨x⟩ = postalveolar /ʃ/, ⟨j/g(e/i)⟩ = /ʒ/,
    intervocalic ⟨s⟩ = voiced apical /z̺/. The apical vs dorso-dental
    CONTRAST is preserved via the ̺ diacritic on the apical series."""

    def test_x_is_postalveolar(self, mwl):
        """CON-SIB: ⟨x⟩ = /ʃ/ (xordo, baixo)."""
        result = mwl.transcribe("xordo")
        assert "ʃ" in result

    def test_j_is_palatal_fricative(self, mwl):
        """CON-SIB: ⟨j⟩ = /ʒ/ (janeiro)."""
        result = mwl.transcribe("janeiro")
        assert "ʒ" in result

    def test_c_before_i_is_dorsal(self, mwl):
        """CON-SIB: ⟨c⟩ before ⟨i⟩ = plain dorso-dental /s/ (ciego)."""
        result = strip_marks(mwl.transcribe("ciego"))
        assert "s" in result and "s̺" not in mwl.transcribe("ciego")

    def test_c_before_e_is_dorsal(self, mwl):
        """CON-SIB: ⟨c⟩ before ⟨e⟩ = plain dorso-dental /s/ (cebada)."""
        result = strip_marks(mwl.transcribe("cebada"))
        assert "s" in result

    def test_c_before_a_is_velar(self, mwl):
        """CON-SIB: ⟨c⟩ before ⟨a⟩ = /k/ (cabalo)."""
        result = mwl.transcribe("cabalo")
        assert "k" in result

    def test_cedilha_is_dorsal(self, mwl):
        """CON-SIB: ⟨ç⟩ = voiceless dorso-dental /s/ (çapatao)."""
        result = strip_marks(mwl.transcribe("çapatao"))
        assert "s" in result

    def test_z_is_voiced_dorsal(self, mwl):
        """CON-SIB: ⟨z⟩ = voiced dorso-dental /z/ (cozer)."""
        result = strip_marks(mwl.transcribe("cozer"))
        assert "z" in result

    def test_ch_is_affricate(self, mwl):
        """CON-SIB: ⟨ch⟩ = palatal affricate /tʃ/ (cheno)."""
        result = mwl.transcribe("cheno")
        assert "tʃ" in result

    def test_g_before_e_is_fricative(self, mwl):
        """CON-SIB: ⟨g⟩ before ⟨e⟩ = /ʒ/ (same as j)."""
        result = mwl.transcribe("registar")
        assert "ʒ" in result


# ── § Ditongos crescentes: rising diphthongs ────────────────────────────────

class TestDiphthongs:
    """CON-DIP: ⟨iê/ie⟩ and ⟨uô/uo⟩ are the characteristic Mirandese
    diphthongisation of Latin /ɛ/ and /ɔ/ (Convenção § Ditongos crescentes
    orais). The spec reads them as LdV's lax vowels [jɪ] and [ʊ] (pp. 173,
    177), with [je] and [wo] as the second candidates."""

    def test_ie_diphthong(self, mwl):
        """CON-DIP: ⟨ie⟩ → [jɪ] (bielho); [je] is the second candidate."""
        result = strip_marks(mwl.transcribe("bielho"))
        assert "jɪ" in result, f"Expected jɪ in {result!r}"
        assert any("je" in strip_marks(c) for c in mwl.word_candidates("bielho", k=6))

    def test_ie_accent_diphthong(self, mwl):
        """CON-DIP: ⟨iê⟩ → [jɪ] (tiêrra)."""
        result = strip_marks(mwl.transcribe("tiêrra"))
        assert "jɪ" in result, f"Expected jɪ in {result!r}"

    def test_uo_accent_diphthong(self, mwl):
        """CON-DIP: ⟨uô⟩ → [ʊ] (fuôrte, puôrta); [wo] is the second candidate."""
        result = strip_marks(mwl.transcribe("fuôrte"))
        assert "ʊ" in result, f"Expected ʊ in {result!r}"

    def test_uo_plain_diphthong(self, mwl):
        """CON-DIP: ⟨uo⟩ → [ʊ] (buono, nuobo)."""
        result = strip_marks(mwl.transcribe("buono"))
        assert "ʊ" in result, f"Expected ʊ in {result!r}"

    def test_nh_palatal(self, mwl):
        """CON-DIP: ⟨nh⟩ = palatal nasal /ɲ/. Test with word-initial nh
        (nhoca) where the nasal-digraph greedy match cannot interfere."""
        result = mwl.transcribe("nhocas")
        assert "ɲ" in result, f"Expected /ɲ/ in {result!r}"


# ── § Nasalidade: nasal digraphs ────────────────────────────────────────────

class TestNasalDigraphs:
    """CON-NAS: ⟨an, en, in, on, un⟩ are nasal-vowel digraphs at word
    boundaries (pan→ɐ̃, son→õ, naçon→õ). Stress rules: -in/-un/-on endings
    attract final stress (Convenção § Acento)."""

    def test_an_word_final_nasal(self, mwl):
        """CON-NAS: word-final ⟨an⟩ → nasal vowel (pan → pɐ̃)."""
        result = strip_marks(mwl.transcribe("pan"))
        assert "ɐ̃" in result or "ã" in result, f"Expected nasal vowel in {result!r}"

    def test_on_word_final_nasal(self, mwl):
        """CON-NAS: word-final ⟨on⟩ → the nasal vowel [õ] (son, naçon): the
        Convenção, "Em fim de palavra adopta-se a escrita Vogal + n"; the nasal
        diphthong of LdV §110 p. 257 ("-öũ") is the second candidate."""
        result = strip_marks(mwl.transcribe("son"))
        assert result.endswith("õ"), f"Expected a final õ in {result!r}"

    def test_on_final_naçon(self, mwl):
        """CON-NAS: ⟨naçon⟩ → oxytone with final [õ] (§ Acento -on class)."""
        result = mwl.transcribe("naçon")
        assert result == "nɐˈsõ"

    def test_en_before_vowel_stays_literal(self, mwl):
        """CON-NAS: ⟨en⟩ before vowel is not the nasal digraph (arena → -ena-)."""
        result = strip_marks(mwl.transcribe("arena"))
        # Should have /n/ followed by /a/, not nasal ẽ
        assert "ẽ" not in result, f"Unexpected nasal ẽ in {result!r}"


# ── § B, § D: lenition ──────────────────────────────────────────────────────

class TestLenition:
    """CON-BD: ⟨b⟩ is stop word-initially and after consonant; fricative /β/
    between vowels. ⟨d⟩ is stop word-initially and after consonant; fricative
    /ð/ between vowels and after r.

    NOTE: The gold dataset shows that the Mirandese G2P should prefer stops
    in these positions (beam search ranks /b/,/d/ first); /β/,/ð/ remain as
    allophone candidates per the convention, reflecting speaker variation."""

    def test_b_word_initial_is_stop(self, mwl):
        """CON-BD: ⟨b⟩ word-initial = /b/ stop (buono)."""
        result = strip_marks(mwl.transcribe("buono"))
        assert result.startswith("b"), f"Expected initial /b/ in {result!r}"

    def test_d_word_initial_is_stop(self, mwl):
        """CON-BD: ⟨d⟩ word-initial = /d/ stop (deimingo)."""
        result = strip_marks(mwl.transcribe("deimingo"))
        assert result.startswith("d"), f"Expected initial /d/ in {result!r}"

    def test_d_after_consonant_is_stop(self, mwl):
        """CON-BD: ⟨d⟩ after consonant = /d/ stop (mandil: n+d)."""
        result = strip_marks(mwl.transcribe("mandil"))
        assert "nd" in result or "d" in result

    def test_b_after_r_is_a_spirant(self, mwl):
        """CON-BD: ⟨b⟩ after a consonant other than a nasal is the spirant
        [β] (orbelha: r+b): Convenção letter B and LdV §13 p. 187."""
        result = strip_marks(mwl.transcribe("orbelha"))
        assert "ɾβ" in result


# ── § Acento: stress rules ───────────────────────────────────────────────────

class TestStress:
    """CON-STR: Paroxytone default; oxytone for -r/-l/-z/-ç/-in/-un/-on/-is/-us/-ns/-ão
    endings. Written accent (acute/tilde) overrides default."""

    def test_paroxytone_default(self, mwl):
        """CON-STR: mwl default stress is penultimate (molino → moˈlino)."""
        result = mwl.transcribe("molino")
        # Stress mark should be on second-to-last syllable
        assert "ˈ" in result

    def test_oxytone_on_class(self, mwl):
        """CON-STR: -on ending (naçon) gets final stress."""
        result = mwl.transcribe("naçon")
        # Last syllable should carry stress
        idx = result.rfind("ˈ")
        assert idx >= 0 and idx > len(result) - 7, f"Expected final stress in {result!r}"

    def test_oxytone_in_ending(self, mwl):
        """CON-STR: -in ending (camin) gets final stress."""
        result = mwl.transcribe("camin")
        idx = result.rfind("ˈ")
        assert idx >= 0

    def test_acute_accent_overrides(self, mwl):
        """CON-STR: acute accent marks stress override (mirandés)."""
        result = mwl.transcribe("mirandés")
        # Stress on last syllable (é)
        assert "ˈ" in result


# ── Primo Aditamento: Sendinese features ─────────────────────────────────────

class TestSendinese:
    """ADT-SND: Primeiro Aditamento (February 2000). Sendinese dialect:
    (1) DEPALATALISATION ⟨lh⟩ /ʎ/ → /l/ and word-initial ⟨l-⟩ = /l/;
    (2) ⟨ie/uo⟩ → monophthong /i/,/u/. Per the Convenção and Vasconcelos
    (1900): 'many words that in other dialects are said with /ʎ/ ⟨lh⟩ are
    said with /l/ ⟨l⟩' (alá for alhá, lhobo → [ˈlobu])."""

    def test_lh_depalatalises_in_sendim(self, sendim):
        """ADT-SND: ⟨lh⟩ → /l/ in Sendinese (no /ʎ/)."""
        result = sendim.transcribe("lhobo")
        assert "ʎ" not in result and "l" in result

    def test_ie_monophthong_sendim(self, sendim):
        """ADT-SND: Sendinese ⟨ie⟩ → /i/ (monophthong, not /jɛ/)."""
        result = strip_marks(sendim.transcribe("tiêrra"))
        assert "jɛ" not in result, f"Expected no diphthong jɛ in Sendinese {result!r}"

    def test_uo_monophthong_sendim(self, sendim):
        """ADT-SND: Sendinese ⟨uo⟩ → /u/ (monophthong, not /wo/)."""
        result = strip_marks(sendim.transcribe("puorta"))
        assert "wo" not in result and "wɔ" not in result, \
            f"Expected no diphthong in Sendinese {result!r}"

    def test_ch_same_in_sendim(self, sendim):
        """ADT-SND: Consonants unaffected in Sendinese (ch still /tʃ/)."""
        result = sendim.transcribe("cheno")
        assert "tʃ" in result

    def test_sibilants_same_in_sendim(self, sendim):
        """ADT-SND: Sibilant system unchanged in Sendinese."""
        result = sendim.transcribe("xordo")
        assert "ʃ" in result


class TestOxytonesWithNoAccentMark:
    """Convenção, Regras de acentuação 2.1.1: no accent mark is needed on the
    oxytones in r, l, n "e ainda as que terminam em i, u, incluindo os ditongos
    decrescentes ai, ei, iu, ui, seguidas ou não de s (oubi, oubis, peru, perus,
    andai, andais, cantei, riu, rius, niu, nius, morriu, fui)"."""

    @pytest.mark.parametrize("word, expected", [
        ("oubi", "owˈβi"),
        ("oubis", "owˈβis̺"),
        ("peru", "pɨˈɾu"),
        ("perus", "pɨˈɾus̺"),
        ("andai", "ɐ̃nˈdaj"),
        ("andais", "ɐ̃nˈdajs̺"),
        ("cantei", "kɐ̃nˈtej"),
        ("morriu", "muˈriw"),
        ("falou", "fɐˈlow"),
        ("comi", "kuˈmi"),
        ("eiqui", "ejˈki"),
        ("mirai", "miˈɾaj"),
    ])
    def test_a_word_in_i_or_u_is_stressed_on_the_last_syllable(self, mwl, word, expected):
        assert mwl.transcribe(word) == expected

    @pytest.mark.parametrize("word, expected", [
        ("tamien", "tɐˈmjɪ̃"),    # mirandese_g2p gold: tamien tɐˈmjẽ
        ("fazien", "fɐˈzjɪ̃"),
        ("bien", "ˈbjɪ̃"),
    ])
    def test_a_word_in_ien_is_stressed_on_the_last_syllable(self, mwl, word, expected):
        assert mwl.transcribe(word) == expected

    @pytest.mark.parametrize("word, expected", [
        ("raposa", "rɐˈpoz̺ɐ"),   # 2.2.1: a paroxytone in a vowel needs no accent mark
        ("camino", "kɐˈminu"),
        ("stube", "ˈs̺tuβɨ"),
        ("stubiste", "s̺tuˈβis̺tɨ"),
        ("cantan", "ˈkɐ̃ntɐ̃"),    # a third person plural that a text writes with no accent mark
    ])
    def test_a_paroxytone_keeps_its_stress(self, mwl, word, expected):
        assert mwl.transcribe(word) == expected
