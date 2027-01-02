"""Write the letter lists of the velar stop-keeping rules, or check them.

A /k/ or /ɡ/ before kasra + yāʾ keeps its stop when the spec reads that yāʾ as
a consonant. The affrication rules read the slot after the consonant as the
vowel /iː/, because a rule reads its neighbours before any rewrite. So each
stop-keeping rule lists the grapheme keys that make the spec rewrite ⟨ِي⟩ to
/ij/. This script computes that list from the spec: for each grapheme key of
the spec, it reads ⟨كِي⟩ + the key (alone, and before ⟨ن⟩) and keeps the key
when the engine reads the digraph as /ij/ in both words.

    python -I scripts/gen_kg_glide_guards.py --write
    python -I scripts/gen_kg_glide_guards.py --check
"""
import argparse
import json
import re
import sys
import warnings
from pathlib import Path

warnings.simplefilter("ignore")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from orthography2ipa import PhonetokTokenizer, compile_allophone_rescorer, get  # noqa: E402

DATA = ROOT / "orthography2ipa" / "data"
KASRA_YA = "ِي"
#: spec file -> (lect code to read, ids of the stop-keeping rules in the file)
RULES = {
    "afb": ("afb", ("GULF_K_STOP_BEFORE_GLIDE", "GULF_G_STOP_BEFORE_GLIDE")),
    "afb-SA-x-dawasir": ("afb-SA-x-dawasir", ("GULF_K_STOP_BEFORE_GLIDE", "GULF_G_STOP_BEFORE_GLIDE")),
    "acm-IQ": ("acm-IQ", ("IQ_GILIT_K_STOP_BEFORE_GLIDE", "IQ_GILIT_G_STOP_BEFORE_GLIDE")),
    "ars-SA": ("ars-SA", ("NAJD_K_STOP_BEFORE_GLIDE", "NAJD_G_STOP_BEFORE_GLIDE")),
    "acx-OM": ("acx-OM", ("OM_K_STOP_BEFORE_GLIDE",)),
}


def glide_keys(code: str) -> list:
    """The grapheme keys after ⟨كِي⟩ that make the spec of *code* read the yāʾ as /j/."""
    spec = get(code)
    tokenizer = PhonetokTokenizer(spec)
    rescorer = compile_allophone_rescorer(spec.allophone_rules)
    keys = set(spec.graphemes) | set(spec.positional_graphemes)
    found = []
    for key in sorted(keys):
        glide = 0
        for tail in ("", "ن"):
            slots = tokenizer.ipa_lattice("ك" + KASRA_YA + key + tail, rescorer=[rescorer])
            glide += (len(slots) > 2 and slots[1].grapheme == KASRA_YA
                      and slots[2].grapheme == key and slots[1].top.ipa == "ij")
        if glide == 2:
            found.append(key)
    return found


def _array(keys) -> str:
    return '"followed_by_grapheme_2": [\n' + ",\n".join(f'        "{k}"' for k in keys) + "\n      ]"


def rewrite(text: str, rule_ids, keys) -> str:
    for rule_id in rule_ids:
        start = text.index(f'"id": "{rule_id}"')
        end = text.index("\n    }", start)
        block = re.sub(r'"followed_by_grapheme_2": \[[^\]]*\]', _array(keys), text[start:end])
        text = text[:start] + block + text[end:]
    return text


def with_source(text: str) -> str:
    """Add the source entry that the rules cite, copied from afb.json, if the file lacks it."""
    if '"id": "alrashed2025"' in text:
        return text
    afb = json.loads((DATA / "afb.json").read_text(encoding="utf-8"))
    entry = next(s for s in afb["sources"] if s["id"] == "alrashed2025")
    marker = '  "sources": [\n'
    block = "    " + json.dumps(entry, ensure_ascii=False, indent=2).replace("\n", "\n    ") + ",\n"
    at = text.index(marker) + len(marker)
    return text[:at] + block + text[at:]


def main() -> int:
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = ap.parse_args()
    stale = 0
    for stem, (code, ids) in RULES.items():
        path = DATA / f"{stem}.json"
        old = path.read_text(encoding="utf-8")
        new = with_source(rewrite(old, ids, glide_keys(code)))
        json.loads(new)
        if new != old:
            stale += 1
            if args.write:
                path.write_text(new, encoding="utf-8")
            print(f"{'wrote' if args.write else 'stale'}: {path.name}")
    print(f"{len(RULES)} spec files read, {stale} {'written' if args.write else 'stale'}")
    return 0 if args.write or not stale else 1


if __name__ == "__main__":
    sys.exit(main())
