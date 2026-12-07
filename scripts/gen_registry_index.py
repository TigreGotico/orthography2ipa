#!/usr/bin/env python3
"""Generate ``orthography2ipa/registry_index.json``, the quality tier and clade
flag of every spec, so that ``available_codes(include_stubs=True)`` opens no spec.

Run it after a spec is added, removed or changes its ``quality`` or ``clade``::

    PYTHONPATH=$PWD python scripts/gen_registry_index.py --write
    PYTHONPATH=$PWD python scripts/gen_registry_index.py --check

``--check`` writes nothing and exits 1 when the file is stale.
"""

import argparse
import json
import sys
import warnings
from pathlib import Path

from orthography2ipa.json_loader import available_json_codes, load_json_spec

INDEX = Path(__file__).resolve().parent.parent / "orthography2ipa" / "registry_index.json"


def build() -> str:
    warnings.simplefilter("ignore")
    specs = {code: load_json_spec(code) for code in available_json_codes()}
    index = {
        "quality": {code: spec.quality.value for code, spec in specs.items()},
        "clades": [code for code, spec in specs.items() if spec.clade],
    }
    return json.dumps(index, indent=1, ensure_ascii=False) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    wanted = build()
    if args.write:
        INDEX.write_text(wanted, encoding="utf-8")
        print(f"wrote {INDEX.name}")
        return 0
    if INDEX.read_text(encoding="utf-8") == wanted:
        print("registry index up to date")
        return 0
    print(f"stale: {INDEX.name}\nRun: PYTHONPATH=$PWD python scripts/gen_registry_index.py --write")
    return 1


if __name__ == "__main__":
    sys.exit(main())
