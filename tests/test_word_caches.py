"""The caches of an engine have a bound, and a full cache changes no reading."""

import re
from pathlib import Path

import pytest

from orthography2ipa import G2P
from orthography2ipa.ir import interpreter

WORDS = {
    "nl-NL": "de kat zit op een mooie stoel bij het raam en kijkt naar buiten naar vogels".split(),
    "pt-PT": "a rainha ainda vai cair na raiz do moinho e a saída do país é ruim".split(),
}
CACHES = ("_tokens", "_segments", "_words", "_bounds_cache", "_hiatus_cache", "_syll_cache")


@pytest.mark.parametrize("code", WORDS)
def test_a_full_cache_starts_again_and_gives_the_same_readings(code, monkeypatch):
    words = WORDS[code]
    expected = [(G2P(code).transcribe_word(word), G2P(code).ipa_lattice(word)) for word in words]
    monkeypatch.setattr(interpreter, "_CACHE_SIZE", 1)
    engine = G2P(code)
    shared = engine._interpreter
    for name in CACHES:
        getattr(shared, name).clear()
    for _ in range(2):
        assert [(engine.transcribe_word(word), engine.ipa_lattice(word)) for word in words] == expected
    sizes = {name: len(getattr(shared, name)) for name in CACHES} | {"lattice": len(engine._lattice_cache)}
    assert max(sizes.values()) <= 1, sizes
    assert sizes["lattice"] and sizes["_tokens"] and sizes["_words"]
    assert bool(sizes["_hiatus_cache"]) == (code == "pt-PT")


def test_lua_has_the_same_bound():
    lua = Path(interpreter.__file__).with_name("interpreter.lua").read_text(encoding="utf-8")
    assert int(re.search(r"^local CACHE_SIZE = (\d+)$", lua, re.M).group(1)) == interpreter._CACHE_SIZE
    assert not re.findall(r"self\._(?:bounds|hiatus|syll)_cache\[\w+\] = ", lua)


def test_python_stores_in_a_word_cache_only_through_remember():
    source = Path(interpreter.__file__).read_text(encoding="utf-8")
    assert not re.findall(rf"self\.(?:{'|'.join(CACHES)})\[[^\]]+\] = ", source)
    assert {name for name in CACHES if f"remember(self.{name}, " in source} == set(CACHES)
