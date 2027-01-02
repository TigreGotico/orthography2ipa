#!/usr/bin/env python3
"""Score the readings of the words of ``benchmarks/sentences/<code>.gold.tsv``.

Usage::

    PYTHONPATH=$PWD python scripts/score_sentences.py --write
    PYTHONPATH=$PWD python scripts/score_sentences.py --check
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Callable

import o2i_lexicons.version

from orthography2ipa import G2P, Pipeline, packaged_fragments, packaged_lexicon
from orthography2ipa.version import VERSION_STR

BENCHMARKS = Path(__file__).resolve().parent.parent / "benchmarks"
SENTENCES = BENCHMARKS / "sentences"
FOLDS = BENCHMARKS / "sentence_folds.json"
RESULTS = BENCHMARKS / "results_sentences.json"

# The diphthongs come first, so that each counts as one syllable.
NUCLEUS = re.compile("ɛi|ɑu|œy|[aɑeɛioɔuyʏœøəɪ]ː?")


def read_gold(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def fold(reading: str, folds: list[dict], side: str, source: str) -> str:
    """Apply in order the folds for *side* (``ours`` or ``gold``) of a row from *source*."""
    reading = unicodedata.normalize("NFC", reading).strip()
    for rule in folds:
        if rule.get("side", side) == side and rule.get("source", source) == source:
            reading = re.sub(rule["from"], rule["to"], reading)
    return reading


def variants(reading: str) -> list[str]:
    """The readings of a gold cell. A bracketed sound is one that a speaker can leave out."""
    return [text for variant in reading.split(" | ")
            for text in {re.sub(r"\((.+?)\)", r"\1", variant), re.sub(r"\(.+?\)", "", variant)}]


def stressed_syllable(reading: str) -> int | None:
    mark = reading.find("ˈ")
    return None if mark < 0 else len(NUCLEUS.findall(reading[:mark]))


def judge(ours: str, row: dict, folds: list[dict]) -> tuple[bool, bool, bool]:
    """Whether *ours* has the sounds, the stress, and both in one variant of the gold.

    One syllable has no stress to get wrong. No mark in *ours* (a weak form) or in any variant of the
    gold states no stress.
    """
    ours = fold(ours, folds, "ours", row["source"])
    golds = [fold(variant, folds, "gold", row["source"]) for variant in variants(row["reading"])]
    unmarked = "ˈ" not in ours or all(stressed_syllable(gold) is None for gold in golds)
    verdicts = []
    for gold in golds:
        sounds = ours.replace("ˈ", "") == gold.replace("ˈ", "")
        stress = (unmarked or len(NUCLEUS.findall(gold)) < 2
                  or stressed_syllable(ours) == stressed_syllable(gold))
        verdicts.append((sounds, stress))
    return (any(sounds for sounds, _ in verdicts), any(stress for _, stress in verdicts),
            any(sounds and stress for sounds, stress in verdicts))


def score(rows: list[dict], read: Callable[[str], str], read_rules: Callable[[str], str],
          folds: list[dict]) -> dict:
    """Score the ``full`` rows with the readers *read* (lexicon) and *read_rules* (none)."""
    totals = {"with_lexicon": Counter(sounds=0, stress=0, both=0),
              "without_lexicon": Counter(sounds=0, stress=0, both=0)}
    words, wrong, not_scored, unmarked = [], Counter(), Counter(), Counter()
    for row in rows:
        word = {"sentence_id": row["sentence_id"], "n": int(row["n"]),
                "spoken": row["spoken"], "match": row["match"]}
        words.append(word)
        # The letter names come from text2spoken, not from this package.
        reason = "letters" if row["note"] == "letters" else row["match"]
        if reason != "full":
            not_scored[reason] += 1
            continue
        ours = read(row["spoken"])
        sounds, stress, both = judge(ours, row, folds)
        totals["with_lexicon"].update(sounds=sounds, stress=stress, both=both)
        word.update(ours=ours, sounds=sounds, stress=stress)
        if "ˈ" not in ours and len(NUCLEUS.findall(fold(ours, folds, "ours", row["source"]))) > 1:
            unmarked[row["spoken"]] += 1
        if not both:
            wrong[row["spoken"], ours, row["reading"]] += 1
        sounds, stress, both = judge(read_rules(row["spoken"]), row, folds)
        totals["without_lexicon"].update(sounds=sounds, stress=stress, both=both)
    return {
        "scored": len(rows) - sum(not_scored.values()),
        "not_scored": dict(not_scored),
        **{name: dict(counts) for name, counts in totals.items()},
        "unmarked": dict(unmarked),
        "words": words,
        "wrong": [{"word": word, "ours": ours, "gold": gold, "count": count}
                  for (word, ours, gold), count in sorted(wrong.items(), key=lambda item: (-item[1], item[0]))],
    }


def run() -> dict:
    """The results for every gold file."""
    folds = json.loads(FOLDS.read_text(encoding="utf-8"))
    languages = {}
    for path in sorted(SENTENCES.glob("*.gold.tsv")):
        code = path.name.removesuffix(".gold.tsv")
        fragments = packaged_fragments(code)
        with_lexicon = G2P(code, pipeline=Pipeline(lexicon=packaged_lexicon(code), fragments=fragments))
        rules = G2P(code, pipeline=Pipeline(fragments=fragments))
        languages[code] = score(read_gold(path), with_lexicon.transcribe_word, rules.transcribe_word,
                                folds[code])
    return {"versions": {"orthography2ipa": VERSION_STR, "o2i-lexicons": o2i_lexicons.version.VERSION_STR},
            "languages": languages}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help=f"write {RESULTS.name}")
    mode.add_argument("--check", action="store_true", help=f"exit 1 when {RESULTS.name} differs from a fresh run")
    args = parser.parse_args()
    results = run()
    text = json.dumps(results, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    if args.write:
        RESULTS.write_text(text, encoding="utf-8")
    elif RESULTS.read_text(encoding="utf-8") != text:
        print(f"{RESULTS.name} differs from a fresh run. Run with --write.")
        return 1
    for code, result in results["languages"].items():
        print(code, {key: value for key, value in result.items() if key not in ("words", "wrong")})
    return 0


if __name__ == "__main__":
    sys.exit(main())
