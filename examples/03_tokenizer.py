"""
03_tokenizer.py — Grapheme tokenization, n-best readings and the lattice.

Demonstrates:
- PhonetokTokenizer: maximal-munch grapheme segmentation
- Token kinds (GRAPHEME, WHITESPACE, PUNCTUATION, UNKNOWN)
- G2P.candidates: n-best IPA readings of a word with scores
- ipa_lattice: per-grapheme candidates, with and without allophones
- Multi-language comparison
"""

import orthography2ipa
from orthography2ipa import G2P
from orthography2ipa.phonetok import PhonetokTokenizer, TokenKind

en = orthography2ipa.get("en-GB")
pt = orthography2ipa.get("pt-PT")
fr = orthography2ipa.get("fr-FR")


# ── 1. Basic tokenization ────────────────────────────────────────────────

print("=" * 60)
print("1. Grapheme tokenization (maximal munch)")
print("=" * 60)

tok_pt = PhonetokTokenizer(pt)
tok_en = PhonetokTokenizer(en)
tok_fr = PhonetokTokenizer(fr)

examples = [
    (tok_pt, "pt", "chuva"),
    (tok_pt, "pt", "lhano"),
    (tok_en, "en", "through"),
    (tok_en, "en", "the cat"),
    (tok_fr, "fr", "château"),
]

for tok, lang, word in examples:
    tokens = tok.tokenize(word)
    segmented = " | ".join(t.grapheme for t in tokens)
    print(f"\n  [{lang}] {word!r}")
    print(f"    → {segmented}")


# ── 2. Token kinds ───────────────────────────────────────────────────────

print("\n" + "=" * 60)
print("2. Token kinds")
print("=" * 60)

sentence = "the cat, too!"
tokens = tok_en.tokenize(sentence)
print(f"\n  [{sentence!r}]")
for t in tokens:
    marker = ""
    if t.kind == TokenKind.GRAPHEME:
        marker = "grapheme"
    elif t.kind == TokenKind.WHITESPACE:
        marker = "space"
    elif t.kind == TokenKind.PUNCTUATION:
        marker = "punct"
    elif t.kind == TokenKind.UNKNOWN:
        marker = "unknown"
    print(f"    {t.grapheme!r:6s}  {marker}")


# ── 3. N-best readings ───────────────────────────────────────────────────

print("\n" + "=" * 60)
print("3. N-best readings (all pronunciation candidates)")
print("=" * 60)

beam_examples = [
    ("en-GB", "en", "through", 6),
    ("en-GB", "en", "read",    4),
    ("pt-PT", "pt", "chuva",   4),
    ("fr-FR", "fr", "chat",    4),
]

for code, lang, word, width in beam_examples:
    paths = G2P(code).candidates(word, beam_width=width)
    print(f"\n  [{lang}] {word!r}  (beam_width={width})")
    for path in paths:
        ipa_str = "".join(path.segments)
        print(f"    score={path.score:.1f}  /{ipa_str}/")


# ── 4. Allophone expansion ───────────────────────────────────────────────

print("\n" + "=" * 60)
print("4. Allophone expansion")
print("=" * 60)

# Each lattice slot lists the candidates of one grapheme. Allophone
# expansion adds the surface realisations to every slot.
for expand in (False, True):
    label = "with" if expand else "without"
    print(f"\n  [en] 'cat'  {label} allophones:")
    for slot in tok_en.ipa_lattice("cat", expand_allophones=expand):
        shown = ", ".join(f"/{c.ipa}/ {c.cost:.1f}" for c in slot.candidates)
        print(f"    {slot.grapheme!r:4}  {shown}")


# ── 5. Multi-language comparison ─────────────────────────────────────────

print("\n" + "=" * 60)
print("5. Same spelling, different sounds across Romance languages")
print("=" * 60)

# The letter sequence "ch" behaves very differently by language
word = "ch"
for lang_code, label in [("pt-PT", "pt-PT"), ("fr-FR", "fr-FR"), ("it-IT", "it-IT")]:
    paths = G2P(lang_code).candidates(word, beam_width=4)
    if paths:
        candidates = " / ".join("".join(p.segments) for p in paths)
        print(f"  [{label}] ⟨ch⟩  →  {candidates}")
    else:
        print(f"  [{label}] ⟨ch⟩  →  (no mapping)")
