"""The Mirandese specs read each row of their own portuguese_tts gold file.

The ``ipa`` column of ``orthography2ipa/data/gold/portuguese_tts/<spec>.tsv``
is the verified engine reading (scripts/portuguese_tts_gold.py), and
scriptconv copies rows of these files into its own tests. A spec change that
moves one of these readings must update the row, or this test fails.

The engine reads the spec with no lexicon, as scriptconv does when no packaged
lexicon exists for the code.
"""
import csv
from pathlib import Path

import pytest

import orthography2ipa

GOLD = Path(__file__).resolve().parent.parent / "orthography2ipa" / "data" / "gold" / "portuguese_tts"
SPECS = ("mwl", "mwl-x-sendim", "mwl-x-ifanes")

# Interrogative cumo is tonic: Leite de Vasconcellos (1900, vol. I, p. 231)
# calls cumo "quasi sempre proclitica" but names the interrogations («cumo?»)
# as the cases where it is not. The spec lists cumo in cliticless_words, and
# the engine has no sentence-type context, so it reads [kumu] in a question.
KNOWN_MISSES = {
    row: "interrogative cumo is tonic; the engine reads it as a proclitic"
    for row in ("mwl-013", "mwl-x-sendim-013", "mwl-x-ifanes-013")
}
# The sentence writes muôlino. The dictionary form is molino (Ferreira &
# Cardona Ferreira 2004, Dicionário de Mirandês-Português: "molino s.m.
# Moinho destinado a moer cereais", edition 0.1). The spec reads a written ⟨ô⟩
# as the stressed vowel (stress.marked_vowels), so the engine stresses muô-.
# The sentence can change only together with the pinned llm-corrected gold of
# the board.
KNOWN_MISSES["mwl-x-sendim-017"] = "the sentence spells molino as muôlino, and ô marks the stress"


def _rows():
    for spec in SPECS:
        with open(GOLD / f"{spec}.tsv", encoding="utf-8") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                marks = ()
                if row["id"] in KNOWN_MISSES:
                    marks = pytest.mark.xfail(strict=True, reason=KNOWN_MISSES[row["id"]])
                yield pytest.param(spec, row["sentence"], row["ipa"], id=row["id"], marks=marks)


@pytest.fixture(scope="module")
def engines():
    return {spec: orthography2ipa.G2P(spec, pipeline=orthography2ipa.Pipeline(lexicon={})) for spec in SPECS}


@pytest.mark.parametrize("spec, sentence, gold", list(_rows()))
def test_the_spec_reads_its_gold_row(engines, spec, sentence, gold):
    assert engines[spec].transcribe(sentence) == gold
