"""``packaged_fragments`` gives the engine the word data of an installed package.

The tests replace the entry points of the environment with fakes, so an installed
provider has no effect on them.
"""
import hashlib
import json

import pytest

from orthography2ipa import G2P, Pipeline, packaged_fragments, spec_revision, transcription_revision
from orthography2ipa import lexicon as lexmod

GROUP = "orthography2ipa.fragments"
#: The stress of the first syllable, which the spelling of "gatore" does not show.
FRAGMENT = {"ir_version": 1, "langs": ["it-IT", "it-IT-x-roma"], "stress": {"stress_words": {"gatore": 3}}}


class _EntryPoint:
    dist = None

    def __init__(self, group, name, path):
        self.group, self.name, self.path = group, name, path
        self.value = f"fake:{name}"

    def load(self):
        return lambda name: self.path


@pytest.fixture
def install(monkeypatch, tmp_path):
    points = []
    monkeypatch.setattr(lexmod, "entry_points", lambda group: [p for p in points if p.group == group])
    monkeypatch.setattr(lexmod, "_PACKAGED", {})

    def add(*codes):
        path = tmp_path / "fragment.json"
        path.write_text(json.dumps(FRAGMENT), encoding="utf-8")
        points.extend(_EntryPoint(GROUP, code, path) for code in codes)
        lexmod._PACKAGED.clear()
        return path
    return add


def test_the_fragment_of_a_code_changes_the_engine_that_takes_it(install):
    install("it-IT", "it-IT-x-roma")
    for code in ("it-IT", "it-IT-x-roma"):
        fragments = packaged_fragments(code)
        assert fragments == (FRAGMENT,)
        assert G2P(code, pipeline=Pipeline(fragments=fragments)).transcribe_word("gatore").startswith("ˈɡa")
        assert not G2P(code).transcribe_word("gatore").startswith("ˈɡa")


def test_an_alias_resolves(install):
    install("it-IT")
    assert packaged_fragments("it") == (FRAGMENT,)


def test_an_absent_fragment_is_an_error(install):
    install("it-IT")
    with pytest.raises(LookupError, match="fragment for 'nl-NL'.*it-IT"):
        packaged_fragments("nl-NL")


def test_the_transcription_revision_covers_the_fragment(install):
    without = transcription_revision("it-IT")
    assert without == "sha256:" + hashlib.sha256((spec_revision("it-IT") + "\nnone").encode()).hexdigest()
    path = install("it-IT")
    text = spec_revision("it-IT") + "\nnone\nsha256:" + hashlib.sha256(path.read_bytes()).hexdigest()
    assert transcription_revision("it-IT") == "sha256:" + hashlib.sha256(text.encode()).hexdigest()
