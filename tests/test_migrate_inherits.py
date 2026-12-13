import importlib.util
import json
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "migrate_inherits.py"
spec = importlib.util.spec_from_file_location("migrate_inherits", SCRIPT)
migrate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(migrate)

TEXT = '{\n  "code": "xx",\n  "name": "X",\n  "inherits": "x-clade-abcd1234",\n  "script": "Latin"\n}\n'


def _write(tmp_path, monkeypatch):
    monkeypatch.setattr(migrate, "DATA", tmp_path)
    (tmp_path / "xx.json").write_text(TEXT, encoding="utf-8")


def test_rewrite_sets_the_new_parent(tmp_path, monkeypatch):
    _write(tmp_path, monkeypatch)
    migrate.rewrite("xx", "x-clade-abcd1234", "ine")
    assert json.loads((tmp_path / "xx.json").read_text())["inherits"] == "ine"


def test_rewrite_drops_the_field_for_a_top_level_node(tmp_path, monkeypatch):
    _write(tmp_path, monkeypatch)
    migrate.rewrite("xx", "x-clade-abcd1234", None)
    assert (tmp_path / "xx.json").read_text() == TEXT.replace('  "inherits": "x-clade-abcd1234",\n', "")


def test_node_moves_use_the_linguatag_parent(tmp_path, monkeypatch):
    monkeypatch.setattr(migrate, "DATA", tmp_path)
    for code in ("ine", "gem", "sla", "afa"):
        (tmp_path / f"{code}.json").write_text("{}", encoding="utf-8")
    target = {"x-clade-germ1287": "gem", "x-clade-slav1255": "sla", "x-clade-afro1255": "afa", "x-clade-ine": "ine"}
    parents = {"gem": "x-clade-germ1287", "sla": "x-clade-slav1255", "afa": "x-clade-afro1255",
               "ine": "x-clade-ine"}
    assert migrate.node_moves(parents, target) == {
        "gem": ("x-clade-germ1287", "ine"), "afa": ("x-clade-afro1255", None), "ine": ("x-clade-ine", None)}
