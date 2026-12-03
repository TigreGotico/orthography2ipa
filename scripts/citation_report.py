"""Citation status of every rule of every non-stub spec.

A rule is an entry of ``allophone_rules`` or ``sandhi_rules``. Its status is
the explicit ``citation_status`` field, or else derived from its notes:

* ``unsourced``: the notes contain UNSOURCED;
* ``cited``: the notes name a source of the spec and give a locator;
* ``inferred``: the notes name a source and give no locator;
* ``unsourced``: the notes name no source.

Run: python scripts/citation_report.py --check | --write
"""
import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, Iterable, List

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "orthography2ipa" / "data"
OUT = ROOT / "docs" / "evaluation" / "generated" / "citation_status.json"

STATES = ("cited", "inferred", "unsourced")
RULE_KEYS = ("allophone_rules", "sandhi_rules")
LOCATOR = re.compile(r"(?:\bpp?\.|§|\bpages?\b|\bsections?\b|\btables?\b|\bch\.|\bchapters?\b)\s*\d", re.I)
AUTHOR_YEAR = re.compile(r"\b[A-Z][\w'-]+(?: et al\.?)?,? \(?(?:1[5-9]|20)\d\d[a-z]?\b")


def source_names(spec: dict) -> List[str]:
    """Ids and author surnames of the spec's sources."""
    names = []
    for src in spec.get("sources") or ():
        names.append(src["id"])
        surname = re.split(r"[,(]", src["author"])[0].strip()
        if surname:
            names.append(surname)
    return names


def rule_status(rule: dict, names: Iterable[str]) -> str:
    if rule.get("citation_status"):
        return rule["citation_status"]
    notes = rule.get("notes") or ""
    if "UNSOURCED" in notes:
        return "unsourced"
    if not (any(n in notes for n in names) or AUTHOR_YEAR.search(notes)):
        return "unsourced"
    return "cited" if LOCATOR.search(notes) else "inferred"


def compute() -> Dict[str, object]:
    per_spec: Dict[str, Dict[str, int]] = {}
    for path in sorted(DATA_DIR.glob("*.json")):
        spec = json.loads(path.read_text(encoding="utf-8"))
        if spec.get("quality", "research") == "stub":
            continue
        names = source_names(spec)
        counts = dict.fromkeys(STATES, 0)
        for key in RULE_KEYS:
            for rule in spec.get(key) or ():
                counts[rule_status(rule, names)] += 1
        if sum(counts.values()):
            per_spec[path.stem] = counts
    totals = {s: sum(c[s] for c in per_spec.values()) for s in STATES}
    return {"totals": totals, "specs": per_spec}


def render(report: Dict[str, object]) -> str:
    return json.dumps(report, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="write the report file")
    mode.add_argument("--check", action="store_true", help="fail when the committed file differs")
    args = ap.parse_args(argv)
    report = compute()
    specs = report["specs"]
    print(f"specs with rules: {len(specs)}; rules: {sum(report['totals'].values())}; totals: {report['totals']}")
    text = render(report)
    if args.write:
        OUT.write_text(text, encoding="utf-8")
        print(f"wrote {OUT.relative_to(ROOT)}")
        return 0
    if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
        print(f"{OUT.relative_to(ROOT)} is stale: run scripts/citation_report.py --write", file=sys.stderr)
        return 1
    print("citation status is up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
