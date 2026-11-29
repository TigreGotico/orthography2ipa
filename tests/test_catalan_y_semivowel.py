"""Catalan ⟨y⟩ next to a vowel, outside ⟨ny⟩, reads as the semivowel [j].

IEC, *Ortografia catalana*, § 2.9: the semivowels are in general spelled i
and u, but "en certs manlleus i en derivats de noms propis estrangers també
trobem les grafies y i w". Quadre 27 lists y for [j]: "taylorisme, Joyce;
gruyère, royalty, yakitori, Goya, York". § 2.1: in traditional surnames y
has "el valor fònic que correspondria a una i" (Aymerich, Layret, Ruyra,
Botey). Next to a vowel that i is [j].

Each word below has one ⟨y⟩ next to a vowel, so it keeps exactly one [j]
(none of them has ⟨i⟩ before a vowel or after one). The source covers
modern orthography only, so ca-x-medieval is out of scope. Refs #1823.
"""
import pytest

from orthography2ipa import transcribe

MODERN = ["ca", "ca-x-alguer", "ca-x-balear", "ca-x-nord", "ca-x-occident",
          "ca-x-valencia"]

WORDS = ["royalty", "Maya", "Puyol", "Goya", "York", "yakitori", "Joyce",
         "Layret", "Ruyra", "Botey", "Aymerich", "taylorisme", "gruyère"]

CA = {"Maya": "ˈmajə", "Goya": "ˈɡɔjə", "York": "ˈjɔrk", "Puyol": "puˈjɔl",
      "Ruyra": "ˈrujɾə", "Joyce": "ˈʒɔjsə"}


@pytest.mark.parametrize("lang", MODERN)
@pytest.mark.parametrize("word", WORDS)
def test_y_next_to_a_vowel_is_one_semivowel(lang, word):
    assert transcribe(word, lang).count("j") == 1


@pytest.mark.parametrize("word,expected", sorted(CA.items()))
def test_central_catalan_reading(word, expected):
    assert transcribe(word, "ca") == expected


@pytest.mark.parametrize("lang", MODERN + ["ca-x-medieval"])
@pytest.mark.parametrize("word", ["any", "canya", "Catalunya", "senyor"])
def test_ny_stays_a_palatal_nasal(lang, word):
    out = transcribe(word, lang)
    assert "ɲ" in out and "j" not in out, out


@pytest.mark.xfail(strict=True, reason="#1823: ⟨y⟩ between consonants has "
                   "no cited reading and is dropped")
@pytest.mark.parametrize("lang", MODERN)
def test_y_between_consonants_keeps_a_segment(lang):
    assert "bt" not in transcribe("byte", lang)


@pytest.mark.xfail(strict=True, reason="#1823: final ⟨ey⟩ is not yet a "
                   "stress-attracting ending like ⟨ei⟩")
def test_final_ey_takes_final_stress_like_ei():
    assert transcribe("Botey", "ca") == transcribe("Botei", "ca")
