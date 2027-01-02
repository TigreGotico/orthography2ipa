"""Refuse a word list in a language spec (AGENTS.md, hard rule 7).

A spec holds rules. Words that need a reading of their own belong in
o2i-lexicons. This check counts the entries of every list and table of every
spec, except the fields of ``FREE``, which hold letters, sounds or metadata. A
field that this file does not know is counted. Each record of a list counts,
except a rule. Three kinds of word list inside ``FREE`` count too: the
``graphemes`` and ``positional_graphemes`` keys of ``LONG`` letters or more
(``graphemes.long``), the keys of ``apostrophe_suffixes`` with more than ``LONG``
letters, and the alternatives of a sandhi spelling pattern.

``scripts/word_list_limits.json`` holds the limits:

- ``ratchet``: languages where each field of each spec has its exact count as
  the limit, and a field with no entry has the limit 0. A dialect counts with
  its language.
- ``cap``: the limit of a field in any other spec, with ``*`` for the fields
  that it does not name.
- ``limits``: the limit per spec and field. In a ``ratchet`` language it equals
  the count, so a removal needs ``--lower``.

The three lists of stressed endings count as one field, ``stress.endings``: an ending
has its place in one of them by the syllable that it stresses.

- ``closed``: the closed classes of a language that rule 7 allows, each with its
  ``source`` and its ``words``. An entry that is one of these words, or several
  of them in a row (*zes-en-twintig*), is not counted.

The limits only go down. With ``--base``, the limits and the closed classes of
the base ref are the ones that apply, and a limit that is higher than at the
base fails. So a class goes in before the pull request that uses it.

    python -I scripts/check_word_lists.py --base origin/dev
    python -I scripts/check_word_lists.py --lower     # after a removal
"""
import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "orthography2ipa" / "data"
LIMITS = "scripts/word_list_limits.json"

#: Objects with a fixed set of keys. The keys of any other object are entries.
OBJECTS = frozenset({
    "stress", "composition", "stress.closed_hiatus", "stress.final_diphthongs", "stress.syllable_tables",
    "stress.syllable_tables.prefix_boundaries", "stress.syllable_tables.stem_cuts",
    "stress.syllable_tables.seams", "stress.syllable_tables.seams.stems",
    "stress.syllable_tables.seams.suffixes", "stress.syllable_tables.seams.closed_next",
})
_CONTEXTS = [f"{side}_{kind}{slot}" for side in ("preceded_by", "followed_by")
             for kind in ("grapheme", "phoneme", "grapheme_not", "phoneme_not") for slot in ("", "_2", "_3")]
#: Lists of rules. A record of any other list is an entry.
RULES = frozenset({"allophone_rules", "sandhi_rules"})
#: The letters of a grapheme key that is a word or a piece of one.
LONG = 4
SANDHI_SPELLINGS = ("left_spelling", "right_spelling", "left_joined_spelling", "right_joined_spelling")
#: Fields of letters, sounds or metadata, with all that they hold.
FREE = frozenset({
    "graphemes", "positional_graphemes", "allophones", "phonemes", "urls", "wikipedia", "location", "timespan",
    "sources", "ancestors", "audit", "valid_ceiling", "orthography_standard", "tone_inventory", "tone_rules",
    "optional_marks", "dependent_vowels", "vowel_graphemes", "consonant_nuclei", "consonant_marks",
    "preposed_vowels", "codas", "fold_diacritics", "drop_sandhi", "apostrophe_suffixes",
    "stress.onset_clusters", "stress.mark_onsets", "stress.diphthongs", "stress.ipa_diphthongs",
    "stress.marked_vowels",
    "stress.vowel_letters", "stress.mark_closed_onsets", "stress.mark_closed_vowels",
    "allophone_rules.grapheme", "allophone_rules.phonemes", "allophone_rules.preceded_by_surface_phoneme_2",
    *(f"allophone_rules.{c}" for c in _CONTEXTS),
})

#: Lists that one rule reads together, and the field that counts them.
JOINT = {"stress.endings": ("stress.final_stress_endings", "stress.penult_stress_endings",
                            "stress.antepenult_stress_endings")}


def closed_words(closed: dict, code: str) -> re.Pattern:
    """A pattern of the entries that the closed classes of the language of *code* give."""
    words = [word for part in closed.get(code.split("-")[0], ()) for word in map(re.escape, part["words"])]
    return re.compile(f"(?:{'|'.join(words)})+" if words else "(?!)")


def count(spec: dict, closed: re.Pattern = re.compile("(?!)")) -> Dict[str, int]:
    """The number of entries of each counted field of *spec*, without those that match *closed*."""
    found: Counter = Counter()

    def walk(value, path: str, record: bool) -> None:
        if path in FREE:
            return
        if isinstance(value, dict):
            named = record or path in OBJECTS
            if not named:
                found[path] += sum(not closed.fullmatch(key) for key in value)
            for key, item in value.items():
                walk(item, f"{path}.{key}".lstrip(".") if named else path, False)
        elif isinstance(value, list):
            for item in value:
                if isinstance(item, (dict, list)):
                    found[path] += path not in RULES
                    walk(item, path, True)
                else:
                    found[path] += not (isinstance(item, str) and closed.fullmatch(item))

    walk(spec, "", True)
    for table in ("graphemes", "positional_graphemes"):
        found[f"{table}.long"] = sum(sum(map(str.isalpha, key)) >= LONG for key in spec.get(table) or ())
    found["apostrophe_suffixes.long"] = sum(len(key) > LONG for key in spec.get("apostrophe_suffixes") or ())
    for rule in spec.get("sandhi_rules") or ():
        for field in SANDHI_SPELLINGS:
            found[f"sandhi_rules.{field}"] += (rule.get(field) or "").count("|")
    for name, parts in JOINT.items():
        found[name] = sum(found.pop(part, 0) for part in parts)
    return {field: n for field, n in sorted(found.items()) if n}


def counts(closed: dict = {}) -> Dict[str, Dict[str, int]]:
    """The entries per spec and field, without those of the *closed* classes."""
    out = {}
    for path in sorted(DATA.glob("*.json")):
        spec = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(spec, dict) and "code" in spec:
            out[path.stem] = count(spec, closed_words(closed, path.stem))
    return out


def limit(limits: dict, code: str, field: str) -> int:
    own = limits["limits"].get(code, {}).get(field)
    if own is not None:
        return own
    if code.split("-")[0] in limits["ratchet"]:
        return 0
    return limits["cap"].get(field, limits["cap"]["*"])


def joint(limits: dict) -> dict:
    """*limits* with one row for the lists of each ``JOINT`` field: the sum of their limits."""
    rows = {code: dict(fields) for code, fields in limits["limits"].items()}
    cap = dict(limits["cap"])
    for name, parts in JOINT.items():
        for code, fields in rows.items():
            if any(part in fields for part in parts):
                fields[name] = sum(limit(limits, code, part) for part in parts)
                for part in parts:
                    fields.pop(part, None)
        if any(part in cap for part in parts):
            cap[name] = sum(cap.pop(part, cap["*"]) for part in parts)
    return {**limits, "limits": rows, "cap": cap}


def over(found: Dict[str, Dict[str, int]], limits: dict) -> List[str]:
    return [f"{code}: {field} has {n} entries, and the limit is {limit(limits, code, field)}"
            for code, fields in found.items() for field, n in fields.items()
            if n > limit(limits, code, field)]


def slack(found: Dict[str, Dict[str, int]], limits: dict) -> List[str]:
    """The limits of the ratchet languages that are above the count."""
    return [f"{code}: {field} has {found.get(code, {}).get(field, 0)} entries, and the limit is {n}: run --lower"
            for code, fields in limits["limits"].items() if code.split("-")[0] in limits["ratchet"]
            for field, n in fields.items() if n > found.get(code, {}).get(field, 0)]


def raised(old: dict, new: dict) -> List[str]:
    """What *new* permits and *old* does not."""
    out = [f"the ratchet no longer covers {lang}" for lang in sorted(set(old["ratchet"]) - set(new["ratchet"]))]
    out += [f"the cap of {field} rises to {new['cap'][field]}" for field in new["cap"]
            if new["cap"][field] > old["cap"].get(field, old["cap"]["*"])]
    out += [f"{code}: the limit of {field} rises from {limit(old, code, field)} to {n}"
            for code, fields in new["limits"].items() for field, n in fields.items()
            if n > limit(old, code, field)]
    out += [f"{code}: the limit of {field} rises from {n} to {limit(new, code, field)}"
            for code, fields in old["limits"].items() for field, n in fields.items()
            if field not in new["limits"].get(code, {}) and limit(new, code, field) > n]
    return out


def lowered(limits: dict, found: Dict[str, Dict[str, int]]) -> dict:
    """*limits* with each limit at the present count, where that is lower. A row of 0 stays
    outside the ratchet, because a field with no row has the cap there."""
    rows = {code: {field: min(n, found.get(code, {}).get(field, 0)) for field, n in fields.items()}
            for code, fields in limits["limits"].items()}
    return {**limits, "limits": {code: kept for code, fields in rows.items()
                                 if (kept := {f: n for f, n in fields.items()
                                             if n or code.split("-")[0] not in limits["ratchet"]})}}


def at_ref(ref: str) -> Optional[dict]:
    """The limits at *ref*, or ``None`` when *ref* has no limits file."""
    subprocess.run(["git", "-C", str(REPO), "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"],
                   check=True, stdout=subprocess.DEVNULL)
    shown = subprocess.run(["git", "-C", str(REPO), "show", f"{ref}:{LIMITS}"], capture_output=True, text=True)
    return joint(json.loads(shown.stdout)) if shown.returncode == 0 else None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", help="the ref whose limits apply")
    ap.add_argument("--limits", type=Path, default=REPO / LIMITS, help="the limits file")
    ap.add_argument("--lower", action="store_true", help="write each limit that the present count is under")
    args = ap.parse_args()
    limits = joint(json.loads(args.limits.read_text(encoding="utf-8")))
    found = counts(limits.get("closed", {}))
    if args.lower:
        limits = lowered(limits, found)
        args.limits.write_text(json.dumps(limits, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    base = at_ref(args.base) if args.base else None
    problems = over(found, limits) + slack(found, limits)
    if base is not None:
        problems = sorted({*problems, *over(counts(base.get("closed", {})), base), *raised(base, limits)})
    print(f"{len(found)} specs, {sum(map(sum, (f.values() for f in found.values())))} entries counted, "
          f"{len(problems)} problems")
    if problems:
        print("\n".join(problems))
        print("A spec holds rules, never a word list (AGENTS.md, hard rule 7). Find a cited rule, or add the "
              "words to o2i-lexicons.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
