# Tokenizer

<!-- agent-hint
covers: how `PhonetokTokenizer` splits text into graphemes and expands each one into its IPA candidates
source: `orthography2ipa/phonetok.py`
generated: no
verify: `PYTHONPATH=$PWD python -m pytest "tests/test_docs_examples.py::test_example_prints_its_text_block[docs/engine/tokenizer.md]" "tests/test_docs_hint_sources.py::test_hint_sources_exist[docs/engine/tokenizer.md]"`
see: `docs/engine/lattice.md`, `docs/engine/positional_graphemes.md`
-->

`PhonetokTokenizer`, in `orthography2ipa.phonetok`, splits text into the graphemes of one language spec and expands each grapheme into its IPA candidates. The same class works for every spec in the registry, because all language knowledge comes from the spec. This page covers tokenization, maximal munch, the n-best readings of a word (`G2P.candidates`), allophone expansion and special characters. The [pronunciation lattice](lattice.md) page covers the per-grapheme lattice, its costs, rescoring and the confidence signal.

## Core concepts

The diagram shows the steps of `tokenize`. The scan tries the five kinds of token in this order at each position. A punctuation or digit match yields to a grapheme that claims the span, and a character with no trie entry can still become a grapheme through its canonical decomposition.

```mermaid
flowchart TD
    A["prepare: NFC, fold_diacritics, script rewrites"] --> B{"next position"}
    B --> C["_WS_RE: WHITESPACE"]
    B --> D["_PUNCT_RE: PUNCTUATION"]
    B --> E["_DIGIT_RE: DIGIT"]
    B --> F["_GraphemeTrie.longest_match: GRAPHEME"]
    D -->|a grapheme claims the span| F
    E -->|a grapheme claims the span| F
    F -->|no trie entry| I["NFD decomposition: every piece a grapheme"]
    I -->|decomposes to a grapheme| J["GRAPHEME"]
    I -->|a piece is unmapped| G["single character: UNKNOWN"]
    C --> H["list of Token"]
    D --> H
    E --> H
    F --> H
    J --> H
    G --> H
```

### Maximal munch

At each position the tokenizer takes the longest grapheme key in the spec's table. This is the [maximal munch](https://en.wikipedia.org/wiki/Maximal_munch) rule, and a [trie](https://en.wikipedia.org/wiki/Trie) of the keys finds the match. A digraph or trigraph therefore wins over the single letters it contains. Portuguese ⟨ch⟩ is one grapheme read /ʃ/, not ⟨c⟩ followed by ⟨h⟩:

```python
import orthography2ipa
from orthography2ipa import G2P
from orthography2ipa.phonetok import PhonetokTokenizer

tok = PhonetokTokenizer(orthography2ipa.get("pt-PT"))
g2p = G2P("pt-PT")
for word in ("chuva", "lhano"):
    print(word, [t.grapheme for t in tok.grapheme_tokens(word)], g2p.candidates(word)[0].ipa)
```

```text
chuva ['ch', 'u', 'v', 'a'] ʃuvɐ
lhano ['lh', 'a', 'n', 'o'] ʎanu
```

A spec can name multigraphs in `prevocalic_glide_backoff`. Each one ends in a glide letter that opens the next syllable when a vowel letter follows. There the tokenizer takes the multigraph without its last letter, and the glide letter starts the next grapheme. Limburgish lists ⟨ew⟩: before a vowel it is ⟨e⟩ + ⟨w⟩, and elsewhere it stays one sign:

```python
tok = PhonetokTokenizer(orthography2ipa.get("li"))
g2p = G2P("li")
for word in ("geweun", "kew"):
    print(word, [t.grapheme for t in tok.grapheme_tokens(word)], g2p.candidates(word)[0].ipa)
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

Every token has one of these kinds.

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

A `Token` is a frozen dataclass with these fields.

| Field | Type | Meaning |
| --- | --- | --- |
| `kind` | `TokenKind` | The kind of token |
| `grapheme` | `str` | The table key it matched, lower-cased for `GRAPHEME` tokens and in its original case for the others |
| `ipa` | `tuple[str, ...]` | The flat-table IPA candidates, empty for every kind except `GRAPHEME` |
| `position` | `int` | Character offset into the prepared text, the string that `prepare(text)` returns |
| `length` | `int` | Number of characters the token consumed |

The `grapheme` key is not always the full input span. An abugida consonant followed by a virama matches the bare consonant key and consumes the virama too. Use `length`, or `token.text_span(prepared)` on the string that `prepare` returns, to recover the characters that the token consumed.

```python
tok = PhonetokTokenizer(orthography2ipa.get("es"))
for t in tok.tokenize("niño"):
    print(repr(t))
```

```text
Token(GRAPHEME, 'n', [n], pos=0)
Token(GRAPHEME, 'i', [i], pos=1)
Token(GRAPHEME, 'ñ', [ɲ], pos=2)
Token(GRAPHEME, 'o', [o|ɔ], pos=3)
```

### `IPAPath`

`G2P.candidates` returns a list of `IPAPath` objects. Each one is a whole reading of the input.

| Field | Type | Meaning |
| --- | --- | --- |
| `segments` | `tuple[str, ...]` | The IPA chosen for each `GRAPHEME` token |
| `score` | `float` | The summed cost of the chosen candidates, lower is better |
| `graphemes` | `tuple[str, ...]` | The grapheme key behind each segment, or empty when the producer did not record it |
| `ipa` | property, `str` | The segments joined into one string |

For a spec without weights, `score` counts how far down its candidate list each choice went. A score of 0 means every grapheme took its first candidate.

## `PhonetokTokenizer`

### Constructor

```python
PhonetokTokenizer(spec, *, add_bos=False, add_eos=False, collapse_whitespace=True)
```

| Parameter | Default | Effect |
| --- | --- | --- |
| `spec` | required | The `LanguageSpec` that supplies the grapheme table |
| `add_bos` | `False` | Put a `BOS` token before every `tokenize()` result |
| `add_eos` | `False` | Put an `EOS` token after every `tokenize()` result |
| `collapse_whitespace` | `True` | Store each whitespace run as a single space in `grapheme`, while `length` keeps the real width |

The constructor builds a prefix trie from `spec.graphemes`. It also adds every key that exists only in `spec.positional_graphemes`, so that the trie can match it. Such a key gets its `DEFAULT` positional candidates as its flat IPA, or its first declared position when it has no `DEFAULT`.

Each key takes the form that `tokenize` gives the text: lower case, NFC, and without the diacritics in `fold_diacritics`. When two keys of a spec have the same form, the key that the spec already writes in that form wins. The trie can therefore reach every key, and `decode(encode(g))` returns `g` for each grapheme `g` of the vocabulary.

### `tokenize(text)`

`tokenize` returns every token, including whitespace and punctuation, so the structure of the text survives. Before the scan, it normalises the text to NFC and removes the diacritics the spec lists in `fold_diacritics`.

For an Arabic-script spec, it also decomposes presentation forms. A spec that declares the shadda ⟨ّ⟩ gets the same step, whatever its `script` label says. For such a spec, the tokenizer also expands gemination. `acq` and `ssh` are examples: their label is `Zyyy`, and they read Arabic letters. Persian declares no shadda, so its text keeps the shadda mark. For a Gurmukhi spec, it rewrites each addak and the consonant letter after it to the letter, a virama and the letter again, which reads as two consonant slots. [`prepare(text)`](#preparetext) returns the string after these steps.

The scan then goes left to right. At each position it tries whitespace, punctuation, digits, the longest grapheme, and finally a single unknown character, in that order. A grapheme wins over punctuation when the spec claims the punctuation characters, as Tetum does with the apostrophe.

```python
tok_en = PhonetokTokenizer(orthography2ipa.get("en"))
for t in tok_en.tokenize("the cat sat."):
    print(f"{t.kind.name:12s}  {t.grapheme!r:8s}  {t.ipa}")
```

```text
GRAPHEME      'th'      ('θ', 'ð')
GRAPHEME      'e'       ('ɛ', 'iː', 'ə')
WHITESPACE    ' '       ()
GRAPHEME      'c'       ('k', 's')
GRAPHEME      'a'       ('æ', 'ɑː', 'eɪ', 'ə', 'ɔː')
GRAPHEME      't'       ('t',)
WHITESPACE    ' '       ()
GRAPHEME      's'       ('s', 'z')
GRAPHEME      'a'       ('æ', 'ɑː', 'eɪ', 'ə', 'ɔː')
GRAPHEME      't'       ('t',)
PUNCTUATION   '.'       ()
```

The `ipa` on a token is the flat-table list. It does not apply positional overrides. Two helpers wrap `tokenize`: `graphemes(text)` returns the `grapheme` string of every token, and `grapheme_tokens(text)` returns the `GRAPHEME` tokens only.

### `prepare(text)`

`prepare` returns the string that `tokenize` scans: the text after the normalisation and the script rewrites above. The `position` and `length` of each token index into this string, not into the raw input. The two strings differ when a step changes the text. A Gurmukhi addak is one example: ⟨ਪੱਗ⟩ has three characters, and its prepared form has four. A prepared string does not change when you prepare it again.

```python
tok_pa = PhonetokTokenizer(orthography2ipa.get("pa"))
prepared = tok_pa.prepare("ਪੱਗ")
print(len(prepared), [t.text_span(prepared) for t in tok_pa.tokenize(prepared)])
```

```text
4 ['ਪ', 'ਗ੍', 'ਗ']
```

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

The readings come from the grapheme table alone. They carry no stress marks, and no allophone rule, cross-word rule or word exception changes them. For the single best reading of a word with all of these stages, call `G2P.transcribe_word`. To rescore the candidates of one grapheme, use a `LatticeRescorer` on `ipa_lattice` (see [Rescoring the lattice](lattice.md#rescoring-the-lattice)).

`PhonetokTokenizer` does not read the `composition` table, the positions `stem_initial`, `nucleus_stem_open` and `nucleus_stem_closed` or the rule conditions `stem_initial`, `stem_final` and `stem_follows`. They apply in `G2P` (the IR route) only.

### `ipa_lattice(text, ...)`

`ipa_lattice` returns the same search space as ranked candidates per grapheme, instead of whole-word strings. The [pronunciation lattice](lattice.md) page describes it.

## Allophone expansion

With `expand_allophones=True`, `ipa_lattice` adds to the candidates of each slot the variants that `spec.allophones` lists for each phoneme. The first variant keeps the phoneme's cost. Each later variant adds 0.5 per place down the list.

```python
tok = PhonetokTokenizer(orthography2ipa.get("es"))
slots = tok.ipa_lattice("habla", expand_allophones=True)
print([(c.ipa, c.cost) for c in slots[2].candidates])
```

```text
[('b', 0.0), ('β', 0.5)]
```

This expansion ignores context. It lists the surface variants, for example to generate pronunciation variants or to count allophones, and it does not choose between them. The context-conditioned choice of an allophone is the job of the spec's `allophone_rules`, which the full engine runs. See [allophony.md](allophony.md).

## Special characters

### Digits

A run of digits is one `DIGIT` token:

```python
tok = PhonetokTokenizer(orthography2ipa.get("es"))
print([(t.kind.name, t.grapheme) for t in tok.tokenize("hay 3 gatos")])
```

```text
[('GRAPHEME', 'h'), ('GRAPHEME', 'a'), ('GRAPHEME', 'y'), ('WHITESPACE', ' '), ('DIGIT', '3'), ('WHITESPACE', ' '), ('GRAPHEME', 'g'), ('GRAPHEME', 'a'), ('GRAPHEME', 't'), ('GRAPHEME', 'o'), ('GRAPHEME', 's')]
```

### Unknown characters

A character that matches no grapheme, whitespace, digit or punctuation rule becomes an `UNKNOWN` token:

```python
print([(t.kind.name, t.grapheme) for t in tok.tokenize("café你")])
```

```text
[('GRAPHEME', 'c'), ('GRAPHEME', 'a'), ('GRAPHEME', 'f'), ('GRAPHEME', 'é'), ('UNKNOWN', '你')]
```

The full engine counts these characters against the word's coverage, which lowers its [confidence](lattice.md#per-word-confidence--oov-signal).

### Case

The tokenizer lower-cases text before the trie lookup, so ⟨CH⟩ and ⟨ch⟩ both match the `ch` key. The `grapheme` field of a `GRAPHEME` token holds the lower-case form. For Turkish (`tr` and its subtags) the lower-casing maps the dotted and dotless I explicitly, so ⟨I⟩ becomes ⟨ı⟩ and ⟨İ⟩ becomes ⟨i⟩.

## Context model

`tokenize()` returns a flat list. When a consumer must reason about the surroundings of a grapheme, `tokenize_with_context()` returns a `TokenSequence`. It wraps every `GRAPHEME` token in a `GraphemeContext`, and iteration, indexing and `len()` work on these contexts. The full token list stays available as `seq.tokens`.

```python
tok = PhonetokTokenizer(orthography2ipa.get("es-ES"))
for c in tok.tokenize_with_context("cera"):
    print(c.grapheme, c.span, c.is_vowel, c.is_front)
```

```text
c (0, 1) False False
e (1, 2) True True
r (2, 3) False False
a (3, 4) True False
```

### Neighbours

Neighbours are word-local. They never cross a whitespace, punctuation, digit or unknown token.

| Member | Returns |
| --- | --- |
| `prev`, `next` | The adjacent grapheme, or `None` at a word edge |
| `at(offset)` | The grapheme `offset` places away, such as `at(2)` or `at(-1)`, or `None` past a word edge |
| `neighbors(n=1)` | Up to `2*n` graphemes within `±n`, left to right, without `self`, clamped at the word edges |
| `index` | The position of this grapheme among all graphemes of the sequence |

### Span

`span` gives the `(start, end)` character offsets of the grapheme. The offsets index the string that `PhonetokTokenizer.prepare(text)` returns, and `grapheme` is lower-cased. The slice can also hold a virama that the grapheme consumed (hi ⟨भक्त⟩ gives the slice `क्` for the grapheme `क`). The contract is:

```text
tokenizer.prepare(text)[start:end].lower().startswith(grapheme)
```

A raw `text[start:end]` against the caller's string matches only when `prepare` leaves that string unchanged. It fails for upper-case input, for NFD input, and for text that `prepare` rewrites, such as a Gurmukhi addak (⟨ਪੱਗ⟩ gives the span `(3, 4)` for the last ⟨ਗ⟩, past the end of the 3-character input).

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
def c_readings(word):
    return ["θ" if c.next is not None and c.next.is_front else "k"
            for c in tok.tokenize_with_context(word) if c.grapheme == "c"]

print(c_readings("cecina"), c_readings("cocí"), c_readings("acción"))
```

```text
['θ', 'θ'] ['k', 'θ'] ['k', 'θ']
```

`is_front` already covers ⟨e i y⟩ and their accented forms, so the rule cannot drift from the rest of the library's vowel classification.

### The lattice uses the context model

`ipa_lattice` builds a `TokenSequence` internally. They resolve each grapheme against the spec's [positional overrides](positional_graphemes.md) through the shared resolver in `orthography2ipa.positional`, the same resolver the full `G2P` engine uses. The standalone lattice is therefore context-aware, and it is not a flat product of the grapheme table.

Some stages exist only in the engine. The engine adds syllable and stress context, so the stress-conditioned positions fire there and not in the standalone lattice. It also runs the spec's `allophone_rules`, its `word_exceptions` and `grammatical_endings`, cross-word sandhi and stress marking.

## Performance

The trie is built once, at construction, and every later call reuses it. The cost of `tokenize()` is O(n·k), where n is the text length and k is the longest grapheme key. The cost of `ipa_lattice()` is O(n · candidates per grapheme), which suits words and short phrases. The context view of `tokenize_with_context()` adds one O(n) pass. Its neighbour lookups `prev`, `next` and `at` are O(1). For a long document, tokenize one sentence at a time.

---
[← Host-side plugins](plugins.md) · [Home](../index.md) · [The pronunciation lattice →](lattice.md)
