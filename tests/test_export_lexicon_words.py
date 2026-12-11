"""The export writes the lexicon of an engine as the IR ``words`` table, so H4 is no host hook."""
import json

import pytest
from gguf import GGUFReader

from orthography2ipa import G2P, Pipeline
from orthography2ipa.export_to_loom import HostHooksError, export_engine, export_to_loom, host_hooks
from orthography2ipa.ir import layout
from orthography2ipa.lexicon import packaged_lexicon
from tests.lua_host import field, phonemize
from tests.test_export_host_hooks import DropSchwa

SYNTHETIC = {"jogos": "ˈxyz", "casa": "ˈkazɐ", "livro": "lˈivɾu"}
PLAIN_WORDS = ("amigo gato cidade escola rio mar noite pessoa tempo cidadão "
               "vida coração mulher homem terra fogo água ar céu").split()


def _export(engine, tmp_path):
    out = tmp_path / "x.gguf"
    export_engine(engine, out)
    return GGUFReader(str(out))


def _lua(reader, text, tmp_path):
    ipa, unmapped = phonemize(reader, text, 0, tmp_path)
    assert unmapped == ""
    return ipa


def test_a_lexicon_is_no_host_hook():
    engine = G2P("pt-PT", pipeline=Pipeline(lexicon=SYNTHETIC))
    assert host_hooks(engine) == []


def test_the_words_table_holds_the_entries(tmp_path):
    reader = _export(G2P("pt-PT", pipeline=Pipeline(lexicon=SYNTHETIC)), tmp_path)
    ir = layout.decode(json.loads(field(reader, "loom.phonemizer.data.pt-PT")))
    assert ir["word"]["words"] == sorted([k, v] for k, v in SYNTHETIC.items())


def test_lua_gives_the_python_output_for_the_synthetic_lexicon(tmp_path):
    engine = G2P("pt-PT", pipeline=Pipeline(lexicon=SYNTHETIC))
    reader = _export(engine, tmp_path)
    text = "Os jogos da casa e o livro"
    assert _lua(reader, text, tmp_path) == engine.transcribe(text)
    assert "ˈxyz" in engine.transcribe(text) and engine.transcribe(text) != G2P("pt-PT").transcribe(text)


def test_lua_gives_the_python_output_for_a_packaged_table(tmp_path):
    table = packaged_lexicon("pt-PT")
    engine = G2P("pt-PT", pipeline=Pipeline(lexicon=table))
    reader = _export(engine, tmp_path)
    listed = sorted(table)[:100]
    unlisted = [w for w in sorted(packaged_lexicon("pt-BR")) if w not in table][:200]
    assert len(unlisted) == 200
    for words in (listed, unlisted, listed[::2] + unlisted[:50]):
        text = " ".join(words)
        assert _lua(reader, text, tmp_path) == engine.transcribe(text)


def test_the_lexicon_ranks_before_a_fragment_word(tmp_path):
    fragment = {"ir_version": 1, "words": {"casa": "ˈfrag", "gato": "ˈgatu"}}
    engine = G2P("pt-PT", pipeline=Pipeline(lexicon={"casa": "ˈlex"}, fragments=(fragment,)))
    reader = _export(engine, tmp_path)
    assert _lua(reader, "casa gato", tmp_path) == engine.transcribe("casa gato")
    assert engine.transcribe("casa gato").split()[0] == "ˈlex"


def test_an_engine_without_a_lexicon_exports_the_same_file(tmp_path):
    export_to_loom(["kab"], tmp_path / "a.gguf", engines=[G2P("kab", pipeline=Pipeline(lexicon={}))])
    export_to_loom(["kab"], tmp_path / "b.gguf")
    assert (tmp_path / "a.gguf").read_bytes() == (tmp_path / "b.gguf").read_bytes()


def test_another_hook_still_stops_the_export(tmp_path):
    engine = G2P("ar", pipeline=Pipeline(lexicon={"a": "b"}, rescore=(DropSchwa(),)))
    with pytest.raises(HostHooksError) as err:
        export_to_loom(["ar"], tmp_path / "ar.gguf", engines=[engine])
    assert "H5 rescore: DropSchwa" in str(err.value) and "H4" not in str(err.value)


def test_a_key_that_is_not_lowercase_is_refused(tmp_path):
    with pytest.raises(ValueError, match="lowercase NFC"):
        export_engine(G2P("pt-PT", pipeline=Pipeline(lexicon={"Casa": "ˈkazɐ"})), tmp_path / "x.gguf")


def test_two_engines_of_one_language_need_one_lexicon(tmp_path):
    engines = [G2P("pt-PT", pipeline=Pipeline(lexicon={"a": "b"})), G2P("pt-PT", pipeline=Pipeline(lexicon={"a": "c"}))]
    with pytest.raises(ValueError, match="different lexicons"):
        export_to_loom(["pt-PT"], tmp_path / "x.gguf", engines=engines)
