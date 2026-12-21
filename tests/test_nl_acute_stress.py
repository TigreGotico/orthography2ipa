"""Dutch acute stress marks keep the vowel and mark the stressed syllable."""
import warnings

import pytest

from orthography2ipa import G2P, get
from orthography2ipa.stress import detect_stress


@pytest.mark.xfail(strict=True, reason="TigreGotico/orthography2ipa#3343")
@pytest.mark.parametrize("accented,plain", [
    ("dát", "dat"),
    ("nóg", "nog"),
    ("vóór", "voor"),
    ("máát", "maat"),
    ("móói", "mooi"),
    ("góéd", "goed"),
    ("váder", "vader"),
    ("zómer", "zomer"),
])
def test_an_acute_stress_mark_keeps_the_base_reading(accented, plain):
    g2p = G2P("nl-NL")
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        assert g2p.transcribe(accented) == g2p.transcribe(plain)
    assert not [w for w in caught if "UnmappedGraphemeWarning" in str(w.message)]


@pytest.mark.xfail(strict=True, reason="TigreGotico/orthography2ipa#3343")
def test_an_acute_stress_mark_selects_the_stressed_syllable():
    stress = get("nl-NL").stress
    assert detect_stress("voorkómen", stress, lang="nl-NL") == 1
    assert detect_stress("vóórkomen", stress, lang="nl-NL") == 0
