#!/usr/bin/env python3
"""Move ``inherits`` from an old ``x-clade-*`` tag to the linguatag node that replaced it.

linguatag keeps a rename row for each merged clade (``linguatag.renamed_tags``). A child moves to
the node only when the compiled IR of every spec that depends on the child stays byte for byte the
same (the ``source`` block, which holds the commit, is left out). A child that would change an IR
keeps its old parent.

    python scripts/migrate_inherits.py --check   # fail when a child could still move
    python scripts/migrate_inherits.py --write   # move every child that can move

A target that has no spec file (``gem-x-west``) never receives a child: the loader needs the file.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

import linguatag

DATA = Path(__file__).resolve().parent.parent / "orthography2ipa" / "data"
INHERITS = re.compile(r'("inherits"\s*:\s*")([^"]+)(")')


def aliases():
    """Old clade tag to the node tag that has a spec file."""
    return {old: new for old, new in linguatag.renamed_tags().items()
            if old.startswith("x-clade-") and (DATA / f"{new}.json").exists()}


def parent_of(code):
    match = INHERITS.search((DATA / f"{code}.json").read_text(encoding="utf-8"))
    return match.group(2) if match else None


def ir_digest(code):
    """Per top-level key sha256 of the IR of *code*, or the error text."""
    from orthography2ipa.ir.compiler import build_ir
    try:
        ir = build_ir(code)
    except Exception as err:  # a spec that cannot compile is a result too
        return {"error": f"{type(err).__name__}: {err}"}
    ir.pop("source")
    return {key: hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
            for key, value in ir.items()}


def measure(codes):
    """The digests of *codes* in a fresh interpreter, so that no spec cache survives an edit."""
    out = subprocess.run([sys.executable, __file__, "--worker"], input=json.dumps(codes), text=True,
                         capture_output=True, check=True, cwd=DATA.parent.parent).stdout
    return json.loads(out)


def descendants(children, parents):
    """Every spec whose ``inherits`` chain reaches one of *children*."""
    watched = set(children)
    grew = True
    while grew:
        grew = False
        for code, parent in parents.items():
            if parent in watched and code not in watched:
                watched.add(code)
                grew = True
    return sorted(watched)


def first_difference(before, after):
    if "error" in before or "error" in after:
        return "error"
    return next(key for key in before if before[key] != after.get(key))


def rewrite(code, old, new):
    path = DATA / f"{code}.json"
    text = path.read_text(encoding="utf-8")
    path.write_text(INHERITS.sub(lambda m: m.group(1) + new + m.group(3) if m.group(2) == old else m.group(0),
                                 text, count=1), encoding="utf-8")


def plan():
    """Return (children, children that move, {kept child: reason}) for the tree as it is."""
    target = aliases()
    parents = {path.stem: parent_of(path.stem) for path in DATA.glob("*.json")}
    children = {code: parent for code, parent in parents.items() if parent in target}
    moved = dict(children)
    kept = {}
    originals = dict(children)
    # a node that inherits from its own child would close a cycle
    while True:
        mapped = {code: target[old] if code in moved else parents[code] for code, old in children.items()}
        looped = [code for code in moved if code in _chain(code, {**parents, **mapped})]
        if not looped:
            break
        for code in looped:
            kept[code] = "cycle: the node inherits from the child"
            del moved[code]
    if not moved:
        return originals, moved, kept
    watched = descendants(moved, parents)
    before = measure(watched)
    while moved:
        for code, old in moved.items():
            rewrite(code, old, target[old])
        after = measure(watched)
        broken = {c for c in watched if after[c] != before[c]}
        for code, old in moved.items():
            rewrite(code, target[old], old)
        if not broken:
            break
        # a child is kept when it differs itself or when a spec below it differs
        for code in broken:
            for child in [code, *_chain(code, parents)]:
                if child in moved:
                    kept[child] = "first differing field: " + first_difference(before[code], after[code])
                    del moved[child]
    return originals, moved, kept


def _chain(code, parents):
    """The ``inherits`` ancestors of *code*, nearest first."""
    out = []
    while parents.get(code) and parents[code] not in out:
        code = parents[code]
        out.append(code)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="fail when a child could still move")
    mode.add_argument("--write", action="store_true", help="move every child that can move")
    mode.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.worker:
        codes = json.load(sys.stdin)
        with Pool(2) as pool:
            json.dump(dict(zip(codes, pool.map(ir_digest, codes, chunksize=50))), sys.stdout)
        return 0
    originals, moved, kept = plan()
    target = aliases()
    print(f"children in: {len(originals)}  rewritten: {len(moved)}  kept: {len(kept)}")
    for code, field in sorted(kept.items()):
        print(f"kept {code}  parent {originals[code]}  {field}")
    if args.write:
        for code, old in moved.items():
            rewrite(code, old, target[old])
        return 0
    return 1 if moved else 0


if __name__ == "__main__":
    sys.exit(main())
