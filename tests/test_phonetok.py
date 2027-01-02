"""Grapheme segmentation, token kinds and the lattice of the engine.

Validates:
- Maximal-munch grapheme tokenization
- Token types (GRAPHEME, WHITESPACE, PUNCTUATION, DIGIT, UNKNOWN)
- IPA lattice and best reading
- Edge cases: empty strings, all-punctuation, mixed content
"""
import pytest

import orthography2ipa
from orthography2ipa import G2P
from orthography2ipa.phonetok import TokenKind
from tests.lattice_best import best_ipa, context_sequence, grapheme_tokens, table_g2p
from orthography2ipa.types import LanguageSpec


# ═══════════════════════════════════════════════════════════════════════════
# Fixtures
# ═══════════════════════════════════════════════════════════════════════════

@pytest.fixture
def tok_pt() -> G2P:
    return table_g2p(orthography2ipa.get("pt-PT"))


@pytest.fixture
def tok_simple() -> G2P:
    """Tokenizer for a trivial spec to test algorithmic behaviour."""
    spec = LanguageSpec(
        code="test",
        name="Test",
        family="Test",
        script="Latin",
        graphemes={
            "a": ["a"],
            "b": ["b"],
            "c": ["k", "s"],  # ambiguous
            "ch": ["tʃ"],  # digraph must win over c + h
            "h": ["h"],
        },
        allophones={
            "a": ["a"],
            "b": ["b", "β"],
            "k": ["k"],
            "s": ["s"],
            "tʃ": ["tʃ"],
            "h": ["h"],
        },
    )
    return table_g2p(spec)


# ═══════════════════════════════════════════════════════════════════════════
# Tokenization — basics
# ═══════════════════════════════════════════════════════════════════════════

class TestTokenizeBasics:
    """Basic tokenization tests."""

    def test_single_letter_graphemes(self, tok_simple):
        tokens = context_sequence(tok_simple, "ab").tokens
        graphemes = [t.grapheme for t in tokens if t.kind == TokenKind.GRAPHEME]
        assert graphemes == ["a", "b"]

    def test_maximal_munch_digraph(self, tok_simple):
        """'ch' should match as one grapheme, not 'c' + 'h'."""
        tokens = context_sequence(tok_simple, "ch").tokens
        graphemes = [t.grapheme for t in tokens if t.kind == TokenKind.GRAPHEME]
        assert graphemes == ["ch"]

    def test_digraph_in_word(self, tok_simple):
        """'achb' should be a + ch + b."""
        tokens = context_sequence(tok_simple, "achb").tokens
        graphemes = [t.grapheme for t in tokens if t.kind == TokenKind.GRAPHEME]
        assert graphemes == ["a", "ch", "b"]

    def test_empty_string(self, tok_simple):
        tokens = context_sequence(tok_simple, "").tokens
        # May return BOS/EOS or empty list depending on impl
        grapheme_tokens = [t for t in tokens if t.kind == TokenKind.GRAPHEME]
        assert len(grapheme_tokens) == 0


# ═══════════════════════════════════════════════════════════════════════════
# Tokenization — special token types
# ═══════════════════════════════════════════════════════════════════════════

class TestTokenKinds:
    """Tests for different TokenKind classifications."""

    def test_whitespace_token(self, tok_pt):
        tokens = context_sequence(tok_pt, "a b").tokens
        kinds = [t.kind for t in tokens]
        assert TokenKind.WHITESPACE in kinds

    def test_punctuation_token(self, tok_pt):
        tokens = context_sequence(tok_pt, "a.b").tokens
        kinds = [t.kind for t in tokens]
        assert TokenKind.PUNCTUATION in kinds

    def test_digit_token(self, tok_pt):
        tokens = context_sequence(tok_pt, "a1b").tokens
        kinds = [t.kind for t in tokens]
        assert TokenKind.DIGIT in kinds

    def test_unknown_character(self, tok_simple):
        """Characters not in the grapheme table → UNKNOWN."""
        tokens = context_sequence(tok_simple, "aZb").tokens
        kinds = [t.kind for t in tokens]
        # 'Z' isn't in the grapheme table, so it should be UNKNOWN
        assert TokenKind.UNKNOWN in kinds

    def test_all_punctuation(self, tok_pt):
        tokens = context_sequence(tok_pt, "!?.,:;").tokens
        grapheme_tokens = [t for t in tokens if t.kind == TokenKind.GRAPHEME]
        assert len(grapheme_tokens) == 0


# ═══════════════════════════════════════════════════════════════════════════
# Tokenization — real languages
# ═══════════════════════════════════════════════════════════════════════════

class TestTokenizeRealLanguages:
    """Tokenization with actual language specs."""

    def test_portuguese_ch_digraph(self, tok_pt):
        tokens = context_sequence(tok_pt, "chuva").tokens
        graphemes = [t.grapheme for t in tokens if t.kind == TokenKind.GRAPHEME]
        assert graphemes[0] == "ch"

    def test_portuguese_lh_digraph(self, tok_pt):
        tokens = context_sequence(tok_pt, "alho").tokens
        graphemes = [t.grapheme for t in tokens if t.kind == TokenKind.GRAPHEME]
        assert "lh" in graphemes


# ═══════════════════════════════════════════════════════════════════════════
# Best reading
# ═══════════════════════════════════════════════════════════════════════════

class TestBestReading:
    def test_portuguese_chuva(self, tok_pt):
        # 'ch' → /ʃ/ in Portuguese
        assert "ʃ" in best_ipa(tok_pt, "chuva")


# ═══════════════════════════════════════════════════════════════════════════
# Spellings of one letter read alike
# ═══════════════════════════════════════════════════════════════════════════

class TestEveryVocabularyGraphemeRoundTrips:
    """mh writes ⟨ņ ļ⟩ in NFC and again as n/l + U+0327. grc writes the
    smooth-breathing vowels ⟨ἀ ἐ …⟩ and folds U+0313. nhx writes ⟨u⟩ only
    inside the digraphs ⟨cu hu qu⟩.
    """

    def test_keys_take_the_form_the_text_takes(self):
        import unicodedata
        tok = table_g2p(orthography2ipa.get("mh"))
        nfd = "n\u0327"
        assert unicodedata.normalize("NFC", nfd) == "\u0146"
        assert _graphemes(tok, nfd) == _graphemes(tok, "\u0146") == ["\u0146"]

    def test_folded_twin_is_not_a_key(self):
        tok = table_g2p(orthography2ipa.get("grc"))
        assert _graphemes(tok, "\u1f00") == _graphemes(tok, "\u03b1") == ["\u03b1"]

    @pytest.mark.parametrize("word", ["cu", "tecu", "cuc"])
    def test_a_digraph_letter_without_a_reading_stays_in_the_digraph(
            self, word):
        tok = table_g2p(orthography2ipa.get("nhx"))
        assert "u" not in orthography2ipa.get("nhx").graphemes
        assert "".join(_graphemes(tok, word)) == word


# ═══════════════════════════════════════════════════════════════════════════
# Token dataclass
# ═══════════════════════════════════════════════════════════════════════════

class TestToken:
    """Tests for the Token frozen dataclass."""

    def test_token_is_frozen(self, tok_pt):
        tokens = context_sequence(tok_pt, "a").tokens
        if tokens:
            with pytest.raises(Exception):  # FrozenInstanceError
                tokens[0].kind = TokenKind.DIGIT

    def test_token_has_grapheme(self, tok_pt):
        tokens = context_sequence(tok_pt, "a").tokens
        grapheme_tokens = [t for t in tokens if t.kind == TokenKind.GRAPHEME]
        assert len(grapheme_tokens) >= 1
        assert grapheme_tokens[0].grapheme == "a"


# ═══════════════════════════════════════════════════════════════════════════
# Edge cases
# ═══════════════════════════════════════════════════════════════════════════

class TestEdgeCases:
    """Edge cases and boundary conditions."""

    def test_single_character(self, tok_pt):
        slots = tok_pt.ipa_lattice("a", beam_width=3)
        assert len(slots) == 1

    def test_whitespace_only(self, tok_pt):
        tokens = context_sequence(tok_pt, "   ").tokens
        grapheme_tokens = [t for t in tokens if t.kind == TokenKind.GRAPHEME]
        assert len(grapheme_tokens) == 0

    def test_mixed_content(self, tok_pt):
        """Text with graphemes, spaces, punctuation, and digits."""
        tokens = context_sequence(tok_pt, "Olá, mundo! 42").tokens
        kinds = {t.kind for t in tokens}
        assert TokenKind.GRAPHEME in kinds
        assert TokenKind.WHITESPACE in kinds
        assert TokenKind.PUNCTUATION in kinds
        assert TokenKind.DIGIT in kinds

    def test_case_sensitivity(self, tok_pt):
        """Tokenizer typically lowercases or handles case."""
        # The exact behaviour depends on implementation — just check it doesn't crash
        tokens = context_sequence(tok_pt, "OLÁ").tokens
        assert len(tokens) >= 1

    def test_capital_i_non_turkish_uses_plain_lower(self):
        """Non-Turkish languages must keep Python's plain str.lower()
        behaviour for capital I — the Turkish dotted/dotless casing
        fix is language-conditional and must not change this."""
        tok_en = table_g2p(orthography2ipa.get("en-GB"))
        assert _graphemes(tok_en, "Island") == _graphemes(tok_en, "island")
        tok_pt = table_g2p(orthography2ipa.get("pt-PT"))
        assert _graphemes(tok_pt, "Ilha") == _graphemes(tok_pt, "ilha")


# ═══════════════════════════════════════════════════════════════════════════
# Positional-only grapheme keys (no base `graphemes` entry)
# ═══════════════════════════════════════════════════════════════════════════

class TestPositionalOnlyGraphemes:
    """A grapheme declared only via `positional_graphemes` (no matching key
    in the base `graphemes` dict) must still be discoverable by the
    maximal-munch trie — otherwise the tokenizer never recognises the
    sequence and falls back to matching it as individual UNKNOWN/single-
    letter tokens."""

    @pytest.fixture
    def tok_positional_only(self) -> G2P:
        from orthography2ipa.types import GraphemePosition

        spec = LanguageSpec(
            code="test-positional-only",
            name="Test Positional Only",
            family="Test",
            script="Latin",
            graphemes={
                "a": ["a"],
                "c": ["k"],
            },
            allophones={
                "a": ["a"],
                "k": ["k"],
                "n": ["n"],
                "m": ["m"],
            },
            positional_graphemes={
                # "en" has NO entry in the base `graphemes` dict — it is
                # a synthetic purely-positional digraph (real-world
                # examples of positional-only keys with no base entry
                # include barrancos's r/l/s/g/c/qu/x).
                "en": {
                    GraphemePosition.WORD_FINAL: ["ẽ"],
                    GraphemePosition.DEFAULT: ["en"],
                },
            },
        )
        return table_g2p(spec)

    @pytest.fixture
    def tok_positional_only_no_default(self) -> G2P:
        """A positional-only grapheme with NO `DEFAULT` position declared
        at all (matching barrancos's real r/l/s/g/c/qu/x keys), forcing
        the seeding fallback to `next(iter(pos_map.values()))` — the
        first declared position — rather than `pos_map[DEFAULT]`."""
        from orthography2ipa.types import GraphemePosition

        spec = LanguageSpec(
            code="test-positional-only-no-default",
            name="Test Positional Only No Default",
            family="Test",
            script="Latin",
            graphemes={
                "a": ["a"],
                "c": ["k"],
            },
            allophones={
                "a": ["a"],
                "k": ["k"],
                "n": ["n"],
                "m": ["m"],
            },
            positional_graphemes={
                # "en" has NO base `graphemes` entry and NO DEFAULT
                # position, so seeding must fall back to whichever
                # position happens to be first in the dict.
                "en": {
                    GraphemePosition.WORD_INITIAL: ["en"],
                    GraphemePosition.WORD_FINAL: ["ẽ"],
                },
            },
        )
        return table_g2p(spec)

    def test_positional_only_digraph_no_default_enters_trie(
        self, tok_positional_only_no_default
    ):
        """Even without a DEFAULT position, the fallback to the first
        declared position must still seed the trie so 'en' is matched as
        a single grapheme token instead of falling back to per-character
        matching."""
        tokens = context_sequence(tok_positional_only_no_default, "en").tokens
        grapheme_tokens = [
            t for t in tokens if t.kind == TokenKind.GRAPHEME
        ]
        assert len(grapheme_tokens) == 1
        assert grapheme_tokens[0].grapheme == "en"
        assert grapheme_tokens[0].ipa == ("en",)

    def test_positional_only_digraph_enters_trie(self, tok_positional_only):
        """'en' must be matched as a single grapheme token, not split into
        'e' (unknown, since 'e' isn't even a base grapheme here) + 'n'."""
        tokens = context_sequence(tok_positional_only, "en").tokens
        grapheme_tokens = [
            t for t in tokens if t.kind == TokenKind.GRAPHEME
        ]
        assert len(grapheme_tokens) == 1
        assert grapheme_tokens[0].grapheme == "en"

    def test_positional_only_digraph_has_ipa(self, tok_positional_only):
        """The token carries a non-empty IPA seeded from its positional
        candidates (DEFAULT preferred) even though it has no base entry."""
        tokens = context_sequence(tok_positional_only, "en").tokens
        grapheme_tokens = [
            t for t in tokens if t.kind == TokenKind.GRAPHEME
        ]
        assert grapheme_tokens[0].ipa == ("en",)

    def test_maximal_munch_still_wins_over_positional_only(
        self, tok_positional_only
    ):
        """Maximal munch: 'en' (2 chars, positional-only) must be preferred
        over matching just as unknown single characters."""
        tokens = context_sequence(tok_positional_only, "cen").tokens
        grapheme_tokens = [
            t for t in tokens if t.kind == TokenKind.GRAPHEME
        ]
        assert [t.grapheme for t in grapheme_tokens] == ["c", "en"]


class TestPrevocalicGlideBackoff:
    """A multigraph listed in ``prevocalic_glide_backoff`` gives its last
    letter to the next syllable when a vowel letter follows, and stays whole
    before a consonant or at the end of the word."""

    @staticmethod
    def _tok(backoff, graphemes=None) -> G2P:
        spec = LanguageSpec(
            code="test-glide-backoff",
            name="Test Glide Backoff",
            family="Test",
            script="Latin",
            graphemes=graphemes or {
                "a": ["a"], "e": ["ə"], "k": ["k"], "w": ["w"], "ew": ["ɛw"],
            },
            allophones={},
            prevocalic_glide_backoff=backoff,
        )
        return table_g2p(spec)

    def test_before_a_vowel_letter_the_glide_starts_the_next_grapheme(self):
        tok = self._tok(("ew",))
        assert _graphemes(tok, "kewa") == ["k", "e", "w", "a"]

    def test_before_a_consonant_or_word_end_the_multigraph_is_kept(self):
        tok = self._tok(("ew",))
        assert _graphemes(tok, "kewk") == ["k", "ew", "k"]
        assert _graphemes(tok, "kew") == ["k", "ew"]

    def test_an_unlisted_multigraph_is_kept(self):
        assert _graphemes(self._tok(()), "kewa") == ["k", "ew", "a"]

    def test_the_match_ignores_case(self):
        assert _graphemes(self._tok(("EW",)), "KEWA") == ["k", "e", "w", "a"]

    def test_no_backoff_when_a_part_has_no_reading(self):
        tok = self._tok(("ew",), {"a": ["a"], "k": ["k"], "w": ["w"], "ew": ["ɛw"]})
        assert _graphemes(tok, "kewa") == ["k", "ew", "a"]


# ═══════════════════════════════════════════════════════════════════════════
# Vowel-gated digraph before an apostrophe inside a word
# ═══════════════════════════════════════════════════════════════════════════

def _gated_spec(**fields) -> LanguageSpec:
    """A spec with a consonant+⟨u⟩ digraph, the shape the vowel gate reads."""
    graphemes = {"q": ["k"], "u": ["y"], "qu": ["k"], "i": ["i"],
                 "l": ["l"], "k": ["k"], **fields.pop("graphemes", {})}
    return LanguageSpec(
        code="test-gate", name="Test", family="Test", script="Latin",
        graphemes=graphemes,
        allophones={"k": ["k"], "y": ["y"], "i": ["i"], "l": ["l"],
                    "ʔ": ["ʔ"]},
        **fields)


@pytest.fixture
def tok_gated() -> G2P:
    return table_g2p(_gated_spec(word_internal_apostrophe=True,
                                         apostrophe_elision=True))


def _graphemes(tok, text):
    return [t.grapheme for t in grapheme_tokens(tok, text)]


@pytest.mark.parametrize("apostrophe", ["'", "’"])
def test_a_gated_digraph_sees_the_letter_past_an_inner_apostrophe(
        tok_gated, apostrophe):
    # ⟨qu'i⟩: the apostrophe is no segment, so a vowel follows ⟨qu⟩ and the
    # digraph stays whole, as it does in ⟨qui⟩.
    assert _graphemes(tok_gated, "qui") == ["qu", "i"]
    assert _graphemes(tok_gated, f"qu{apostrophe}i") == ["qu", "i"]


@pytest.mark.parametrize("text", ["quk", "qu", "qu'", "qu' i", "qu'k"])
def test_a_gated_digraph_still_backs_off_without_a_vowel_after_it(
        tok_gated, text):
    # No vowel letter follows, with or without an apostrophe between: the
    # letter ⟨u⟩ is read on its own, as before.
    assert _graphemes(tok_gated, text)[:2] == ["q", "u"]


@pytest.mark.parametrize("apostrophe", ["'", "’"])
def test_the_gate_reads_the_apostrophe_where_words_do_not_keep_it(apostrophe):
    # Without word_internal_apostrophe the mark ends the word, so no vowel
    # follows ⟨qu⟩ and the letter ⟨u⟩ is read on its own.
    tok = table_g2p(_gated_spec())
    assert _graphemes(tok, f"qu{apostrophe}i")[:2] == ["q", "u"]


def test_the_gate_reads_the_apostrophe_where_it_ends_no_clitic():
    # English keeps an apostrophe inside a word for contractions, not for
    # elision, so no vowel follows ⟨qu⟩ in ⟨qu'i⟩ and ⟨u⟩ is read alone.
    tok = table_g2p(_gated_spec(word_internal_apostrophe=True))
    assert _graphemes(tok, "qu'i")[:2] == ["q", "u"]


def test_the_gate_reads_an_apostrophe_that_spells_a_sound():
    # A spec that spells the glottal stop with ⟨'⟩: the mark is a segment
    # between ⟨u⟩ and ⟨i⟩, whatever word_internal_apostrophe says.
    tok = table_g2p(_gated_spec(word_internal_apostrophe=True,
                                        apostrophe_elision=True,
                                        graphemes={"'": ["ʔ"]}))
    assert _graphemes(tok, "qu'i") == ["q", "u", "'", "i"]


@pytest.mark.parametrize("code, word, expected", [
    # The spec maps ⟨'⟩ to [ʔ] and ⟨u⟩, ⟨i⟩ to vowels: the vowel before the
    # glottal stop is read, not swallowed by a digraph.
    ("mas", "iwu'ow", "iwuʔow"),
    ("mas", "nyyi'oŋ", "ɲjiʔoŋ"),
    ("nhg", "nhu'uc", "nhuʔuk"),
])
def test_a_glottal_stop_apostrophe_keeps_the_vowel_before_it(
        code, word, expected):
    assert orthography2ipa.transcribe(word, code) == expected
