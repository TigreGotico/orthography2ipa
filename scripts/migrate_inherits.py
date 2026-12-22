#!/usr/bin/env python3
"""Move ``inherits`` from an old ``x-clade-*`` tag to the linguatag node that replaced it.

linguatag keeps a rename row for each merged clade (``linguatag.renamed_tags``). A child moves to
the node only when the compiled IR and the family path of every spec that depends on the child stay
byte for byte the same (the ``source`` block, which holds the commit, is left out). A child that
would change one keeps its old parent.

    python scripts/migrate_inherits.py --check   # fail when a child could still move
    python scripts/migrate_inherits.py --write   # move every child that can move

A target that has no spec file (``gem-x-west``, ``alv``) never receives a child: the loader needs the file.

A node that inherits from its own old clade tag moves to ``linguatag.parent(node)`` under the same
gate. The field goes away when the node has no parent, and the node stays when the parent is an
x-clade tag or has no spec file.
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
# A node whose own old tag no longer renames to it: linguatag maps x-clade-atla1278 to ``alv``, not ``nic``.
OWN_TAG = {"nic": "x-clade-atla1278"}
INHERITS = re.compile(r'("inherits"\s*:\s*")([^"]+)(")')


def aliases():
    """Old clade tag to the node tag that has a spec file."""
    return {old: new for old, new in linguatag.renamed_tags().items()
            if old.startswith("x-clade-") and (DATA / f"{new}.json").exists()}


def parent_of(code):
    match = INHERITS.search((DATA / f"{code}.json").read_text(encoding="utf-8"))
    return match.group(2) if match else None


def ir_digest(code):
    """Per top-level key sha256 of the IR of *code* plus its family path, or the error text."""
    import orthography2ipa
    from orthography2ipa.ir.compiler import build_ir
    try:
        ir = build_ir(code)
    except Exception as err:  # a spec that cannot compile is a result too
        return {"error": f"{type(err).__name__}: {err}"}
    ir.pop("source")
    ir["family_path"] = list(orthography2ipa.get(code).family_path)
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
    """Set ``inherits`` of *code* to *new*, or drop the field when *new* is None."""
    path = DATA / f"{code}.json"
    text = path.read_text(encoding="utf-8")
    if new is None:
        text = re.sub(r'^[ \t]*"inherits"\s*:\s*"' + re.escape(old) + r'",?[ \t]*\n', "", text, count=1, flags=re.M)
    else:
        text = INHERITS.sub(lambda m: m.group(1) + new + m.group(3) if m.group(2) == old else m.group(0),
                            text, count=1)
    path.write_text(text, encoding="utf-8")


def node_moves(parents, target):
    """{node: (old tag, new parent or None)} for each node that inherits from its own old clade tag.

    The new parent is ``linguatag.parent(node)``. A parent that is an x-clade tag or has no spec
    file keeps the node where it is.
    """
    out = {}
    for code, old in parents.items():
        if target.get(old) == code or (old and OWN_TAG.get(code) == old):
            new = linguatag.parent(code)
            if new is None or (DATA / f"{new}.json").exists() and not new.startswith("x-clade-"):
                out[code] = (old, new)
    return out


def plan():
    """Return (all specs in scope {code: old}, {code: (old, new)} that move, {kept code: reason})."""
    target = aliases()
    parents = {path.stem: parent_of(path.stem) for path in DATA.glob("*.json")}
    in_scope = {code: parent for code, parent in parents.items()
                if parent in target or (parent and OWN_TAG.get(code) == parent)}
    nodes = node_moves(parents, target)
    kept = {code: "node keeps its parent: " + str(linguatag.parent(code))
            for code in in_scope if (target.get(in_scope[code]) == code or code in OWN_TAG) and code not in nodes}
    moved = {code: (old, nodes[code][1] if code in nodes else target[old])
             for code, old in in_scope.items() if code not in kept}
    mapped = {code: new for code, (old, new) in moved.items()}
    looped = [code for code in moved if code in _chain(code, {**parents, **mapped})]
    for code in looped:
        kept[code] = "cycle: the node inherits from the child"
        del moved[code]
    if not moved:
        return in_scope, moved, kept
    watched = descendants(moved, parents)
    before = measure(watched)
    while moved:
        snapshot = {code: (DATA / f"{code}.json").read_text(encoding="utf-8") for code in moved}
        for code, (old, new) in moved.items():
            rewrite(code, old, new)
        after = measure(watched)
        broken = {c for c in watched if after[c] != before[c]}
        for code, text in snapshot.items():
            (DATA / f"{code}.json").write_text(text, encoding="utf-8")
        if not broken:
            break
        # a child is kept when it differs itself or when a spec below it differs
        for code in broken:
            for child in [code, *_chain(code, parents)]:
                if child in moved:
                    kept[child] = "first differing field: " + first_difference(before[code], after[code])
                    del moved[child]
    return in_scope, moved, kept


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
    print(f"children in: {len(originals)}  rewritten: {len(moved)}  kept: {len(kept)}")
    for code, field in sorted(kept.items()):
        print(f"kept {code}  parent {originals[code]}  {field}")
    if args.write:
        for code, (old, new) in moved.items():
            rewrite(code, old, new)
        return 0
    return 1 if moved else 0


if __name__ == "__main__":
    sys.exit(main())
