"""Netherlandic Dutch drops the [n] of ⟨-en-⟩ inside a word and keeps it at the end of a word."""
import pytest

from orthography2ipa import G2P


# ANS §1.5.2.7: open-baar [opəba:r], openlijk [opələk]. INT: eigenlijk ˈɛi.ɣə.lək, levensgevaarlijk ˈleː.vəs.xə.vaːr.lək.
@pytest.mark.parametrize("word, part", [
    ("openbaar", "oupəbaː"),
    ("openlijk", "oupələk"),
    ("eigenlijk", "ɛiχələk"),
    ("ziekenhuis", "zikəɦœys"),
    ("binnenplaats", "bɪnəplaːts"),
    ("tegengaan", "teiχəχaːn"),
    ("wetenschap", "ʋeitəsχɑp"),
    ("levensgevaarlijk", "leivəsχəvaːɹlək"),
])
def test_the_n_of_a_linking_en_is_silent(word, part):
    assert part in G2P("nl-NL").transcribe_word(word).replace("ˈ", "")


@pytest.mark.parametrize("word, part", [
    ("lopen", "loupən"),
    ("lopende", "loupəndə"),
    ("levens", "leivəns"),
    ("binnenste", "bɪnənstə"),
    ("vijfentwintig", "ɛntʋɪntəχ"),
    ("geschenken", "sχɛŋkən"),
    ("heengaan", "ɦeiŋχaːn"),
    ("mengras", "mɛŋχrɑs"),
    ("dankzij", "dɑŋksɛi"),
    ("honkbal", "ɦɔŋɡbɑl"),
    ("agenda", "əndaː"),
    ("vijfenveertig", "ənveᵊɹtəχ"),
])
def test_the_n_stays(word, part):
    assert part in G2P("nl-NL").transcribe_word(word).replace("ˈ", "")


# ANS §1.1.2.1.6: Belgian Dutch pronounces the [n] more often.
def test_belgian_dutch_keeps_the_n():
    assert "zikənɦœys" in G2P("nl-BE").transcribe_word("ziekenhuis")
