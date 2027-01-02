"""Packaged lexicons: discoverable when installed, used only when the caller reads one.

A package such as ``o2i-lexicons`` declares one entry point per language code
in the ``orthography2ipa.lexicons`` group. Installing it changes no output; the
caller gives ``packaged_lexicon(code)`` to an engine. The tests replace
``importlib.metadata.entry_points`` with test doubles, so they need no such
package installed.
"""
from __future__ import annotations

import ast
import logging
from pathlib import Path

import pytest

import orthography2ipa
from orthography2ipa import lexicon as lexmod

GROUP = "orthography2ipa.lexicons"
REPO = Path(__file__).resolve().parent.parent


class _Dist:
    def __init__(self, name):
        self.name = name


class _EntryPoint:
    """An ``importlib.metadata.EntryPoint`` double that counts its loads."""

    def __init__(self, name, provider, dist="fake-lexicons"):
        self.name = name
        self.value = f"{dist}:{name}"
        self.group = GROUP
        self.dist = _Dist(dist)
        self.provider = provider
        self.loads = 0

    def load(self):
        self.loads += 1
        return self.provider


@pytest.fixture
def providers(monkeypatch):
    """Install the given entry points as the only ``orthography2ipa.lexicons``."""
    calls = []
    installed = []

    def fake_entry_points(group=None):
        calls.append(group)
        return list(installed) if group == GROUP else []

    # raising=False keeps the fixture usable on a lexicon module that never
    # reads entry points, so a missing feature fails on behaviour.
    monkeypatch.setattr(lexmod, "entry_points", fake_entry_points, raising=False)
    monkeypatch.setattr(lexmod, "_PACKAGED", {})
    return installed, calls


def tsv(tmp_path, name, body):
    path = tmp_path / name
    path.write_text(body, encoding="utf-8")
    return path


# English ⟨lough⟩ is /lɒk/, which the en-GB rules do not give from the spelling;
# ⟨boatswain⟩ is /ˈbəʊsən/. A word row of en-GB would hide the lexicon. Each fixture lexicon holds these, so a hit is visible.
LOUGH = "lɒk"
BOATSWAIN = "ˈbəʊsən"
WORDS = ["lough", "boatswain", "nation", "the", "choir"]


@pytest.fixture
def installed_en(providers, tmp_path):
    """An installed en-GB provider."""
    installed, calls = providers
    path = tsv(tmp_path, "en-GB.tsv", f"boatswain\t{BOATSWAIN}\nlough\t{LOUGH}\n")
    ep = _EntryPoint("en-GB", lambda code: path)
    installed.append(ep)
    return ep, calls, path


def packaged(code):
    return orthography2ipa.G2P(code, pipeline=orthography2ipa.Pipeline(
        lexicon=orthography2ipa.packaged_lexicon(code)))


def rules_only(words, code="en-GB"):
    engine = orthography2ipa.G2P(code, pipeline=orthography2ipa.Pipeline(lexicon={}))
    return [engine.transcribe_word(w) for w in words]


# ─── installed, not read: nothing changes ───────────────────────────────────

def test_installed_provider_changes_no_output(installed_en):
    ep, calls, _ = installed_en
    got = [orthography2ipa.G2P("en-GB").transcribe_word(w) for w in WORDS]
    assert calls == []            # transcription never reads the entry points
    assert ep.loads == 0
    assert got == rules_only(WORDS)
    assert got[0] != "ˈ" + LOUGH


def test_installed_provider_is_discoverable(installed_en):
    ep, calls, path = installed_en
    assert lexmod.packaged_lexicon_sources() == {"en-GB": path}
    assert calls == [GROUP]


# ─── read by the caller ─────────────────────────────────────────────────────

def test_packaged_lexicon_is_used(installed_en):
    assert orthography2ipa.packaged_lexicon("en-GB") == {"boatswain": BOATSWAIN, "lough": LOUGH}
    assert packaged("en-GB").transcribe_word("lough") == "ˈ" + LOUGH
    assert packaged("en").transcribe_word("lough") == "ˈ" + LOUGH


def test_read_by_alias(installed_en):
    engine = orthography2ipa.G2P("en-GB", pipeline=orthography2ipa.Pipeline(
        lexicon=orthography2ipa.packaged_lexicon("en")))
    assert engine.transcribe_word("boatswain") == BOATSWAIN


def test_a_code_with_no_provider_raises(installed_en):
    with pytest.raises(LookupError, match="pt-PT"):
        orthography2ipa.packaged_lexicon("pt-PT")


def test_provider_loads_only_for_its_own_language(installed_en):
    ep, calls, _ = installed_en
    with pytest.raises(LookupError):
        orthography2ipa.packaged_lexicon("pt-PT")
    assert ep.loads == 0
    orthography2ipa.packaged_lexicon("en-GB")
    assert ep.loads == 1
    orthography2ipa.packaged_lexicon("en-GB")
    assert calls == [GROUP]       # discovered once


def test_provider_is_called_with_its_entry_point_name(providers, tmp_path):
    installed, _ = providers
    asked = []
    path = tsv(tmp_path, "en-GB.tsv", f"lough\t{LOUGH}\n")
    installed.append(_EntryPoint("en-GB", lambda code: asked.append(code) or path))
    orthography2ipa.packaged_lexicon("en-GB")
    assert asked == ["en-GB"]


def test_packaged_beats_the_word_rows_except_for_a_cliticless_word(providers, tmp_path):
    installed, _ = providers
    assert orthography2ipa.get("en-GB").word_exceptions["the"] == "ðə"
    assert "drawer" in orthography2ipa.get("en-GB").word_exceptions
    rows = tsv(tmp_path, "packaged.tsv", f"boatswain\t{BOATSWAIN}\ndrawer\tˈtɛst\nthe\tθiː\n")
    installed.append(_EntryPoint("en-GB", lambda code: rows))
    engine = packaged("en-GB")
    assert engine.transcribe_word("boatswain") == BOATSWAIN
    assert engine.transcribe_word("drawer") == "ˈtɛst"
    assert engine.transcribe_word("the") == "ðə"


# ─── providers that cannot be used ──────────────────────────────────────────

def test_provider_for_an_unregistered_code_is_skipped(providers, tmp_path, caplog):
    installed, _ = providers
    path = tsv(tmp_path, "x.tsv", f"lough\t{LOUGH}\n")
    installed.append(_EntryPoint("en-GB-x-nowhere", lambda code: path))
    with caplog.at_level(logging.WARNING, logger=lexmod.__name__):
        assert lexmod.packaged_lexicon_sources() == {}
    assert "names no registered spec" in caplog.text
    with pytest.raises(LookupError):
        orthography2ipa.packaged_lexicon("en-GB")


def test_failing_provider_is_left_out(providers, caplog):
    installed, _ = providers

    def broken(code):
        raise RuntimeError("data missing")

    installed.append(_EntryPoint("en-GB", broken))
    with caplog.at_level(logging.WARNING, logger=lexmod.__name__):
        assert lexmod.packaged_lexicon_sources() == {}
    assert "data missing" in caplog.text


def test_provider_returning_a_missing_file_is_ignored(providers, tmp_path, caplog):
    installed, _ = providers
    installed.append(_EntryPoint("en-GB", lambda code: tmp_path / "gone.tsv"))
    with caplog.at_level(logging.WARNING, logger=lexmod.__name__):
        assert lexmod.packaged_lexicon_sources() == {}
    assert "not a file" in caplog.text


def test_exact_code_provider_wins_over_an_alias(providers, tmp_path, caplog):
    installed, _ = providers
    alias = tsv(tmp_path, "en.tsv", "boatswain\tboʊsən\n")
    exact = tsv(tmp_path, "en-GB.tsv", f"boatswain\t{BOATSWAIN}\n")
    installed.append(_EntryPoint("en", lambda code: alias, dist="a-lexicons"))
    installed.append(_EntryPoint("en-GB", lambda code: exact, dist="z-lexicons"))
    with caplog.at_level(logging.WARNING, logger=lexmod.__name__):
        assert orthography2ipa.packaged_lexicon("en-GB") == {"boatswain": BOATSWAIN}
    assert "both serve 'en-GB'" in caplog.text


# ─── the board stays rules-only ─────────────────────────────────────────────

def test_the_benchmark_never_reads_packaged_lexicons():
    """The board is scored without packaged lexicons, whatever is installed,
    because the harness never makes the call that reads one."""
    tree = ast.parse((REPO / "scripts" / "benchmark.py").read_text(encoding="utf-8"))
    names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    names |= {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
    names |= {a.name for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)
              for a in n.names}
    assert "packaged_lexicon" not in names
