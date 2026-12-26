"""Where the stress mark stands in a Dutch word. The divisions are the ones of the INT pronunciation data (2023)."""
import subprocess
import sys
from pathlib import Path

import pytest

from orthography2ipa import G2P

WORDS = [
    ("verwachten", "vəɹˈʋɑχtən"), ("terwijl", "tɛɹˈʋɛil"), ("vanwege", "vɑnˈʋeiχə"), ("opnieuw", "ɔpˈniu"),
    ("arresteren", "ɑrɛsˈteᵊrən"), ("investeren", "ɪnvɛsˈteᵊrən"), ("ontslaan", "ɔntˈslaːn"),
    ("ontsnappen", "ɔntˈsnɑpən"), ("ontwikkelen", "ɔntˈʋɪkələn"), ("opvallend", "ɔpˈfɑlənt"),
    ("terugnemen", "təˈrʏχneimən"), ("merkwaardig", "mɛɹkˈʋaːɹdəχ"), ("misschien", "mɪˈsχin"),
    # a prefix list does not reach another word
    ("ontrouw", "ɔnˈtrɑu"),
    # an onset that stays whole
    ("besmet", "bəˈsmɛt"), ("gewricht", "χəˈʋrɪχt"), ("beschrijven", "bəˈsχrɛivən"),
]


@pytest.mark.parametrize("word, ipa", WORDS)
def test_mark_stands_before_a_dutch_onset(word, ipa):
    assert G2P("nl-NL").transcribe_word(word) == ipa


@pytest.mark.parametrize("lang, word, ipa", [
    ("nl-BE", "verwacht", "vərˈwɑxt"), ("nl-BE-x-antwerp", "verbranden", "vərˈbɾɑndən"),
])
def test_varieties(lang, word, ipa):
    assert G2P(lang).transcribe_word(word) == ipa


def test_lua_places_the_same_marks(tmp_path):
    spec = tmp_path / "words.txt"
    spec.write_text("\n".join(word for word, _ in WORDS) + "\n", encoding="utf-8")
    script = Path(__file__).parent.parent / "scripts" / "ir_lua_parity.py"
    out = subprocess.run([sys.executable, "-I", str(script), "--lang", "nl-NL", "--corpus", str(spec)],
                         capture_output=True, text=True, check=True).stdout
    assert f"N identical {len(WORDS)}, mismatches 0" in out
