# Tokenizer

<!-- agent-hint
covers: how the engine splits text into graphemes, the token types and the grapheme context
source: `orthography2ipa/ir/interpreter.py`, `orthography2ipa/phonetok.py`, `orthography2ipa/g2p.py`
generated: no
verify: `PYTHONPATH=$PWD python -m pytest "tests/test_docs_examples.py::test_example_prints_its_text_block[docs/engine/tokenizer.md]" "tests/test_docs_hint_sources.py::test_hint_sources_exist[docs/engine/tokenizer.md]"`
see: `docs/engine/lattice.md`, `docs/engine/positional_graphemes.md`
-->

The engine splits text into the graphemes of one language spec and expands each grapheme into its IPA candidates. The same code works for every spec in the registry, because all language knowledge comes from the spec. This page covers tokenization, maximal munch, the n-best readings of a word (`G2P.candidates`), allophone expansion and special characters. The [pronunciation lattice](lattice.md) page covers the per-grapheme lattice, its costs, rescoring and the confidence signal.

## Core concepts

The diagram shows the steps of tokenization. The scan tries the five kinds of token in this order at each position. A punctuation or digit match yields to a grapheme that claims the span, and a character with no trie entry can still become a grapheme through its canonical decomposition.

```mermaid
flowchart TD
    A["text rewrites: NFC, fold_diacritics, script rewrites"] --> B{"next position"}
    B --> C["space: WHITESPACE"]
    B --> D["punctuation mark: PUNCTUATION"]
    B --> E["digits: DIGIT"]
    B --> F["longest grapheme key: GRAPHEME"]
    D -->|a grapheme claims the span| F
    E -->|a grapheme claims the span| F
    F -->|no key matches| I["NFD decomposition: every piece a grapheme"]
    I -->|decomposes to a grapheme| J["GRAPHEME"]
    I -->|a piece is unmapped| G["single character: UNKNOWN"]
    C --> H["list of tokens"]
    D --> H
    E --> H
    F --> H
    J --> H
    G --> H
```

### Maximal munch

At each position the engine takes the longest grapheme key in the spec's table. This is the [maximal munch](https://en.wikipedia.org/wiki/Maximal_munch) rule, and a [trie](https://en.wikipedia.org/wiki/Trie) of the keys finds the match. A digraph or trigraph therefore wins over the single letters it contains. Portuguese ⟨ch⟩ is one grapheme read /ʃ/, not ⟨c⟩ followed by ⟨h⟩:

```python
import orthography2ipa
from orthography2ipa import G2P

g2p = G2P("pt-PT")
for word in ("chuva", "lhano"):
    print(word, [s.grapheme for s in g2p.ipa_lattice(word)], g2p.candidates(word)[0].ipa)
```

```text
chuva ['ch', 'u', 'v', 'a'] ʃuvɐ
lhano ['lh', 'a', 'n', 'o'] ʎanu
```

A spec can name multigraphs in `prevocalic_glide_backoff`. Each one ends in a glide letter that opens the next syllable when a vowel letter follows. There the engine takes the multigraph without its last letter, and the glide letter starts the next grapheme. Limburgish lists ⟨ew⟩: before a vowel it is ⟨e⟩ + ⟨w⟩, and elsewhere it stays one sign:

```python
g2p = G2P("li")
for word in ("geweun", "kew"):
    print(word, [s.grapheme for s in g2p.ipa_lattice(word)], g2p.candidates(word)[0].ipa)
```

```text
geweun ['g', 'e', 'w', 'eu', 'n'] ʝəwøːn
kew ['k', 'ew'] kæw
```

### IPA Ambiguity and Beam Search

Many graphemes map to several IPA values. The number of whole-word readings is the product of the candidate counts of its graphemes, so it grows fast with word length. English ⟨ice⟩ has three candidates for ⟨i⟩ and two for ⟨c⟩. The final ⟨e⟩ has four: its silent word-final reading from the positional table, and the three values of the flat table. That gives 24 readings:

```python
g2p = G2P("en-GB")
print(len(g2p.candidates("ice", beam_width=-1)))
for path in g2p.candidates("ice", beam_width=4):
    print(path)
```

```text
24
IPAPath('aɪs', score=0.0)
IPAPath('aɪk', score=1.0)
IPAPath('aɪsɛ', score=1.0)
IPAPath('ɪs', score=1.0)
```

A [beam search](https://en.wikipedia.org/wiki/Beam_search) keeps only the `beam_width` cheapest partial readings at each grapheme. Every candidate has a cost, and a reading's score is the sum of the costs of its candidates. Without candidate weights the cost is the rank: the first candidate costs 0, the second 1, and so on. A spec can attach weights to a grapheme, and then the cost is `-log p`. [How cost works](lattice.md#how-cost-works) explains the two cost regimes and gives the weight format.

The rank comes from the context, not only from the flat grapheme table. `G2P.candidates` resolves each grapheme through the spec's [positional overrides](positional_graphemes.md). In ⟨ice⟩ the flat table lists /k/ first for ⟨c⟩, but the override for a ⟨c⟩ before a front vowel ranks /s/ first. The word-final ⟨e⟩ ranks its silent reading first for the same reason.

## Classes

### `TokenKind`

Every `Token` has one of these kinds.

| Member | Meaning |
| --- | --- |
| `GRAPHEME` | A grapheme from the language's table |
| `WHITESPACE` | A run of whitespace characters |
| `PUNCTUATION` | A punctuation mark |
| `DIGIT` | A run of consecutive digits |
| `UNKNOWN` | A character that no grapheme, punctuation or digit rule matches |
| `BOS` | Beginning-of-sequence sentinel |
| `EOS` | End-of-sequence sentinel |

### `Token`

A `Token` is a frozen dataclass with these fields. A rescorer reads it through the grapheme context.

| Field | Type | Meaning |
| --- | --- | --- |
| `kind` | `TokenKind` | The kind of token |
| `grapheme` | `str` | The table key it matched, lower-cased for `GRAPHEME` tokens |
| `ipa` | `tuple[str, ...]` | The flat-table IPA candidates, empty for every kind except `GRAPHEME` |
| `position` | `int` | Character offset into the text after the [text rewrites](#text-rewrites) |
| `length` | `int` | Number of characters the token consumed |

The `grapheme` key is not always the full input span. An abugida consonant followed by a virama matches the bare consonant key and consumes the virama too. Use `length` to find the characters that the token consumed.

### `IPAPath`

`G2P.candidates` returns a list of `IPAPath` objects. Each one is a whole reading of the input.

| Field | Type | Meaning |
| --- | --- | --- |
| `segments` | `tuple[str, ...]` | The IPA chosen for each `GRAPHEME` token |
| `score` | `float` | The summed cost of the chosen candidates, lower is better |
| `graphemes` | `tuple[str, ...]` | The grapheme key behind each segment, or empty when the producer did not record it |
| `ipa` | property, `str` | The segments joined into one string |

For a spec without weights, `score` counts how far down its candidate list each choice went. A score of 0 means every grapheme took its first candidate.

## How `G2P` reads text

### The grapheme keys

The engine matches the keys of `spec.graphemes` and also every key that exists only in `spec.positional_graphemes`. Such a key gets its `DEFAULT` positional candidates as its flat IPA, or its first declared position when it has no `DEFAULT`.

Each key takes the form that the text rewrites give the text: lower case, NFC, and without the diacritics in `fold_diacritics`. When two keys of a spec have the same form, the key that the spec already writes in that form wins. The engine can therefore reach every key.

### Text rewrites

Before the scan, the engine normalises the text to NFC and removes the diacritics the spec lists in `fold_diacritics`.

For an Arabic-script spec, it also decomposes presentation forms. A spec that declares the shadda ⟨ّ⟩ gets the same step, whatever its `script` label says. For such a spec, the engine also expands gemination. `acq` and `ssh` are examples: their label is `Zyyy`, and they read Arabic letters. Persian declares no shadda, so its text keeps the shadda mark. For a Gurmukhi spec, it rewrites each addak and the consonant letter after it to the letter, a virama and the letter again, which reads as two consonant slots.

The offsets of the tokens and of the slots index into the rewritten text, not into the raw input. The two differ when a step changes the text. A Gurmukhi addak is one example: ⟨ਪੱਗ⟩ has three characters, and its rewritten form has four.

The scan then goes left to right. At each position it tries whitespace, punctuation, digits, the longest grapheme, and finally a single unknown character, in that order. A grapheme wins over punctuation when the spec claims the punctuation characters, as Tetum does with the apostrophe.

### `G2P.candidates(word, ...)`

```python
def candidates(self, word: str, *, beam_width: int = 8) -> List[IPAPath]: ...
```

`beam_width` is the number of partial readings kept at each grapheme. `-1` keeps all of them. The method returns the readings sorted by score, best first, and equal scores sort by their joined segments:

```python
for p in G2P("es").candidates("ciudad", beam_width=6):
    print(f"score={p.score:.1f}  /{p.ipa}/")
```

```text
score=0.0  /θjuðað/
score=1.0  /kjuðað/
score=1.0  /θjudað/
score=1.0  /θjuðad/
score=2.0  /kjuðad/
score=2.0  /θjudad/
```

The readings carry no stress marks, and no cross-word rule or word exception changes them. For the single best reading of a word with all of the stages, call `G2P.transcribe_word`. To rescore the candidates of one grapheme, use a `LatticeRescorer` on `ipa_lattice` (see [Rescoring the lattice](lattice.md#rescoring-the-lattice)).

### `G2P.ipa_lattice(word, ...)`

`ipa_lattice` returns the same search space as ranked candidates per grapheme, instead of whole-word strings. The [pronunciation lattice](lattice.md) page describes it.

## Allophone expansion

With `G2P(..., expand_allophones=True)`, each slot of the lattice also holds the variants that `spec.allophones` lists for each phoneme. The first variant keeps the phoneme's cost. Each later variant adds 0.5 per place down the list.

```python
es = G2P("es", expand_allophones=True, apply_allophony=False)
slots = es.ipa_lattice("habla")
print([(c.ipa, c.cost) for c in slots[2].candidates])
```

```text
[('b', 0.0), ('β', 0.5)]
```

This expansion ignores context. It lists the surface variants, for example to generate pronunciation variants or to count allophones, and it does not choose between them. The context-conditioned choice of an allophone is the job of the spec's `allophone_rules`. See [allophony.md](allophony.md).

## Special characters

### Digits

A run of digits is one `DIGIT` token. It gets no slot in the lattice.

```python
es = G2P("es")
print([s.grapheme for s in es.ipa_lattice("3 gatos")])
```

```text
['g', 'a', 't', 'o', 's']
```

### Unknown characters

A character that matches no grapheme, whitespace, digit or punctuation rule is unknown. `G2P.unmapped` lists these characters:

```python
print(es.unmapped("café你"))
```

```text
('你',)
```

The engine counts these characters against the word's coverage, which lowers its [confidence](lattice.md#per-word-confidence--oov-signal).

### Case

The engine lower-cases text before it matches a key, so ⟨CH⟩ and ⟨ch⟩ both match the `ch` key. The `grapheme` field of a `GRAPHEME` token holds the lower-case form. For Turkish (`tr` and its subtags) the lower-casing maps the dotted and dotless I explicitly, so ⟨I⟩ becomes ⟨ı⟩ and ⟨İ⟩ becomes ⟨i⟩.

## Context model

A rule often must look at the graphemes around a slot. A rescorer gets a `GraphemeContext` as `context.grapheme`. It wraps one `GRAPHEME` token.

```python
from orthography2ipa import LatticeRescorer

class Show(LatticeRescorer):
    def rescore(self, slot, context):
        c = context.grapheme
        print(c.grapheme, c.span, c.is_vowel, c.is_front)
        return slot.candidates

_ = G2P("es-ES").ipa_lattice("cera", rescorer=Show())
```

```text
c (0, 1) False False
e (1, 2) True True
r (2, 3) False False
a (3, 4) True False
```

### Neighbours

Neighbours are word-local. They never cross the edge of a word or an unknown character.

| Member | Returns |
| --- | --- |
| `prev`, `next` | The adjacent grapheme, or `None` at a word edge |
| `at(offset)` | The grapheme `offset` places away, such as `at(2)` or `at(-1)`, or `None` past a word edge |
| `neighbors(n=1)` | Up to `2*n` graphemes within `±n`, left to right, without `self`, clamped at the word edges |
| `index` | The position of this grapheme among the graphemes of the word |

### Span

`span` gives the `(start, end)` character offsets of the grapheme. The offsets index the text after the [text rewrites](#text-rewrites), and `grapheme` is lower-cased. The slice can also hold a virama that the grapheme consumed (hi ⟨भक्त⟩ gives the slice `क्` for the grapheme `क`). A raw `text[start:end]` against the caller's string matches only when the rewrites leave that string unchanged. It fails for upper-case input, for NFD input, and for text that a rewrite changes, such as a Gurmukhi addak.

### Class predicates

The predicates delegate to `orthography2ipa.vowels`, which is the one place where the library classifies vowels.

| Predicate | True when |
| --- | --- |
| `is_vowel` | The grapheme is a written vowel |
| `is_consonant` | The grapheme is not a vowel |
| `is_front`, `is_back` | The grapheme is a front or a back vowel |
| `is_palatal` | The first IPA candidate is a palatal or palato-alveolar consonant |
| `is_emphatic` | The first IPA candidate is pharyngealized (it carries ˤ) |

The vowel predicates read the grapheme's leading character for Latin and Greek. For other scripts they read the spec's flat IPA for the grapheme, then the Unicode name of the character. A spec's `vowel_graphemes` list overrides all of this for the whole graphemes it names. A consonant digraph such as ⟨ch⟩ is therefore a consonant, and a vowel digraph such as ⟨ai⟩ reports by its leading vowel.

### Why it exists

Without the context model, a phonemizer built on this library does its own index arithmetic and keeps its own vowel list. A rule such as "⟨c⟩ is soft before a front vowel" then needs every accented front vowel spelled out by hand. With the context model, one shared predicate covers them:

```python
class Readings(LatticeRescorer):
    def rescore(self, slot, context):
        c = context.grapheme
        if c.grapheme == "c":
            found.append("θ" if c.next is not None and c.next.is_front else "k")
        return slot.candidates

def c_readings(word):
    found.clear()
    G2P("es-ES").ipa_lattice(word, rescorer=Readings())
    return list(found)

found = []
print(c_readings("cecina"), c_readings("cocí"), c_readings("acción"))
```

```text
['θ', 'θ'] ['k', 'θ'] ['k', 'θ']
```

`is_front` already covers ⟨e i y⟩ and their accented forms, so the rule cannot drift from the rest of the library's vowel classification.

## Performance

The engine compiles a spec once, and every later call reuses it. The cost of tokenization is O(n·k), where n is the text length and k is the longest grapheme key. The cost of `ipa_lattice` is O(n · candidates per grapheme), which suits words and short phrases.

---
[← Host-side plugins](plugins.md) · [Home](../index.md) · [The pronunciation lattice →](lattice.md)
