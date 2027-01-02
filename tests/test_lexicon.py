"""The lexicon overlay is supplied by the caller, never bundled.

A word lexicon is a corpus, not a description of a language, so the library
ships none. The caller loads one from a local file, a URL, or a Hugging Face id
and gives it to one engine, and an engine with no lexicon takes the rules.
"""
from __future__ import annotations

import pytest

import orthography2ipa
from orthography2ipa import G2P, Pipeline, load_lexicon
from orthography2ipa.lexicon import resolve_lexicon_source


@pytest.fixture
def tsv(tmp_path):
    p = tmp_path / "en-GB.tsv"
    p.write_text("nation\tˈneɪʃn̩\ncat\tkæt\n", encoding="utf-8")
    return p


def _with(path):
    return G2P("en-GB", pipeline=Pipeline(lexicon=load_lexicon(path)))


class TestNothingIsBundled:
    def test_an_engine_with_no_lexicon_uses_rules_only(self):
        assert orthography2ipa.transcribe("nation", "en-GB") == "ˈneɪʃən"

    def test_no_lexicon_files_in_the_package(self):
        from pathlib import Path
        data = Path(orthography2ipa.__file__).parent / "data"
        assert not (data / "lexicons").exists()


class TestLocalFile:
    def test_load_a_path(self, tsv):
        assert load_lexicon(str(tsv))["cat"] == "kæt"

    def test_lexicon_overrides_the_rules(self, tsv):
        assert _with(tsv).transcribe("nation") == "ˈneɪʃn̩"

    def test_missing_file_is_an_error(self):
        with pytest.raises(FileNotFoundError):
            load_lexicon("/no/such/lexicon.tsv")


class TestRemoteSources:
    def test_hf_id_must_name_a_file(self):
        with pytest.raises(ValueError, match="hf://"):
            resolve_lexicon_source("hf://Owner/repo")
