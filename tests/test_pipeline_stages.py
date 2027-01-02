"""The two stage roles of a Pipeline: ``rescore`` inside the word paths, and
``sandhi`` between the words.

Expected values are written by hand, or come from a plain engine that runs
without the field.
"""
import subprocess
import sys

import pytest

from orthography2ipa import G2P, Pipeline, SyllabifierPlugin
from orthography2ipa.phonetok import Candidate
from orthography2ipa.plugins import SandhiPlugin
from orthography2ipa.rescorer import LatticeRescorer
from orthography2ipa.types import AllophoneRule, LanguageSpec

CATALAN = "els amics, de casa"

class Promote(LatticeRescorer):
    """Make *grapheme* read as *ipa*."""

    def __init__(self, grapheme, ipa):
        self.grapheme, self.ipa = grapheme, ipa

    def rescore(self, slot, context):
        if slot.grapheme != self.grapheme:
            return slot.candidates
        best = min(c.cost for c in slot.candidates)
        return [Candidate(self.ipa, best - 1.0)] + [
            c for c in slot.candidates if c.ipa != self.ipa]


class Recording(SandhiPlugin):
    """Records what it gets. *rewrite* answers, and the default keeps the words."""

    language_codes = ["ca-x-nord"]

    def __init__(self, rewrite=list):
        self.rewrite = rewrite
        self.calls = []

    def apply(self, words, surfaces, pausal, lang):
        self.calls.append((list(words), list(surfaces), list(pausal), lang))
        return self.rewrite(words)


def plain_beam_spec(*rules):
    return LanguageSpec(code="yy-test", name="Test", family="Test", script="Latin",
                        graphemes={"a": ["a"], "c": ["s", "k"]}, allophones={},
                        allophone_rules=tuple(rules))


def test_rescore_on_the_plain_beam():
    spec = plain_beam_spec()
    engine = G2P("es-ES", spec=spec, pipeline=Pipeline(rescore=(Promote("c", "k"),)))

    assert engine.transcribe_word("ac") == "ak"
    assert G2P("es-ES", spec=spec).transcribe_word("ac") == "as"


def test_rescore_on_the_positional_beam():
    engine = G2P("es-ES", pipeline=Pipeline(rescore=(Promote("s", "ʃ"),)))

    assert engine.transcribe("las casas") == "laʃ ˈkaʃaʃ"
    assert G2P("es-ES").transcribe("las casas") == "las ˈkasas"
    assert engine.word_candidates("casa") == ["ˈkaʃa", "ˈkasa", "ˈθaʃa", "ˈθasa"]


@pytest.mark.parametrize("value", [
    Promote("c", "k"),
    [Promote("c", "k")],
])
def test_rescore_takes_one_rescorer_or_a_list(value):
    spec = plain_beam_spec()
    engine = G2P("es-ES", spec=spec, pipeline=Pipeline(rescore=value))

    assert "k" in engine.transcribe_word("ac")


def test_rescore_refuses_what_is_not_a_rescorer():
    with pytest.raises(TypeError, match="LatticeRescorer"):
        G2P("es-ES", pipeline=Pipeline(rescore=("not a rescorer",)))


def test_rescore_runs_before_the_allophone_rules():
    """The promoted /k/ reaches the rule, and the rule rewrites it to /q/."""
    rule = AllophoneRule(id="KFINAL", phonemes=("k",), surface="q", word_final=True)
    engine = G2P("es-ES", spec=plain_beam_spec(rule),
                 pipeline=Pipeline(rescore=(Promote("c", "k"),)))

    assert engine.transcribe_word("ac") == "aq"


def test_sandhi_runs_after_the_spec_rules_with_spelling_and_pauses():
    plugin = Recording()
    engine = G2P("ca-x-nord", pipeline=Pipeline(sandhi=plugin))

    ipa = engine.transcribe(CATALAN)

    assert plugin.calls == [(G2P("ca-x-nord").transcribe(CATALAN).split(),
                             ["els", "amics", "de", "casa"],
                             [False, True, False, True],
                             "ca-x-nord")]
    assert ipa == G2P("ca-x-nord").transcribe(CATALAN)


def test_sandhi_output_is_the_transcription():
    plugin = Recording(lambda words: [w.upper() for w in words])
    engine = G2P("ca-x-nord", pipeline=Pipeline(sandhi=plugin))

    assert engine.transcribe(CATALAN) == G2P("ca-x-nord").transcribe(CATALAN).upper()


def test_sandhi_runs_when_apply_sandhi_is_false():
    plugin = Recording()
    engine = G2P("ca-x-nord", apply_sandhi=False, pipeline=Pipeline(sandhi=plugin))

    engine.transcribe(CATALAN)

    expected = G2P("ca-x-nord", apply_sandhi=False).transcribe(CATALAN).split()
    assert plugin.calls[0][0] == expected
    assert expected != G2P("ca-x-nord").transcribe(CATALAN).split()


def test_word_methods_do_not_run_sandhi():
    plugin = Recording()

    G2P("ca-x-nord", pipeline=Pipeline(sandhi=plugin)).transcribe_word("casa")

    assert plugin.calls == []


def test_a_sandhi_that_returns_another_length_raises():
    engine = G2P("ca-x-nord", pipeline=Pipeline(
        sandhi=Recording(lambda words: list(words)[:-1])))

    with pytest.raises(ValueError, match="returned 3 words for 4"):
        engine.transcribe(CATALAN)


class WholeWord(SyllabifierPlugin):
    def syllabify(self, word, lang=None):
        return [word]


class KeepWords(SandhiPlugin):
    def apply(self, words, surfaces, pausal, lang):
        return list(words)


def test_a_pipeline_step_needs_no_language_codes():
    """``Pipeline.syllabifier`` and ``Pipeline.sandhi`` take a step with no claim,
    because the caller already chose the engine it runs in."""
    assert WholeWord().language_codes == []
    assert KeepWords().language_codes == []
    plain = G2P("pt-PT").transcribe("o mar")
    stepped = G2P("pt-PT", pipeline=Pipeline(syllabifier=WholeWord(), sandhi=KeepWords()))
    assert stepped.transcribe("o mar") == plain


SILENT = """
import orthography2ipa
from orthography2ipa import G2P, Pipeline, SandhiPlugin, SyllabifierPlugin


class WholeWord(SyllabifierPlugin):
    def syllabify(self, word, lang=None):
        return [word]


class KeepWords(SandhiPlugin):
    def apply(self, words, surfaces, pausal, lang):
        return list(words)


print(G2P("pt-PT").transcribe("o mar"))
print(G2P("pt-PT", pipeline=Pipeline(sandhi=KeepWords())).transcribe("o mar"))
print(G2P("pt-PT", pipeline=Pipeline(syllabifier=WholeWord())).transcribe("o mar"))
"""


def test_a_pipeline_stays_silent_under_warnings_as_errors():
    run = subprocess.run([sys.executable, "-W", "error", "-c", SILENT],
                         capture_output=True, text=True)
    assert run.returncode == 0, run.stderr
    assert run.stderr == ""
    lines = run.stdout.splitlines()
    assert len(lines) == 3 and lines[0] and len(set(lines)) == 1, lines
