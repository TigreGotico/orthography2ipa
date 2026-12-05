"""Write orthography2ipa/ir/unidata.json, the Unicode table the IR compiler reads.

Run it with the Python whose ``unicodedata`` has the pinned version:

    python3.11 -I scripts/build_unidata.py --write | --check

The table holds the general category of every codepoint as runs of equal
category. A codepoint of category ``Cn`` is not assigned in the pinned version.
"""
import argparse
import json
import sys
import unicodedata
from pathlib import Path

PINNED = "14.0.0"
OUT = Path(__file__).resolve().parents[1] / "orthography2ipa" / "ir" / "unidata.json"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Write the pinned Unicode category table of the IR compiler.")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="write the table")
    mode.add_argument("--check", action="store_true",
                      help="exit 1 when the table differs, write nothing")
    args = ap.parse_args(argv)
    if unicodedata.unidata_version != PINNED:
        sys.exit(f"this Python has Unicode {unicodedata.unidata_version}, the table pins {PINNED}")
    runs = []
    for cp in range(0x110000):
        cat = unicodedata.category(chr(cp))
        if not runs or runs[-1][1] != cat:
            runs.append([cp, cat])
    text = json.dumps({"version": PINNED, "category": runs}, separators=(",", ":")) + "\n"
    if args.check:
        if OUT.read_text(encoding="utf-8") != text:
            print(f"stale: {OUT}")
            return 1
        return 0
    OUT.write_text(text, encoding="utf-8")
    print(f"{OUT}: {len(runs)} runs over 0x110000 codepoints")
    return 0


if __name__ == "__main__":
    sys.exit(main())
