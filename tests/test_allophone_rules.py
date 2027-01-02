"""Tests for the post-lexical allophone rule layer (Workstream B8).

The allophone layer is the *second* map: after orthography→phoneme
selection (positional_graphemes + weights), a spec's declarative
``allophone_rules`` rewrite a chosen phoneme to its context-conditioned
surface form. Rules compile into a
:class:`~orthography2ipa.rescorer.LatticeRescorer`
(:class:`~orthography2ipa.allophony.AllophoneRescorer`) run by the engine
after selection and before stress/sandhi.

These tests pin:

* the mechanism — a devoicing rule realises ``/d/ → [t]`` word-finally
  **only**, and an absent ``allophone_rules`` is byte-identical;
* each condition type (word position, coda via syllable_position, stress,
  neighbour grapheme class, neighbour phoneme) fires **only** in context;
* inheritance — a child spec inherits the parent's rules (id-keyed overlay)
  and can override one by id; the forcing-function manifest stays complete;
* composition with a user rescorer (B4);
* the ``apply_allophony`` toggle;
* the two Catalan pilots on gold-derived words.
"""
import pytest

from orthography2ipa import get
from orthography2ipa.allophony import (
    AllophoneRescorer,
    compile_allophone_rescorer,
)
from orthography2ipa.g2p import G2P
from orthography2ipa.pipeline import Pipeline


def _ipa(lang: str, word: str) -> str:
    """Transcription without the primary-stress mark."""
    return G2P(lang).transcribe_word(word).replace("ˈ", "")
from orthography2ipa.json_loader import _overlay_by_id
from orthography2ipa.phonetok import Candidate, PhonetokTokenizer
from orthography2ipa.rescorer import LatticeRescorer
from orthography2ipa.schema import AllophoneRuleModel
from orthography2ipa.types import (
    FIELD_INHERITANCE,
    AllophoneRule,
    InheritanceMode,
    LanguageSpec,
    StressRules,
    fields_missing_inheritance_decision,
)
from tests.tok_best import best_ipa


# ─── helpers ───────────────────────────────────────────────────────────

def _spec(graphemes, rules=(), *, stress=None, code="xx-test"):
    """A minimal synthetic LanguageSpec for a controlled experiment."""
    return LanguageSpec(
        code=code, name="Test", family="Test", script="Latin",
        graphemes=graphemes, allophones={}, allophone_rules=tuple(rules),
        stress=stress,
    )


def _tok_best(spec, word):
    """Tokenizer-path best transcription with the spec's rules applied."""
    tok = PhonetokTokenizer(spec)
    resc = compile_allophone_rescorer(spec.allophone_rules)
    return best_ipa(tok, word, rescorer=resc)


# ─── Mechanism: devoicing word-finally ONLY ────────────────────────────

def test_devoicing_realizes_only_word_final():
    rule = AllophoneRule(id="DEV_D", phonemes=("d",), surface="t",
                         word_final=True)
    spec = _spec({"a": ["a"], "d": ["d"]}, (rule,))
    # 'dad': first /d/ is not final (stays d), last /d/ devoices to t.
    assert _tok_best(spec, "dad") == "dat"
    # single word-final /d/ devoices; word-medial never.
    assert _tok_best(spec, "ad") == "at"
    assert _tok_best(spec, "da") == "da"


def test_absent_allophone_rules_byte_identical():
    plain = _spec({"a": ["a"], "d": ["d"]})  # no rules
    assert compile_allophone_rescorer(plain.allophone_rules) is None
    tok = PhonetokTokenizer(plain)
    for w in ("dad", "ad", "da", "aada"):
        assert best_ipa(tok, w) == best_ipa(tok, w, rescorer=None) == \
            _tok_best(plain, w)


# ─── Each condition type fires only in context ─────────────────────────

def test_word_initial_condition():
    rule = AllophoneRule(id="ASP", phonemes=("k",), surface="kʰ",
                         word_initial=True)
    spec = _spec({"a": ["a"], "k": ["k"]}, (rule,))
    assert _tok_best(spec, "ka") == "kʰa"   # initial k aspirates
    assert _tok_best(spec, "ak") == "ak"    # final k does not


def test_coda_via_syllable_position():
    rule = AllophoneRule(id="DARKL", phonemes=("l",), surface="ɫ",
                         syllable_position="coda")
    spec = _spec({"a": ["a"], "l": ["l"]}, (rule,))
    assert _tok_best(spec, "al") == "aɫ"    # coda l → dark
    assert _tok_best(spec, "la") == "la"    # onset l (before vowel) → clear


def test_neighbor_grapheme_class_flapping():
    # /t/ → [ɾ] between vowels (grapheme-class neighbour conditions).
    rule = AllophoneRule(id="FLAP", phonemes=("t",), surface="ɾ",
                         preceded_by="vowel", followed_by="vowel")
    spec = _spec({"a": ["a"], "t": ["t"]}, (rule,))
    assert _tok_best(spec, "ata") == "aɾa"  # intervocalic → flap
    assert _tok_best(spec, "ta") == "ta"    # onset, no preceding vowel
    assert _tok_best(spec, "at") == "at"    # coda, no following vowel


def test_neighbor_phoneme_condition_nasal_assimilation():
    # /n/ → [ŋ] before a velar phoneme (next slot's chosen phoneme).
    rule = AllophoneRule(id="NVEL", phonemes=("n",), surface="ŋ",
                         followed_by_phoneme=("k",))
    spec = _spec({"a": ["a"], "n": ["n"], "k": ["k"]}, (rule,))
    assert _tok_best(spec, "anka") == "aŋka"  # n before k → ŋ
    assert _tok_best(spec, "ana") == "ana"    # n before a → unchanged


def test_grapheme_source_condition():
    # A rule gated on the slot's SOURCE grapheme fires only for that
    # spelling, even when two graphemes map to the same phoneme. Here both
    # ⟨o⟩ and ⟨u⟩ realise as [u]; the rule lowers [u]→[o] only from ⟨o⟩.
    rule = AllophoneRule(id="SRC", phonemes=("u",), surface="o",
                         grapheme=("o",))
    spec = _spec({"o": ["u"], "u": ["u"], "t": ["t"]}, (rule,))
    assert _tok_best(spec, "to") == "to"   # ⟨o⟩→[u] lowered to [o]
    assert _tok_best(spec, "tu") == "tu"   # lexical ⟨u⟩→[u] untouched


def test_grapheme_source_condition_case_insensitive():
    rule = AllophoneRule(id="SRC", phonemes=("u",), surface="o",
                         grapheme=("o",))
    spec = _spec({"O": ["u"], "t": ["t"]}, (rule,))
    assert _tok_best(spec, "tO") == "to"


def test_stress_condition_fires_only_on_unstressed_engine_path():
    # Stress needs the engine's stress context. Use es-ES (has stress, does
    # not itself reduce), inject a synthetic 'unstressed /a/ → [ɐ]' rule and
    # confirm only the unstressed 'a' of "casa" (paroxytone: first syllable
    # stressed) is rewritten.
    rule = AllophoneRule(id="RED_A", phonemes=("a",), surface="ɐ",
                         stress="unstressed")
    eng = G2P("es-ES", apply_allophony=False,
              pipeline=Pipeline(rescore=(AllophoneRescorer((rule,)),)))
    out = eng.transcribe_word("casa")
    assert "ɐ" in out          # the unstressed final 'a' reduced
    assert out.count("a") >= 1  # the stressed 'a' stayed full


def test_stress_condition_inert_on_tokenizer_path():
    # No stress context on the standalone tokenizer → a stress-conditioned
    # rule never fires (documented parity with stress-conditioned positions).
    rule = AllophoneRule(id="RED_A", phonemes=("a",), surface="ɐ",
                         stress="unstressed")
    spec = _spec({"a": ["a"], "k": ["k"]}, (rule,))
    assert _tok_best(spec, "aka") == "aka"


# ─── Inheritance (OVERLAY_BY_ID, forcing-function) ─────────────────────

def test_field_inheritance_manifest_declares_allophone_rules():
    assert FIELD_INHERITANCE["allophone_rules"] is InheritanceMode.OVERLAY_BY_ID
    # forcing function: every LanguageSpec field has a decision.
    assert fields_missing_inheritance_decision() == frozenset()


def test_child_inherits_parent_allophone_rules():
    # Balearic's parent/graphemes_base is ca-x-medieval, so the overlay edge to
    # test is medieval -> balear: Balearic inherits the whole medieval rule set
    # (the final-cluster pilots) through the id-keyed overlay and then appends
    # its own (stressed-schwa, open-o) rules.
    parent_ids = {r.id for r in get("ca-x-medieval").allophone_rules}
    assert parent_ids  # ca-x-medieval declares the final-cluster pilots
    child_ids = {r.id for r in get("ca-x-balear").allophone_rules}
    assert parent_ids <= child_ids


def test_overlay_by_id_replaces_in_place_and_appends():
    base = (
        AllophoneRule(id="A", phonemes=("d",), surface="t", word_final=True),
        AllophoneRule(id="B", phonemes=("n",), surface="ŋ",
                      followed_by_phoneme=("k",)),
    )
    own = (
        AllophoneRule(id="A", phonemes=("d",), surface="d"),  # override A
        AllophoneRule(id="C", phonemes=("z",), surface="s",
                      word_final=True),                        # append C
    )
    merged = _overlay_by_id(base, own)
    by_id = {r.id: r for r in merged}
    assert [r.id for r in merged] == ["A", "B", "C"]      # order preserved
    assert by_id["A"].surface == "d"                       # replaced in place
    assert by_id["B"].surface == "ŋ"                       # base kept


# ─── Composition with a user rescorer (B4) ─────────────────────────────

def test_composition_with_user_rescorer():
    class PromoteK(LatticeRescorer):
        """Force grapheme 'c' to realise /k/ (not /s/)."""
        def rescore(self, slot, context):
            if slot.grapheme != "c":
                return slot.candidates
            best = min(x.cost for x in slot.candidates)
            return [Candidate("k", best - 1.0)] + [
                x for x in slot.candidates if x.ipa != "k"]

    # A spec where 'c' → /k s/ and a devoicing rule /k/→… no; use a rule that
    # rewrites the promoted /k/ so we can see the two compose in order.
    rule = AllophoneRule(id="KFINAL", phonemes=("k",), surface="q",
                         word_final=True)
    spec = _spec({"a": ["a"], "c": ["s", "k"]}, (rule,), code="yy-test")
    tok = PhonetokTokenizer(spec)
    allo = compile_allophone_rescorer(spec.allophone_rules)
    # User rescorer promotes 'c'→/k/; then allophony rewrites word-final /k/→q.
    assert best_ipa(tok, "ac", rescorer=[PromoteK(), allo]) == "aq"
    # Order matters: allophony first sees /s/ on top (no /k/), so no rewrite.
    assert best_ipa(tok, "ac", rescorer=[allo, PromoteK()]) == "ak"


# ─── apply_allophony toggle ────────────────────────────────────────────

def test_apply_allophony_toggle():
    on = G2P("ca")                        # default True
    off = G2P("ca", apply_allophony=False)
    # 'fred' devoices word-final /d/ → [t] only when allophony is on.
    assert on.transcribe_word("fred").endswith("t")
    assert off.transcribe_word("fred").endswith("d")


def test_apply_allophony_noop_for_spec_without_rules():
    # A spec that declares no rules is unaffected by the (default-on) toggle.
    # ``fi`` stands in for the rules-free case; es-ES used to and no longer
    # can — it declares ES_TRILL_AFTER_CORONAL / ES_NASAL_LABIAL.
    assert not G2P("fi").spec.allophone_rules
    assert G2P("pt").transcribe("casa") == \
        G2P("pt", apply_allophony=False).transcribe("casa")


# ─── Catalan pilots on gold-derived words ──────────────────────────────

@pytest.mark.parametrize("word,expected_final", [
    ("fred", "t"),   # /d/# → [t]  (Wheeler 2005 §5.3)
    ("verd", "t"),
    ("club", "p"),   # /b/# → [p]
])
def test_pilot_catalan_final_devoicing(word, expected_final):
    assert G2P("ca").transcribe_word(word).endswith(expected_final)
    # broad/phonemic output keeps the underlying voiced obstruent.
    assert not G2P("ca", apply_allophony=False).transcribe_word(
        word).endswith(expected_final)


def test_catalan_final_ng_is_velar_nasal_not_devoiced_stop():
    """⟨-ng⟩ is [ŋ], not a devoiced [k].

    Final-cluster simplification deletes the stop of a final nasal+stop
    cluster BEFORE devoicing can apply to it, so ⟨sang⟩ is [ˈsaŋ] and
    ⟨fang⟩ [ˈfaŋ] (Wheeler 2005 §10.4) — a final [k] there would be an
    artefact of running the devoicing rule on a stop that is not
    pronounced at all.
    """
    assert G2P("ca").transcribe_word("sang") == "ˈsaŋ"
    assert G2P("ca").transcribe_word("fang") == "ˈfaŋ"


@pytest.mark.parametrize("word", ["banc", "sang", "fang"])
def test_pilot_catalan_nasal_velar_assimilation(word):
    # /n/ → [ŋ] before a velar (Recasens 1993).
    out = G2P("ca").transcribe_word(word)
    assert "ŋ" in out
    assert "ŋ" not in G2P("ca", apply_allophony=False).transcribe_word(word)


def test_pilot_catalan_nasal_palatal_assimilation():
    """/n/ → [ɲ] before a palato-alveolar, not [ŋ].

    ⟨àngel⟩ is [ˈaɲʒəl]: ⟨g⟩ before a front vowel is /ʒ/, so the nasal
    assimilates to the palato-alveolar place, not to a velar that is not
    there (Recasens 1993; Wheeler 2005 §10.3).
    """
    assert G2P("ca").transcribe_word("àngel") == "ˈaɲʒəl"


class TestConsonantClusterContext:
    """The ``consonant_cluster`` neighbour class.

    A cluster is two or more consonant segments read away from the anchor.
    It is what closed-syllable shortening needs, and it is stated over
    phonological classes only — enumerating the clusters as graphemes is a
    design violation, so the engine has to be able to see them.
    """

    def test_fires_before_two_consonants(self):
        from orthography2ipa.allophony import _begins_consonant_cluster
        from orthography2ipa.phonetok import PhonetokTokenizer

        spec = get("sv")
        tok = PhonetokTokenizer(spec)

        def cluster_after(word: str, index: int) -> bool:
            ctxs = [c for c in tok.tokenize_with_context(word)]
            nxt = ctxs[index].next
            return nxt is not None and _begins_consonant_cluster(nxt, 1)

        # ⟨i⟩ in "vitt" is followed by the geminate ⟨tt⟩ → a cluster
        assert cluster_after("vitt", 1) is True
        # ⟨i⟩ in "vit" is followed by a single ⟨t⟩ → not a cluster
        assert cluster_after("vit", 1) is False

    def test_open_syllable_keeps_the_long_vowel(self):
        # The rule must not fire when a single consonant is followed by a vowel
        assert "iː" in G2P("sv").transcribe_word("vit")


class TestCodaNasalContext:
    """The ``coda_nasal`` neighbour class.

    A vowel nasalises before a nasal that CLOSES its syllable, and stays oral
    before one that opens the next. ⟨an⟩ is not a digraph in any orthography;
    the nasality is a rule, and only a rule can draw this contrast.
    """

    def test_french_nasal_vowel_from_coda(self):
        assert _ipa("fr-FR", "bon") == "bɔ̃"
        assert _ipa("fr-FR", "an") == "ɑ̃"

    def test_french_onset_nasal_stays_oral(self):
        assert _ipa("fr-FR", "bonne") == "bɔn"
        assert _ipa("fr-FR", "ami") == "ami"

    def test_mirandese_follows_its_orthography(self):
        # ⟨nh⟩ is the digraph the Convenção defines; ⟨an⟩ is not one
        assert _ipa("mwl", "pan") == "pɐ̃"
        assert _ipa("mwl", "cana") == "kanɐ"
        assert _ipa("mwl", "danho") == "daɲu"

    def test_vn_pseudo_digraphs_are_gone(self):
        for lang in ("fr-FR", "ast-PT-x-medieval"):
            graphemes = get(lang).graphemes
            for fake in ("an", "en", "in", "on", "un"):
                assert fake not in graphemes, f"{lang}: {fake!r} is not a grapheme"


class TestOffsetContext:
    """A rule can test the grapheme TWO away.

    Some processes look past the grapheme next door. Russian final devoicing
    reaches the ⟨в⟩ of ⟨любовь⟩ because the ⟨ь⟩ after it is word-final and is
    itself silent; the ⟨с⟩ of ⟨гости⟩ softens because the ⟨т⟩ after it stands
    before a soft vowel. Without offset context a spec has to enumerate the
    consonant × soft-vowel product as spellings.
    """

    def test_the_loader_keeps_the_offset_fields(self):
        """The regression that hid this feature for a whole PR.

        json_loader builds AllophoneRule from an explicit key list. When the
        offset keys were missing from it they were dropped at LOAD time and
        every offset rule matched on its OTHER conditions alone — silently, and
        in a direction that still looked plausible.
        """
        rule = next(r for r in get("ru").allophone_rules
                    if r.id == "RU_REGR_PALAT_s")
        assert rule.followed_by_phoneme_2, (
            "the offset condition was dropped at load time — the rule now fires "
            "before ANY dental, not one standing before a soft vowel"
        )

    def test_devoicing_reaches_past_a_silent_soft_sign(self):
        assert _ipa("ru", "любовь") == "lʲubəfʲ"   # ⟨ь⟩ is word-final
        assert _ipa("ru", "кровь") == "krofʲ"

    def test_but_not_past_a_non_final_soft_sign(self):
        """⟨возьми⟩ keeps its voiced ⟨з⟩ — the enumerated keys got this wrong."""
        assert "zʲ" in _ipa("ru", "возьми")

    def test_dental_softens_before_a_dental_that_stands_before_a_soft_vowel(self):
        assert _ipa("ru", "гости") == "ɡosʲtʲɪ"      # Avanesov 1984
        assert _ipa("ru", "снег") == "sʲnʲek"

    def test_but_not_before_a_plain_dental(self):
        assert _ipa("ru", "Анн") == "ann"

    def test_ukrainian_assimilation(self):
        assert _ipa("uk", "Індія") == "inʲdʲija"
        assert _ipa("uk", "Ізмір") == "izʲmʲir"
        # ⟨знання⟩ keeps a plain ⟨з⟩: the ⟨н⟩ after it is not softened by ⟨а⟩
        assert _ipa("uk", "знання") == "znanʲːa"

    def test_a_grapheme_two_slots_ahead_decides(self):
        """``followed_by_grapheme_2`` reads the letter after the next letter."""
        rule = AllophoneRule(id="G2", phonemes=("k",), surface="x",
                             followed_by_grapheme=("b",),
                             followed_by_grapheme_2=("A",))
        spec = _spec({"a": ["a"], "b": ["b"], "t": ["t"], "k": ["k"]}, (rule,))
        assert _tok_best(spec, "kba") == "xba"   # a stands two ahead
        assert _tok_best(spec, "kbt") == "kbt"   # t stands two ahead
        assert _tok_best(spec, "kb") == "kb"     # nothing stands two ahead

    def test_the_loader_and_the_schema_keep_followed_by_grapheme_2(self):
        rule = next(r for r in get("afb").allophone_rules
                    if r.id == "GULF_K_STOP_BEFORE_GLIDE")
        assert "ا" in rule.followed_by_grapheme_2
        model = AllophoneRuleModel(id="X", phonemes="k", surface="x",
                                   followed_by_grapheme_2=["a"])
        assert model.followed_by_grapheme_2 == ["a"]


class TestRequiresOtherNucleus:
    """A vowel-deleting rule must not empty the word of its only nucleus.

    Every prosodic word contains at least one syllable (Hayes 2009; Blevins
    1995), so ``requires_other_nucleus`` gates a ``surface: ""`` rule on some
    OTHER slot carrying a vowel. Romanian's asyllabic word-final ⟨i⟩ is the
    motivating case (Chitoran 2002).
    """

    def test_the_loader_keeps_the_field(self):
        """Dropped at load time, the rule would fire on monosyllables too."""
        rule = next(r for r in get("ro-RO").allophone_rules
                    if r.id == "RO_FINAL_I_ASYLLABIC")
        assert rule.requires_other_nucleus is True

    def test_the_rule_fires_when_the_word_has_another_nucleus(self):
        assert _ipa("ro-RO", "lupi") == "lupʲ"
        assert _ipa("ro-RO", "pomi") == "pomʲ"

    def test_the_rule_is_blocked_on_a_monosyllable(self):
        assert _ipa("ro-RO", "și") == "ʃi"
        assert _ipa("ro-RO", "zi") == "zi"

    def test_a_syllabic_consonant_counts_as_a_nucleus(self):
        """Czech ⟨vlk⟩ and Serbian ⟨prst⟩ are vowel-less WORDS.

        Reading only ``is_ipa_vowel`` would call them nucleus-less and let a
        vowel-deleting rule empty them. The nucleus test must accept a
        syllabic consonant, exactly as ``is_nucleus_only`` does.
        """
        rule = AllophoneRule(id="DROP_E", phonemes=("e",), surface="",
                             word_final=True, requires_other_nucleus=True)
        spec = _spec({"e": ["e"], "v": ["v"], "l": ["l̩"], "k": ["k"]},
                     (rule,))
        # ⟨l⟩ is syllabic: the word HAS another nucleus, so ⟨e⟩ deletes.
        assert _tok_best(spec, "vlke") == "vl̩k"
        # No nucleus anywhere else: ⟨e⟩ must survive.
        assert _tok_best(spec, "vke") == "vke"

    def test_a_word_with_no_nucleus_at_all_keeps_its_vowel(self):
        rule = AllophoneRule(id="DROP_E", phonemes=("e",), surface="",
                             word_final=True, requires_other_nucleus=True)
        spec = _spec({"e": ["e"], "k": ["k"]}, (rule,))
        assert _tok_best(spec, "ke") == "ke"


class TestFollowedByNucleus:
    """A rule can ask whether a nucleus comes LATER in the word.

    ``requires_other_nucleus`` is direction-blind — it fires on the last vowel
    of a polysyllable just as readily as on the first — so it cannot express
    the final-syllable environment that non-final reduction needs. South
    Slavey is the motivating case: /i/ has a lax alternant everywhere except
    the word's last nucleus.
    """

    def test_the_loader_keeps_the_field(self):
        """json_loader builds AllophoneRule from an explicit key list; a field
        missing from that list is dropped at LOAD time and the rule silently
        matches on its other conditions alone."""
        rule = next(r for r in get("xsl").allophone_rules
                    if r.id == "xsl_i_lax_non_final")
        assert rule.followed_by_nucleus is True, (
            "the final-syllable condition was dropped at load time — the rule "
            "now laxes every /i/ in the language, final ones included"
        )

    def test_non_final_nucleus_reduces(self):
        assert _ipa("xsl", "lidí") == "ɮɪ̀tí"
        assert _ipa("xsl", "ɂejide") == "ʔɛ̀tʃɪ̀tɛ̀"

    def test_the_last_nucleus_does_not(self):
        assert _ipa("xsl", "dih") == "tìh"
        assert _ipa("xsl", "ti") == "tʰì"

    def test_it_looks_forward_only(self):
        """⟨ɂetthíghá⟩ has a nucleus on BOTH sides of its ⟨í⟩ and reduces,
        while ⟨líbarí⟩'s final ⟨í⟩ has one only behind it and does not — the
        exact contrast a direction-blind predicate collapses."""
        assert _ipa("xsl", "ɂetthíghá") == "ʔɛ̀tθʰɪ́ɣá"
        assert _ipa("xsl", "líbarí") == "ɮɪ́pàrí"

    def test_it_reaches_past_intervening_consonants(self):
        """⟨dihcho⟩ reduces across ⟨hch⟩: the predicate looks for the next
        NUCLEUS, not the next segment."""
        assert _ipa("xsl", "dihcho") == "tɪ̀ʰtʃʰò"


class TestAMarkAloneIsNoNucleus:
    """A slot whose value is only a combining mark is not a syllable.

    pt-BR writes the coda nasal of ⟨em⟩ as a bare tilde on the ⟨m⟩ slot, so
    ⟨em⟩ is one syllable. The tilde must not count as a later or an other
    nucleus for the vowel before it.
    """

    GRAPHEMES = {"e": ["e"], "m": ["\u0303"], "k": ["k"], "a": ["a"]}

    def test_followed_by_nucleus_skips_a_bare_tilde(self):
        rule = AllophoneRule(id="RAISE_E", phonemes=("e",), surface="i",
                             followed_by_nucleus=True)
        spec = _spec(self.GRAPHEMES, (rule,))
        assert _tok_best(spec, "em") == "e\u0303"
        assert _tok_best(spec, "eka") == "ika"

    def test_requires_other_nucleus_skips_a_bare_tilde(self):
        rule = AllophoneRule(id="DROP_E", phonemes=("e",), surface="",
                             requires_other_nucleus=True)
        spec = _spec(self.GRAPHEMES, (rule,))
        assert _tok_best(spec, "em") == "e\u0303"
        assert _tok_best(spec, "eka") == "ka"


class TestStressConditionedRulesReachTheEngine:
    """A ``stress`` rule needs the beam that carries stress context.

    The plain tokenizer beam has no syllabification, so a ``RescoreContext``
    built on it answers ``is_stressed is None`` and a stress-conditioned rule
    declines to fire. The engine used to take that beam for any spec without
    ``positional_graphemes``, which left such a rule loaded, schema-validated,
    documented in ``notes`` — and dead. ``br`` is the first spec to declare a
    stress-conditioned rule without positional data, so it is the first to
    need the switch.
    """

    def test_the_spec_has_no_positional_data(self):
        """The precondition: br is one of the specs that used to lose them."""
        spec = get("br")
        assert not spec.has_positional_data()
        assert any(r.stress for r in spec.allophone_rules)

    def test_the_stress_conditioned_rule_fires(self):
        """⟨avaloù⟩ [aˈvaːlu]: only the stressed penult lengthens."""
        assert G2P("br").transcribe_word("avaloù") == "aˈvaːlu"

    def test_it_fires_on_the_candidate_lattice_too(self):
        """``word_candidates`` reads the same beam, so its top agrees."""
        engine = G2P("br")
        assert engine.word_candidates("avaloù", k=1)[0] == \
            engine.transcribe_word("avaloù")
