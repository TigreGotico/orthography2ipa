"""A loom bundle carries no host hook, so the export refuses an engine that has one."""
import pytest
from gguf import GGUFReader

from orthography2ipa import G2P, Pipeline
from orthography2ipa.rescorer import LatticeRescorer
from orthography2ipa.export_to_loom import HostHooksError, export_to_loom, host_hooks
from tests.lua_host import field


class DropSchwa(LatticeRescorer):
    def rescore(self, slot, context):
        return slot.candidates


def upper(text):
    return text.upper()


def test_the_message_names_the_hook_number_and_the_rescorer(tmp_path):
    engine = G2P("ar", pipeline=Pipeline(rescore=(DropSchwa(),)))
    with pytest.raises(HostHooksError) as err:
        export_to_loom(["ar"], tmp_path / "ar.gguf", engines=[engine])
    assert "ar H5 rescore: DropSchwa" in str(err.value)
    assert not (tmp_path / "ar.gguf").exists()


def test_every_hook_is_listed_with_its_number():
    engine = G2P("ar", pipeline=Pipeline(expand=upper, mark=upper, rescore=(DropSchwa(),),
                                         lexicon={"a": "b"}))
    assert host_hooks(engine) == ["H1 expand: upper", "H2 mark: upper", "H4 lexicon: 1 entries",
                                  "H5 rescore: DropSchwa"]


def test_a_plain_engine_exports_the_same_file(tmp_path):
    with_engine, without = tmp_path / "a.gguf", tmp_path / "b.gguf"
    meta = export_to_loom(["kab"], with_engine, engines=[G2P("kab")])
    export_to_loom(["kab"], without)
    assert with_engine.read_bytes() == without.read_bytes()
    assert meta["dropped_host_hooks"] == []
    assert "loom.phonemizer.dropped_host_hooks" not in GGUFReader(str(with_engine)).fields


def test_allow_host_hooks_records_the_dropped_hook(tmp_path):
    engine = G2P("ar", pipeline=Pipeline(rescore=(DropSchwa(),)))
    out = tmp_path / "ar.gguf"
    meta = export_to_loom(["ar"], out, engines=[engine], allow_host_hooks=True)
    assert meta["dropped_host_hooks"] == ["ar H5 rescore: DropSchwa"]
    assert field(GGUFReader(str(out)), "loom.phonemizer.dropped_host_hooks") == ["ar H5 rescore: DropSchwa"]
