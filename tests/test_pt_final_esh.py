"""Word-final <esh> in pt-PT and pt-BR.

A maintainer ruling (native pt-PT speaker): final <esh> is not native
Portuguese and reads as a stressed open e plus [ʃ] in both lects. pt-BR adds
the epenthetic [i] after the final consonant of a loanword (Vanin 2009: 83).
"""
import pytest

from orthography2ipa import G2P

PT = G2P("pt-PT")
BR = G2P("pt-BR")


@pytest.mark.parametrize("word,ipa", [
    ("Bangladesh", "bɐ̃ɡlɐˈdɛʃ"),
    ("Marrakesh", "mɐʁɐˈkɛʃ"),
    ("finesh", "fiˈnɛʃ"),
])
def test_pt_pt_final_esh(word, ipa):
    assert PT.transcribe_word(word) == ipa


@pytest.mark.parametrize("word,ipa", [
    ("Bangladesh", "bɐ̃ɡlaˈdɛʃi"),
    ("Marrakesh", "maʁaˈkɛʃi"),
    ("finesh", "fiˈnɛʃi"),
])
def test_pt_br_final_esh(word, ipa):
    assert BR.transcribe_word(word) == ipa


@pytest.mark.parametrize("word,pt,br", [
    ("flash", "ˈflaʃ", "ˈflaʃ"),
    ("show", "ˈʃɔw", "ˈʃow"),
    ("deves", "ˈdɛvɨʃ", "ˈdɛvis"),
    ("mês", "ˈmeʃ", "ˈmes"),
    ("chest", "ˈʃɛʃt", "ˈʃest"),
    ("Bangla", "ˈbɐ̃ɡlɐ", "ˈbɐ̃ɡlɐ"),
    ("Bangladeshi", "bɐ̃ɡlɐdɨˈʃi", "bɐ̃ɡladeˈʃi"),
])
def test_words_outside_the_final_esh_rule(word, pt, br):
    assert PT.transcribe_word(word) == pt
    assert BR.transcribe_word(word) == br
