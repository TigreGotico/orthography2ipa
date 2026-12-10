"""Count the Infopédia height of a stressed ⟨e o⟩ by word ending.

The notes of the stressed-height rules of ``pt-PT.json`` state how many
Infopédia headwords have the close vowel in each ending. This script makes
those numbers from the unified pronunciation lexicon
(``portuguese_pronunciation_lexicon.jsonl`` of the dataset
``TigreGotico/portuguese-unified-pronunciation-lexicon`` at the revision that
the source entry ``unified_lexicon_infopedia`` pins).

A word counts for an ending when:

- its rows have the region ``pt-PT`` and an Infopédia URL;
- in lower case it has only the letters a-z and à-ü, and no accent mark;
- it ends in the letters of the ending, with no plural ⟨s⟩;
- the letter before the ending is not a vowel letter, but for ⟨qu gu⟩; a word
  that is only the ending counts; a hiatus ending also needs a letter before
  it that is not ⟨q⟩ or ⟨g⟩;
- the first vowel after the first stress mark has one height in all its rows.

Run::

    python scripts/count_pt_stressed_mid_vowels.py LEXICON.jsonl
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import unicodedata

NASAL = ("eno", "ona", "oma", "ema", "ena", "ono", "omo", "emo", "one", "ene")
HIATUS = ("oa", "oo")
ACCENT = re.compile("[áéíóúâêôãõà]")
WORD = re.compile("[a-zà-ü]+")
VOWEL = re.compile("[aɐeɛiɨoɔuãẽĩõũ]")
HEIGHTS = {"e": {"e": "close", "ɛ": "open"}, "o": {"o": "close", "ɔ": "open"}}


def stressed_vowel(ipa: str) -> str | None:
    mark = ipa.find("ˈ")
    hit = VOWEL.search(ipa, mark) if mark >= 0 else None
    return hit.group(0) if hit else None


def read(path: str) -> dict[str, set[str]]:
    rows: dict[str, set[str]] = collections.defaultdict(set)
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            row = json.loads(line)
            if row["region"] != "pt-PT" or not row["infopedia_url"]:
                continue
            word = unicodedata.normalize("NFC", row["word"]).lower()
            if WORD.fullmatch(word) and not ACCENT.search(word):
                rows[word].add(unicodedata.normalize("NFC", row["ipa_narrow"]))
    return rows


def in_context(word: str, ending: str) -> bool:
    if not word.endswith(ending):
        return False
    before = word[: -len(ending)]
    if ending in HIATUS:
        return bool(before) and before[-1] not in "aeiouqg"
    return not before or before[-1] not in "aeiou" or before.endswith(("qu", "gu"))


def count(rows: dict[str, set[str]], ending: str) -> tuple[int, int]:
    heights = HEIGHTS[ending[0]]
    close = total = 0
    for word, readings in rows.items():
        if not in_context(word, ending):
            continue
        seen = {heights.get(stressed_vowel(ipa)) for ipa in readings} - {None}
        if len(seen) == 1:
            total += 1
            close += seen == {"close"}
    return close, total


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("lexicon", help="path of portuguese_pronunciation_lexicon.jsonl")
    rows = read(parser.parse_args().lexicon)
    print(f"words read: {len(rows)}")
    for ending in NASAL + HIATUS:
        close, total = count(rows, ending)
        print(f"-{ending}: {close} of {total} close")


if __name__ == "__main__":
    main()
