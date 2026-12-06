"""A code list names languages with rules; a lookup that lands on a stub says so."""
import importlib.util
import json
import warnings
from pathlib import Path

import pytest

import orthography2ipa.registry as registry
from orthography2ipa import json_loader
from orthography2ipa.cli import _build_parser, main
from orthography2ipa.exceptions import StubSpecWarning
from orthography2ipa.registry import available_codes, get, resolve

ROOT = Path(__file__).resolve().parent.parent


def _raw_specs():
    return {f.stem: json.loads(f.read_text(encoding="utf-8"))
            for f in (ROOT / "orthography2ipa" / "data").glob("*.json")}


@pytest.fixture
def fresh_stub_warnings(monkeypatch):
    monkeypatch.setattr(registry, "_stub_warned", set())


def test_default_list_holds_only_specs_with_rules():
    raw = _raw_specs()
    ruled = sorted(c for c, d in raw.items()
                   if not d.get("clade") and d.get("quality", "research") != "stub")
    codes = available_codes()
    assert codes == ruled
    assert len(codes) == 1108
    assert "pt-PT" in codes
    assert "aao" not in codes


def test_include_stubs_adds_every_stub_and_no_clade():
    codes = available_codes(include_stubs=True)
    assert len(codes) == 7405
    assert "aao" in codes
    assert "pt-PT" in codes
    assert len(available_codes(include_clades=True, include_stubs=True)) == 7680


def test_listing_the_codes_opens_no_spec(monkeypatch):
    registry._available_codes.cache_clear()
    opened = []
    original = Path.open

    def counting_open(path, *args, **kwargs):
        opened.append(path)
        return original(path, *args, **kwargs)

    monkeypatch.setattr(Path, "open", counting_open)
    monkeypatch.setattr(registry, "get", lambda *a, **k: pytest.fail("loaded a spec"))
    assert len(available_codes(include_clades=True, include_stubs=True)) == 7680
    assert opened == []


def test_the_committed_index_equals_a_fresh_scan():
    path = ROOT / "scripts" / "gen_registry_index.py"
    spec = importlib.util.spec_from_file_location("gen_registry_index", path)
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    assert gen.INDEX.read_text(encoding="utf-8") == gen.build()


def test_an_alias_that_lands_on_a_stub_warns_once(fresh_stub_warnings):
    assert json_loader.load_json_spec("aeb-x-judeo").quality.value == "stub"
    with pytest.warns(StubSpecWarning, match=r"'ajt'.*'aeb-x-judeo'.*no cited rules"):
        assert resolve("ajt") == "aeb-x-judeo"
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        resolve("ajt")
        get("ajt")


def test_nothing_warns_for_a_spec_with_rules_or_an_exact_stub(fresh_stub_warnings):
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert resolve("pt-PT") == "pt-PT"
        assert resolve("por") == "pt-PT"
        assert get("aao").code == "aao"


def test_the_cli_counts_specs_with_rules_and_names_the_stubs(capsys):
    main(["list"])
    captured = capsys.readouterr()
    assert "aao" not in captured.out.split()
    assert "pt-PT" in captured.out.split()
    assert "1108 languages with rules; 6297 stub specs not listed" in captured.err
    main(["list", "--include-stubs"])
    assert "aao" in capsys.readouterr().out.split()
    assert ("1108 languages with cited rules, plus 6297 stub specs"
            in " ".join(_build_parser().description.split()))
