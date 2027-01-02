#!/usr/bin/env python3
"""Write the readings of a fixed word and sentence set, or compare two such files.

    PYTHONPATH=$PWD python scripts/snapshot_readings.py write before.tsv
    PYTHONPATH=$PWD python scripts/snapshot_readings.py compare before.tsv after.tsv

A change that must not alter a reading gives 0 differences. ``compare`` exits 1
on any difference and on an empty file. The set is ``benchmarks/snapshot/`` and ``benchmarks/sentences/``.
"""
from __future__ import annotations

import argparse
import csv
import sys
import time
from pathlib import Path
from typing import Dict, Iterator, List, Optional, Tuple

from orthography2ipa import G2P, Pipeline, packaged_fragments, packaged_lexicon, packaged_lexicon_sources

BENCHMARKS = Path(__file__).resolve().parent.parent / "benchmarks"
Key = Tuple[str, str, str]


def engine(code: str) -> G2P:
    """The engine of *code* with its packaged lexicon and fragments, when it has them."""
    pipeline = Pipeline()
    if code in packaged_lexicon_sources():
        pipeline = Pipeline(lexicon=packaged_lexicon(code), fragments=packaged_fragments(code))
    return G2P(code, on_unmapped="ignore", pipeline=pipeline)


def inputs(code: str) -> Tuple[List[str], List[str]]:
    """The words and the sentences of *code*."""
    words = (BENCHMARKS / "snapshot" / f"{code}.txt").read_text(encoding="utf-8").splitlines()
    path = BENCHMARKS / "sentences" / f"{code}.tsv"
    if not path.exists():
        return words, []
    with path.open(encoding="utf-8", newline="") as file:
        return words, [row["text"] for row in csv.DictReader(file, delimiter="\t", quoting=csv.QUOTE_NONE)]


def readings(code: str) -> Iterator[Tuple[Key, str]]:
    g2p = engine(code)
    words, sentences = inputs(code)
    for word in words:
        yield (code, "word", word), g2p.transcribe_word(word)
    for sentence in sentences:
        yield (code, "sentence", sentence), g2p.transcribe(sentence)


def write(path: Path, codes: List[str]) -> None:
    with path.open("w", encoding="utf-8") as file:
        for code in codes:
            start, count = time.perf_counter(), 0
            for count, (key, reading) in enumerate(readings(code), 1):
                file.write("\t".join((*key, reading)) + "\n")
            print(f"{code}: {count} lines in {time.perf_counter() - start:.1f} s")


def read(path: Path) -> Dict[Key, str]:
    rows = (line.split("\t") for line in path.read_text(encoding="utf-8").split("\n") if line)
    found = {(code, kind, text): reading for code, kind, text, reading in rows}
    if not found:
        raise SystemExit(f"{path} holds no readings")
    return found


def compare(old: Path, new: Path) -> int:
    """Print each difference and return their number."""
    before, after = read(old), read(new)
    different = [key for key in {**before, **after} if before.get(key) != after.get(key)]
    for key in different:
        print("\t".join((*key, before.get(key, "(absent)"), after.get(key, "(absent)"))))
    print(f"{len(before)} lines in, {len(after)} lines out, {len(different)} different")
    return len(different)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    writer = commands.add_parser("write", help="write the readings of this checkout")
    writer.add_argument("file", type=Path)
    writer.add_argument("--lang", action="append", help="only this code (repeatable)")
    comparer = commands.add_parser("compare", help="compare two files of readings")
    comparer.add_argument("old", type=Path)
    comparer.add_argument("new", type=Path)
    args = parser.parse_args(argv)
    if args.command == "compare":
        return int(compare(args.old, args.new) > 0)
    write(args.file, args.lang or sorted(path.stem for path in (BENCHMARKS / "snapshot").glob("*.txt")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
