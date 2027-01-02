"""Write the key list of AR_GLIDE_YA_BEFORE_ARTICLE_KEY, or check it.

Kasra + yāʾ is a consonant before a slot whose first reading begins with a
vowel. The rule AR_GLIDE_YA_BEFORE_VOWEL reads the letter of the next key, so
it misses a key that starts with a letter that is not a vowel letter (the
article keys, ⟨وية⟩). The criterion, per spec: a grapheme key that is not a bare
⟨و⟩ or ⟨ي⟩, whose first reading begins with a vowel, and after which the
digraph ⟨ِي⟩ does not read /ij/ when the rule is removed. The list is the union
over every Arabic spec of the data folder.

    python -I scripts/gen_glide_article_keys.py --write
    python -I scripts/gen_glide_article_keys.py --check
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
RULE_ID = "AR_GLIDE_YA_BEFORE_ARTICLE_KEY"
VOWEL_ONSETS = "aiueoɑə"
MARKS = "َُِّْ"


def lects() -> list:
    """Every spec of the data folder that has the digraph ⟨ِي⟩ and the article key."""
    out = []
    for path in sorted(DATA.glob("*.json")):
        spec = get(path.stem)
        keys = set(spec.graphemes) | set(spec.positional_graphemes or {})
        if KASRA_YA in keys and "ال" in keys:
            out.append(path.stem)
    return out


def article_keys() -> list:
    found = set()
    for code in lects():
        spec = get(code)
        tokenizer = PhonetokTokenizer(spec)
        rules = [r for r in spec.allophone_rules if r.id != RULE_ID]
        rescorer = compile_allophone_rescorer(rules)
        for key in set(spec.graphemes) | set(spec.positional_graphemes or {}):
            if key in ("و", "ي") or key[0] in MARKS:
                continue
            cands = spec.graphemes.get(key) or spec.positional_graphemes[key]["default"]
            if not cands or not cands[0] or cands[0][0] not in VOWEL_ONSETS:
                continue
            for tail in ("", "ن"):
                slots = tokenizer.ipa_lattice("ك" + KASRA_YA + key + tail, rescorer=[rescorer])
                if (len(slots) > 2 and slots[1].grapheme == KASRA_YA
                        and slots[2].grapheme == key and slots[1].top.ipa != "ij"):
                    found.add(key)
    return sorted(found)


def rewrite(text: str, keys) -> str:
    start = text.index(f'"id": "{RULE_ID}"')
    end = text.index("\n    }", start)
    array = '"followed_by_grapheme": [\n' + ",\n".join(f'        "{k}"' for k in keys) + "\n      ]"
    block = re.sub(r'"followed_by_grapheme": \[[^\]]*\]', lambda _: array, text[start:end])
    return text[:start] + block + text[end:]


def main() -> int:
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = ap.parse_args()
    path = DATA / "arb.json"
    old = path.read_text(encoding="utf-8")
    keys = article_keys()
    new = rewrite(old, keys)
    json.loads(new)
    print(f"{len(lects())} specs read, {len(keys)} keys")
    if new == old:
        return 0
    if args.write:
        path.write_text(new, encoding="utf-8")
        print("wrote: arb.json")
        return 0
    print("stale: arb.json")
    return 1


if __name__ == "__main__":
    sys.exit(main())
