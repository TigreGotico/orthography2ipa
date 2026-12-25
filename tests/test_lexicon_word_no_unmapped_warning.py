"""A word that the lexicon or forced IPA supplies has no unmapped letters."""
import warnings

import pytest

from orthography2ipa import G2P, Pipeline
from orthography2ipa.exceptions import UnmappedScriptError


def test_a_lexicon_word_raises_no_unmapped_warning():
    g2p = G2P("nl-NL", pipeline=Pipeline(lexicon={"jørgen": "jœrən"}))
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        word = g2p.transcribe_detailed("Jørgen").words[0]
    assert word.ipa == "ˈjœrən"
    assert word.unmapped == ()
    assert word.coverage == 1.0


def test_a_word_without_an_entry_still_warns():
    g2p = G2P("nl-NL", pipeline=Pipeline(lexicon={"jørgen": "jœrən"}))
    with pytest.warns(UserWarning, match="U\\+00F8"):
        word = g2p.transcribe_detailed("Bjørn").words[0]
    assert word.unmapped == ("ø",)


def test_an_elided_clitic_before_a_lexicon_host_still_reports_its_dropped_letter():
    g2p = G2P("fr-FR", pipeline=Pipeline(lexicon={"avion": "avjɔ̃"}), on_unmapped="raise")
    with pytest.raises(UnmappedScriptError):
        g2p.transcribe_detailed("dł'avion")
    g2p = G2P("fr-FR", pipeline=Pipeline(lexicon={"avion": "avjɔ̃"}), on_unmapped="ignore")
    word = g2p.transcribe_detailed("dł'avion").words[0]
    assert word.unmapped == ("ł",)
    assert word.coverage == pytest.approx(6 / 7)


def test_a_lexicon_word_has_the_same_confidence_in_both_views():
    g2p = G2P("nl-NL", pipeline=Pipeline(lexicon={"jørgen": "jœrən"}))
    word = g2p.transcribe_detailed("Jørgen").words[0]
    # A lexicon hit scores the pooled override rate: 10 of 16 words right.
    assert g2p.word_confidence("Jørgen") == word.confidence == 10 / 16
    assert g2p.confidence_breakdown("Jørgen").unmapped == ()


@pytest.mark.parametrize("mode", ["ignore", "raise"])
def test_marked_word_uses_the_original_lexicon_key_for_coverage(mode):
    pipeline = Pipeline(lexicon={"jørgen": "jœrən"}, mark=lambda word: word.replace("e", "é"))
    g2p = G2P("nl-NL", pipeline=pipeline, on_unmapped=mode)
    word = g2p.transcribe_detailed("Jørgen").words[0]
    assert word.word == "jørgén"
    assert word.ipa.replace("ˈ", "") == "jœrən"
    assert word.unmapped == ()
    assert word.coverage == word.confidence == 1.0
