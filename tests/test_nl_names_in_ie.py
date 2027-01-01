"""Dutch names in ⟨-ië⟩ and the nouns in ⟨-iër⟩ have the stress on the third syllable from the end."""
import pytest

from orthography2ipa import G2P


# Taalportaal, High-vowel-plus-homorganic-glide restriction: [ɑu.ˈstra.li.jə], [ɑr.ɤən.ˈti.ni.jə], [bra.ˈzi.li.jə], [ˈbɔs.ni.jə], [ɪn.do.ˈne.zi.jə].
@pytest.mark.parametrize("word, reading", [
    ("australië", "ɑuˈstraːliə"),
    ("argentinië", "ɑɹχɛnˈtiniə"),
    ("brazilië", "braːˈziliə"),
    ("bosnië", "ˈbɔsniə"),
    ("indonesië", "ɪndouˈneiziə"),
    ("australiër", "ɑuˈstraːliəɹ"),
    ("australiërs", "ɑuˈstraːliəɹs"),
])
def test_reading(word, reading):
    assert G2P("nl-NL").transcribe_word(word) == reading
