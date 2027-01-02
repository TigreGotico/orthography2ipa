"""
03_tokenizer.py — Graphemes, n-best readings and the lattice.

Demonstrates:
- G2P.ipa_lattice: maximal-munch grapheme segmentation
- G2P.unmapped: the characters that no grapheme rule reads
- G2P.candidates: n-best IPA readings of a word with scores
- ipa_lattice: per-grapheme candidates, with and without allophones
- Multi-language comparison
"""

from orthography2ipa import G2P

g2p_pt = G2P("pt-PT")
g2p_en = G2P("en-GB")
g2p_fr = G2P("fr-FR")


# ── 1. Grapheme segmentation ─────────────────────────────────────────────

print("=" * 60)
print("1. Grapheme segmentation (maximal munch)")
print("=" * 60)

examples = [
    (g2p_pt, "pt", "chuva"),
    (g2p_pt, "pt", "lhano"),
    (g2p_en, "en", "through"),
    (g2p_fr, "fr", "château"),
]

for g2p, lang, word in examples:
    segmented = " | ".join(slot.grapheme for slot in g2p.ipa_lattice(word))
    print(f"\n  [{lang}] {word!r}")
    print(f"    → {segmented}")


# ── 2. Unmapped characters ───────────────────────────────────────────────

print("\n" + "=" * 60)
print("2. Unmapped characters")
print("=" * 60)

sentence = "the cat, ж too!"
print(f"\n  [{sentence!r}]  →  {g2p_en.unmapped(sentence)}")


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
    for slot in G2P("en-GB", expand_allophones=expand).ipa_lattice("cat"):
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
