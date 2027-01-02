"""The caches of an engine have a bound, and a full cache changes no reading."""

from orthography2ipa import G2P
from orthography2ipa.ir import interpreter

WORDS = "de kat zit op een mooie stoel bij het raam en kijkt naar buiten naar vogels".split()
CACHES = ("_tokens", "_segments", "_words", "_bounds_cache", "_hiatus_cache", "_syll_cache")


def test_a_full_cache_starts_again_and_gives_the_same_readings(monkeypatch):
    expected = [(G2P("nl-NL").transcribe_word(word), G2P("nl-NL").ipa_lattice(word)) for word in WORDS]
    monkeypatch.setattr(interpreter, "_CACHE_SIZE", 3)
    engine = G2P("nl-NL")
    shared = engine._interpreter
    for name in CACHES:
        getattr(shared, name).clear()
    for _ in range(2):
        assert [(engine.transcribe_word(word), engine.ipa_lattice(word)) for word in WORDS] == expected
    sizes = {name: len(getattr(shared, name)) for name in CACHES} | {"lattice": len(engine._lattice_cache)}
    assert max(sizes.values()) <= 3, sizes
    assert sizes["lattice"] and sizes["_tokens"] and sizes["_words"]
