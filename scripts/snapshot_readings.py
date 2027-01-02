#!/usr/bin/env python3
"""Write the readings of a fixed word and sentence set, or compare two such files.

    PYTHONPATH=$PWD python scripts/snapshot_readings.py write before.tsv
    PYTHONPATH=$PWD python scripts/snapshot_readings.py compare before.tsv after.tsv

``compare`` exits 1 on any difference, and refuses two files that do not hold the
same set. The set is ``benchmarks/snapshot/`` and ``benchmarks/sentences/``.
"""
from __future__ import annotations

import argparse
import csv
import os
import sys
import time
from importlib.metadata import version
from pathlib import Path
from typing import Dict, Iterator, List, Optional, Tuple

import orthography2ipa
from orthography2ipa import G2P, Pipeline, packaged_fragments, packaged_lexicon, packaged_lexicon_sources
from orthography2ipa.ir.cache import PRECOMPILED

ROOT = Path(__file__).resolve().parent.parent
BENCHMARKS = ROOT / "benchmarks"
WITH_LEXICON = {"nl-NL", "pt-PT", "pt-BR", "it-IT", "en-GB", "en-US"}
Key = Tuple[str, str, str]


def check_checkout() -> None:
    """Refuse to measure another copy of the engine, or without the lexicons."""
    package = Path(orthography2ipa.__file__).resolve().parent
    if package != ROOT / "orthography2ipa":
        raise SystemExit(f"this would measure {package}: set PYTHONPATH={ROOT}")
    if any(PRECOMPILED.glob("*.xz")):
        raise SystemExit(f"{PRECOMPILED} holds compiled specs, which hide a compiler change: empty it")
    missing = WITH_LEXICON - packaged_lexicon_sources().keys()
    if missing:
        raise SystemExit(f"no installed lexicon for {', '.join(sorted(missing))}: install o2i-lexicons")


def inputs(code: str) -> Tuple[List[str], List[str]]:
    """The words and the sentences of *code*."""
    words = (BENCHMARKS / "snapshot" / f"{code}.txt").read_text(encoding="utf-8").splitlines()
    path = BENCHMARKS / "sentences" / f"{code}.tsv"
    if not path.exists():
        return words, []
    with path.open(encoding="utf-8", newline="") as file:
        return words, [row["text"] for row in csv.DictReader(file, delimiter="\t", quoting=csv.QUOTE_NONE)]


def readings(code: str) -> Iterator[Tuple[Key, str]]:
    pipeline = Pipeline()
    if code in packaged_lexicon_sources():
        pipeline = Pipeline(lexicon=packaged_lexicon(code), fragments=packaged_fragments(code))
    g2p = G2P(code, on_unmapped="ignore", pipeline=pipeline)
    words, sentences = inputs(code)
    for word in words:
        yield (code, "word", word), g2p.transcribe_word(word)
    for sentence in sentences:
        yield (code, "sentence", sentence), g2p.transcribe(sentence)


def write(path: Path, codes: List[str]) -> None:
    """Write the readings of *codes*. The file appears only when it is complete."""
    check_checkout()
    os.environ["O2I_IR_CACHE"] = "off"  # a cached spec hides a compiler change that its key misses
    expected = sum(len(words) + len(sentences) for words, sentences in map(inputs, codes))
    partial = path.with_name(path.name + ".partial")
    with partial.open("w", encoding="utf-8") as file:
        file.write(f"#\t{' '.join(codes)}\t{expected}\to2i-lexicons {version('o2i-lexicons')}\n")
        for code in codes:
            start, count = time.perf_counter(), 0
            for count, (key, reading) in enumerate(readings(code), 1):
                file.write("\t".join((*key, reading)) + "\n")
            print(f"{code}: {count} lines in {time.perf_counter() - start:.1f} s")
    partial.replace(path)


def read(path: Path) -> Tuple[List[str], Dict[Key, str]]:
    """The header of *path* (codes, line count, lexicon version) and its readings."""
    first, *lines = path.read_text(encoding="utf-8").split("\n")[:-1] or [""]
    header = first.split("\t")
    if header[0] != "#" or len(header) != 4:
        raise SystemExit(f"{path} is not a file that `write` made")
    found = {}
    for number, line in enumerate(lines, 2):
        fields = line.split("\t")
        if len(fields) != 4:
            raise SystemExit(f"{path}:{number}: {len(fields)} fields, not 4")
        found[fields[0], fields[1], fields[2]] = fields[3]
    if not len(found) == len(lines) == int(header[2]):
        raise SystemExit(f"{path} holds {len(found)} readings in {len(lines)} lines, not {header[2]}")
    return header[1:], found


def compare(old: Path, new: Path) -> int:
    """Print each difference and return their number."""
    (old_codes, _, old_lexicons), before = read(old)
    (new_codes, _, new_lexicons), after = read(new)
    if old_codes != new_codes:
        raise SystemExit(f"the files hold different languages: {old_codes} and {new_codes}")
    different = [key for key in {**before, **after} if before.get(key) != after.get(key)]
    for key in different:
        print("\t".join((*key, before.get(key, "(absent)"), after.get(key, "(absent)"))))
    print(f"languages: {old_codes}")
    print(f"lexicons: {old_lexicons} before, {new_lexicons} after")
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
