"""Tests of the deprecated ``PhonetokTokenizer.ipa_beam`` and ``ipa_best``.

Every test here calls the deprecated methods on purpose. Deleting the two
methods deletes this file.
"""
import pytest

import orthography2ipa
from orthography2ipa import get
from orthography2ipa.phonetok import IPAPath, PhonetokTokenizer
from orthography2ipa.types import LanguageSpec


@pytest.fixture
def tok_pt() -> PhonetokTokenizer:
    return PhonetokTokenizer(orthography2ipa.get("pt-PT"))


@pytest.fixture
def tok_simple() -> PhonetokTokenizer:
    spec = LanguageSpec(
        code="test", name="Test", family="Test", script="Latin",
        graphemes={"a": ["a"], "b": ["b"], "c": ["k", "s"],
                   "ch": ["tʃ"], "h": ["h"]},
        allophones={"a": ["a"], "b": ["b", "β"], "k": ["k"], "s": ["s"],
                    "tʃ": ["tʃ"], "h": ["h"]},
    )
    return PhonetokTokenizer(spec)


class TestIPABeam:
    """Tests for ipa_beam() — the IPA expansion beam search."""

    def test_returns_ipa_paths(self, tok_pt):
        paths = tok_pt.ipa_beam("olho", beam_width=3)
        assert len(paths) >= 1
        for p in paths:
            assert isinstance(p, IPAPath)

    def test_best_path_has_score_zero(self, tok_simple):
        """The canonical path (first IPA variant each) should score 0."""
        paths = tok_simple.ipa_beam("ab", beam_width=1)
        assert len(paths) == 1
        assert paths[0].score == 0.0

    def test_ambiguous_grapheme_generates_multiple_paths(self, tok_simple):
        """'c' maps to ['k', 's'], so beam_width ≥ 2 should produce 2 paths."""
        paths = tok_simple.ipa_beam("c", beam_width=4)
        ipa_strings = [p.ipa for p in paths]
        assert "k" in ipa_strings
        assert "s" in ipa_strings

    def test_beam_width_limits_output(self, tok_pt):
        paths = tok_pt.ipa_beam("cat", beam_width=2)
        assert len(paths) <= 2

    def test_paths_sorted_by_score(self, tok_pt):
        paths = tok_pt.ipa_beam("cat", beam_width=5)
        scores = [p.score for p in paths]
        assert scores == sorted(scores)

    def test_ipa_best_matches_beam_width_1(self, tok_pt):
        """ipa_best() should equal beam_width=1 result."""
        best = tok_pt.ipa_best("casa")
        paths = tok_pt.ipa_beam("casa", beam_width=1)
        assert best == paths[0].ipa


# ─── length_norm / diversity are opt-in ────────────────────────────────

@pytest.mark.parametrize("word", ["weather", "through", "thought"])
def test_default_beam_order_unchanged_by_new_params(word):
    tok = PhonetokTokenizer(get("en-GB"))
    base = tok.ipa_beam(word, beam_width=8)
    explicit_off = tok.ipa_beam(
        word, beam_width=8, length_norm=False, diversity=0.0)
    assert [p.ipa for p in base] == [p.ipa for p in explicit_off]
    assert [p.score for p in base] == [p.score for p in explicit_off]


def test_length_norm_divides_score_by_segment_count():
    tok = PhonetokTokenizer(get("en-GB"))
    base = tok.ipa_beam("weather", beam_width=8)
    norm = tok.ipa_beam("weather", beam_width=8, length_norm=True)
    n = len(base[0].segments)  # every path shares this count
    # Same order (single word → equal lengths), scores scaled by 1/n.
    assert [p.ipa for p in norm] == [p.ipa for p in base]
    for b, m in zip(base, norm):
        assert m.score == pytest.approx(b.score / n)


def test_diversity_demotes_near_duplicates_of_top():
    tok = PhonetokTokenizer(get("en-GB"))
    base = tok.ipa_beam("weather", beam_width=8)
    div = tok.ipa_beam("weather", beam_width=8, diversity=5.0)
    # Top-1 never changes.
    assert div[0].ipa == base[0].ipa
    # A strong diversity penalty pushes a path differing from the top in
    # two positions ahead of the single-segment near-duplicates.
    def n_diff(ipa):
        segs = next(p.segments for p in base if p.ipa == ipa)
        top = base[0].segments
        return sum(1 for a, b in zip(segs, top) if a != b)
    assert n_diff(base[1].ipa) == 1          # baseline: nearest neighbour
    assert n_diff(div[1].ipa) >= 2           # diversified: more different
    # The result is a permutation of the same path set.
    assert sorted(p.ipa for p in div) == sorted(p.ipa for p in base)


def test_ipa_best_still_matches_default_beam_head():
    # Guard: the additive lattice/scoring work must not perturb ipa_best.
    tok = PhonetokTokenizer(get("en-GB"))
    for word in ["weather", "the", "cough"]:
        assert tok.ipa_best(word) == tok.ipa_beam(word, beam_width=1)[0].ipa


# ─── graphemes stays parallel to segments ──────────────────────────────

def test_graphemes_stays_parallel_to_segments_with_special_tokens():
    # IPAPath.graphemes is documented as "parallel to segments"; special
    # tokens (whitespace, punctuation, digits) must contribute their own
    # grapheme entry when include_special=True, or the two arrays drift
    # out of lock-step for any caller that zips them together (e.g.
    # assign_computed_tones).
    tok = PhonetokTokenizer(get("pt-PT"))
    path = tok.ipa_beam("ola mundo!", include_special=True)[0]
    assert len(path.graphemes) == len(path.segments)


# ─── Deleted-slot path ─────────────────────────────────────────────────

def test_rescorer_deleting_every_slot_gives_one_empty_path():
    from orthography2ipa.rescorer import LatticeRescorer

    class DeleteAll(LatticeRescorer):
        def rescore(self, slot, context):
            return []

    tok = PhonetokTokenizer(get("pt"))
    assert tok.ipa_best("casa", rescorer=DeleteAll()) == ""
    paths = tok.ipa_beam("casa", beam_width=4, rescorer=DeleteAll())
    assert paths and paths[0].ipa == ""


def test_rescorer_none_leaves_the_beam_unchanged():
    for w in ["casa", "cena", "gato"]:
        tok = PhonetokTokenizer(get("pt"))
        base = tok.ipa_beam(w, beam_width=6)
        also = tok.ipa_beam(w, beam_width=6, rescorer=None)
        assert [(p.ipa, p.score) for p in base] == \
               [(p.ipa, p.score) for p in also]


def test_single_character_beam(tok_pt):
    assert len(tok_pt.ipa_beam("a", beam_width=3)) >= 1
