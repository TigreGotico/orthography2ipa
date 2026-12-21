"""A word that the lexicon or forced IPA supplies has no unmapped letters."""
import warnings

import pytest

from orthography2ipa import G2P, Pipeline


@pytest.mark.xfail(strict=True, reason="TigreGotico/orthography2ipa#3348")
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
