"""The host sandhi (H7) runs after the spec's ``sandhi_rules`` (S11), as IR
spec §3.1 orders them. Catalan assimilates a word-final /n/ to the place of a
following velar: «tant que» is [taŋ kə]."""
from orthography2ipa import G2P, Pipeline, SandhiPlugin


class SandhiSpy(SandhiPlugin):
    def __init__(self):
        self.seen = []

    def apply(self, words, surfaces, pausal, lang):
        self.seen = list(words)
        return list(words)


def test_the_host_sandhi_reads_the_output_of_the_sandhi_rules():
    spy = SandhiSpy()
    G2P("ca", pipeline=Pipeline(sandhi=spy)).transcribe("tant que")
    assert spy.seen[0] == "ˈtaŋ"
    assert G2P("ca").transcribe("tant") == "ˈtan"
