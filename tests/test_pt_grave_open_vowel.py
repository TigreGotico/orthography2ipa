"""A grave ⟨è ò⟩ in pt-PT and pt-BR is an open unstressed vowel, [ɛ] and [ɔ].

AO1990 keeps the grave only on ⟨à⟩ and its contractions, so ⟨è ò⟩ are not
valid spelling. o2i accepts them because the Priberam dictionary writes its
orthoepy respellings with the grave for an open vowel that takes no stress:
exabyte «|ècsabáite|», póster «|pósstèr|», sweater «|suétèr|» (saved pages
priberam_exabyte.html, priberam_poster.html, priberam_sweater.html in the
Papers library, Portuguese/Orthography and Dictionaries). The grave does not
move the stress, so the written acute keeps it.

The older orthographic grave gets the same reading. The 1945 Acordo
(Decreto 35 228), Base XXIII, writes the grave on the subtonic syllable of
adverbs in -mente: «Escrevem-se com acento grave, na parte anterior ao
sufixo» (sòmente, benèficamente). For derivatives in z-suffixes: «Do mesmo
modo, escrevem-se com acento grave, na parte anterior à terminação, os
derivados em que entram sufixos precedidos do infixo z» (pèzudo, sòzinho).
Decreto-Lei 32/73 (Portugal) and Lei
5.765/1971, Art. 1.º (Brazil) removed it: «o acento circunflexo e o grave com
que se assinala a sílaba subtônica». The 1945 Acordo summary, point 26, calls
the grave «deste acento, normalmente indicativo de abertura vocálica», so
⟨è⟩ is [ɛ] and ⟨ò⟩ is [ɔ], not the reduced value.

Expected values follow the respelling letter by letter: ⟨è⟩ [ɛ], ⟨ò⟩ [ɔ],
stress on the acute, and the other segments as the unmarked word reads them.
"""
from __future__ import annotations

import pytest

from orthography2ipa import G2P

PT_PT = [
    ("ècsabáite", "ɛksɐˈbajtɨ"),
    ("pósstèr", "ˈpɔʃtɛɾ"),
    ("suétèr", "suˈɛtɛɾ"),
    ("cafèzinho", "kɐfɛˈziɲu"),
    ("sòzinho", "sɔˈziɲu"),
    ("sòmente", "ˌsɔˈmẽtɨ"),
    ("à", "a"),
    ("àquele", "aˈkelɨ"),
]

PT_BR = [
    ("pósstèr", "ˈpɔstɛɾ"),
    ("suétèr", "suˈɛtɛɾ"),
    ("cafèzinho", "kafɛˈzĩɲu"),
    ("sòzinho", "sɔˈzĩɲu"),
    ("sòmente", "sɔˈmẽt͡ʃi"),
    ("benèficamente", "benɛfikaˈmẽt͡ʃi"),
    ("à", "a"),
]


@pytest.mark.parametrize(("word", "ipa"), PT_PT)
def test_pt_pt_grave(word: str, ipa: str) -> None:
    assert G2P("pt-PT").transcribe_word(word) == ipa


@pytest.mark.parametrize(("word", "ipa"), PT_BR)
def test_pt_br_grave(word: str, ipa: str) -> None:
    assert G2P("pt-BR").transcribe_word(word) == ipa


def test_pt_pt_grave_vowel_is_open() -> None:
    assert "bɨnɛ" in G2P("pt-PT").transcribe_word("benèficamente")


@pytest.mark.xfail(strict=True, reason="-mente secondary stress follows the default penult of the base, not the subtonic syllable that the grave marks (benéfico)")
def test_pt_pt_grave_marks_the_subtonic_syllable() -> None:
    assert G2P("pt-PT").transcribe_word("benèficamente") == "bɨˌnɛfikɐˈmẽtɨ"
