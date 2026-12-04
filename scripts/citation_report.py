"""Citation status of every rule of every non-stub spec.

A rule is an entry of ``allophone_rules`` or ``sandhi_rules``. An
allophone rule with an inherited id and no ``phonemes`` only switches the
inherited rule off, as the engine reads it, so it is not a rule of the spec
and is not counted. An override with phonemes is a rule of the spec. The
inherited specs are those of ``inherits`` and of every ``*_base`` reference. Its status is
the explicit ``citation_status`` field, or else derived from its notes. The
first line that matches decides:

* ``cited``: the rule sets ``source_id`` and ``locator`` and no status;
* ``unsourced``: the notes contain UNSOURCED, or name no source;
* a note that says it has no citation (``NO_SUPPORT``) gives ``inferred`` when
  it also names a source and a locator, and ``unsourced`` otherwise;
* ``cited``: the notes name a source of the spec and give a locator;
* ``inferred``: the notes name a source and give no locator.

``partial`` (a source reports the change, not its exact value or scope) is
explicit only and is never derived.

``--write`` refuses to raise the unsourced, inferred or partial count of a spec
unless ``--allow-increase`` is given.

Run: python scripts/citation_report.py --check | --write [--allow-increase] | --totals
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Dict

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "orthography2ipa" / "data"
OUT = ROOT / "docs" / "evaluation" / "generated" / "citation_status.json"

STATES = ("cited", "inferred", "partial", "unsourced")
RULE_KEYS = ("allophone_rules", "sandhi_rules")
LOCATOR = re.compile(
    r"§\s*[\dIVXL]"
    r"|(?:\bpp?\.|\bpages?\b|\bsections?\b|\btables?\b|\bch\.|\bchapters?\b)\s*\d"
    r"|\b(?:1[5-9]|20)\d\d[a-z]?:\s*\d"
    r"|\b\d+\([\d-]+\):\s*\d"
    r"|\b(?:fn|footnote)\.?\s*\d"
    r"|(?-i:\bBase\s+[IVXL\d]+\b)",
    re.I,
)
NO_SUPPORT = re.compile(
    r"\bno citation\b|\bno source (?:in |for |read|describes|attests|reports|states)|\bnot obtainable\b"
    r"|\bnone is obtainable\b|\bcould not be (?:retrieved|obtained|found)\b"
    r"|\bnot asserted\b",
    re.I,
)
NOT_A_SOURCE_NAME = {"Portugal", "Brasil", "Brazil"}
AUTHOR_YEAR = re.compile(r"\b[A-Z][\w'-]+(?: et al\.?)?,? \(?(?:1[5-9]|20)\d\d[a-z]?\b")


def source_names(spec: dict) -> re.Pattern:
    """A pattern for the ids, titles and authors of the spec's sources."""
    words = set()
    for src in spec.get("sources") or ():
        words.add(src["id"])
        words.add(src["id"].split("_")[0])
        title = re.split(r"[:,(]", src["title"])[0].strip()
        if len(title) >= 12 and " " in title:
            words.add(title)
        words.add(re.split(r"[,(]", src["author"])[0].strip())
    words = {w for w in words if len(w) >= 4 and w not in NOT_A_SOURCE_NAME}
    if not words:
        return re.compile(r"(?!)")
    return re.compile(r"(?<!\w)(?:" + "|".join(re.escape(w) for w in sorted(words)) + r")(?!\w)", re.I)


def rule_status(rule: dict, names: re.Pattern) -> str:
    if rule.get("citation_status"):
        return rule["citation_status"]
    if rule.get("source_id") and rule.get("locator"):
        return "cited"
    notes = rule.get("notes") or ""
    if "UNSOURCED" in notes:
        return "unsourced"
    if not (names.search(notes) or AUTHOR_YEAR.search(notes)):
        return "unsourced"
    located = bool(LOCATOR.search(notes))
    if NO_SUPPORT.search(notes):
        return "inferred" if located else "unsourced"
    return "cited" if located else "inferred"


def inherited_rule_ids(code: str, specs: Dict[str, dict]) -> set:
    """Ids of the rules of every spec that *code* inherits from, by ``inherits`` or ``*_base``."""
    ids, seen, queue = set(), {code}, [code]
    while queue:
        spec = specs[queue.pop()]
        refs = [spec.get("inherits")] + [v for k, v in spec.items() if k.endswith("_base") and isinstance(v, str)]
        for ref in refs:
            if ref in specs and ref not in seen:
                seen.add(ref)
                queue.append(ref)
                ids.update(r["id"] for key in RULE_KEYS for r in specs[ref].get(key) or ())
    return ids


def is_counted(key: str, rule: dict, inherited: set) -> bool:
    switches_off = key == "allophone_rules" and not rule.get("phonemes") and rule["id"] in inherited
    return not switches_off


def compute() -> Dict[str, object]:
    specs = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(DATA_DIR.glob("*.json"))}
    per_spec: Dict[str, Dict[str, int]] = {}
    for code, spec in specs.items():
        if spec.get("quality", "research") == "stub":
            continue
        names = source_names(spec)
        inherited = inherited_rule_ids(code, specs)
        counts = dict.fromkeys(STATES, 0)
        for key in RULE_KEYS:
            for rule in spec.get(key) or ():
                if is_counted(key, rule, inherited):
                    counts[rule_status(rule, names)] += 1
        if sum(counts.values()):
            per_spec[code] = counts
    return {"specs": per_spec}


def totals(report: Dict[str, object]) -> Dict[str, int]:
    return {s: sum(c[s] for c in report["specs"].values()) for s in STATES}


def format_totals(report: Dict[str, object]) -> str:
    """A Markdown table of the rules per status, with the number of specs."""
    counts = totals(report)
    lines = ["| Status | Rules |", "| :--- | ---: |"]
    lines += [f"| `{s}` | {counts[s]:,} |" for s in STATES]
    lines += [f"| Total | {sum(counts.values()):,} |", "", f"The rules belong to {len(report['specs'])} specs."]
    return "\n".join(lines)


def increases(old: Dict[str, object], new: Dict[str, object]) -> list:
    """``spec: status +n`` for every weak count that rises from *old* to *new*."""
    rows = []
    for code, counts in sorted(new["specs"].items()):
        was = old["specs"].get(code, dict.fromkeys(STATES, 0))
        rows += [f"{code}: {s} +{counts[s] - was[s]}" for s in STATES if s != "cited" and counts[s] > was[s]]
    return rows


def render(report: Dict[str, object]) -> str:
    return json.dumps(report, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="write the report file")
    mode.add_argument("--check", action="store_true", help="fail when the committed file differs")
    mode.add_argument("--totals", action="store_true", help="print the totals of the committed file")
    ap.add_argument("--allow-increase", action="store_true",
                    help="with --write: allow a rise of an unsourced, inferred or partial count")
    args = ap.parse_args(argv)
    if args.totals:
        print(format_totals(json.loads(OUT.read_text(encoding="utf-8"))))
        return 0
    report = compute()
    print(f"specs with rules: {len(report['specs'])}; totals: {totals(report)}")
    text = render(report)
    if args.write:
        if OUT.exists() and not args.allow_increase:
            rises = increases(json.loads(OUT.read_text(encoding="utf-8")), report)
            if rises:
                print("refusing to write: these counts rise (cite the rules, or pass --allow-increase):",
                      *rises, sep="\n  ", file=sys.stderr)
                return 1
        OUT.write_text(text, encoding="utf-8")
        print(f"wrote {os.path.relpath(OUT, ROOT)}")
        return 0
    if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
        print(f"{os.path.relpath(OUT, ROOT)} is stale: run scripts/citation_report.py --write", file=sys.stderr)
        return 1
    print("citation status is up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
