"""The steps a caller passes run only for the engine that gets them."""
from orthography2ipa import Pipeline
from orthography2ipa.g2p import G2P
from orthography2ipa.plugins import SandhiPlugin


def _diacritize(text):
    """Stands in for text2tashkeel: puts the vowels back before anything reads."""
    return {"كتب": "كَتَبَ"}.get(text, text)


class _NunAssimilation(SandhiPlugin):
    """Stands in for arbtok's cross-word layer: min + rabbihim -> mir rabbihim."""

    def apply(self, words, surfaces, pausal, lang):
        out = list(words)
        for i, ipa in enumerate(out[:-1]):
            if ipa.endswith("n") and out[i + 1][:1] == "r":
                out[i] = ipa[:-1] + "r"
        return out

    @property
    def language_codes(self):
        return ["ar"]


def test_an_engine_with_no_step_reads_the_text_as_written():
    assert G2P("ar").transcribe("كتب") == "ˈktb"   # undiacritized: no vowels to read


def test_the_caller_can_pass_a_diacritizer():
    engine = G2P("ar", pipeline=Pipeline(expand=_diacritize))
    assert engine.transcribe("كتب") == "ˈkataba"


def test_a_downstream_engine_composes_several_stages():
    engine = G2P("ar", pipeline=Pipeline(expand=_diacritize, sandhi=_NunAssimilation()))
    assert engine.transcribe("كتب") == "ˈkataba"


# ─── the pause has to be HANDED to the plugin ───────────────────────────

class _PausalDropsTheEnding(SandhiPlugin):
    """A word at a pause loses its case ending. It cannot find the pause itself."""

    seen: list = []

    def apply(self, words, surfaces, pausal, lang):
        type(self).seen = list(pausal)
        return [
            w[:-2] if at_pause and w.endswith("un") else w
            for w, at_pause in zip(words, pausal)
        ]

    @property
    def language_codes(self):
        return ["ar"]


def test_a_sandhi_plugin_is_told_where_the_pause_is():
    """Punctuation is stripped during word splitting, so by the time a plugin sees
    the words the pause is GONE from the input — and a pause is exactly what
    removes a case ending. It has to be handed over, not inferred.

    Found by the first real consumer: arbtok's cross-word layer silently did
    nothing, because it could not tell that the utterance had ended.
    """
    engine = G2P("ar", pipeline=Pipeline(sandhi=_PausalDropsTheEnding()))
    out = engine.transcribe("قَلَمٌ")

    assert _PausalDropsTheEnding.seen == [True]     # the last word IS at a pause
    assert out.endswith("qalam")                    # …so the ending goes
