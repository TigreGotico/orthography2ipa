# Word confidence

<!-- agent-hint
covers: what `G2P.word_confidence` measures, how the score comes from the tables in `orthography2ipa/confidence/`, how to read its levels, and where it is weak
source: `orthography2ipa/reliability.py`, `orthography2ipa/g2p.py`, `scripts/gen_confidence_tables.py`, `scripts/eval_confidence.py`, `benchmarks/confidence_reliability.json`
generated: no
verify: `PYTHONPATH=$PWD python -m pytest tests/test_reliability.py tests/test_confidence.py "tests/test_docs_examples.py::test_example_prints_what_its_comment_says[docs/guide/confidence.md]"`
see: `docs/engine/lattice.md`, `docs/guide/lexicon.md`
-->

`G2P.word_confidence(word)` estimates the chance that the transcription of a word matches a gold transcription. A caller uses it to decide which words to check, to look up in a lexicon, or to send to a model. The estimate comes from counts: for each mapping from a grapheme to a phoneme, the tables record how many words that use it matched the gold in the benchmark.

## An example

```python
from orthography2ipa import G2P

pt = G2P("pt-PT")
round(pt.word_confidence("casa"), 4)  # 0.2485
round(pt.word_confidence("exame"), 4)  # 0.0064
round(pt.word_confidence("pai"), 4)  # 0.455
```

Every score is low, because the benchmark gold is strict. Of the pt-PT words in the training split, 35% match the gold exactly. A score of 0.455 means that about one word in two with these mappings matches. The order of the scores matters more than their size: ⟨casa⟩ scores higher than ⟨exame⟩, because ⟨x⟩ between vowels has a lexical reading that the rules do not predict. The breakdown shows the parts:

```python
b = pt.confidence_breakdown("casa")
round(b.reliability, 4), b.coverage, b.level  # (0.2485, 1.0, 'low')
```

`value` is `reliability × coverage`. Coverage is the share of the characters of the word that map to a grapheme, so a word with an unmapped character scores lower.

## How the score is computed

Each language has a table, `orthography2ipa/confidence/<code>.json`. The table holds the words right and the words seen for the language, and for each unit of a word. A unit is one mapping, such as `p→p`, or a pair of adjacent mappings, such as `p→p ai→aj`. The word edges are `^` and `$`. A generator writes the tables: it transcribes the training split of the [words benchmark](https://huggingface.co/datasets/TigreGotico/o2i-words-benchmark) and counts which words match the gold. A unit that fewer than 5 words use is left out.

The score of a word is the rate of the language, in log-odds, plus the shift of each unit that the table holds. A unit rate is `(right + 5 × prior) / (seen + 5)`, where `prior` is the rate of the language. This pulls a rare unit toward the language rate. A rate stays between 0.02 and 0.98.

For ⟨pai⟩ in pt-PT, the language has 701 words right of 2,000, and the pooled rate over all languages is 0.3364. The language rate is (701 + 5 × 0.3364) / 2,005 = 0.3505, which is −0.6170 in log-odds. The word uses three units that the table holds:

| Unit | Right of seen | Rate | Shift in log-odds |
| :--- | :--- | :--- | :--- |
| `^ p→p` | 51 of 146 | 0.3494 | −0.0049 |
| `ai→aj` | 15 of 27 | 0.5235 | +0.7111 |
| `p→p` | 110 of 378 | 0.2918 | −0.2698 |

The unit `ai→aj $` has fewer than 5 words and has no entry. The sum is −0.6170 − 0.0049 + 0.7111 − 0.2698 = −0.1805, and 1 / (1 + e^0.1805) = 0.455.

A word that a lexicon or an exception gives has no mappings to count. It gets the measured rate of such words over all languages, `reliability.pooled()["override"]`. A word that markup forces, such as `<phoneme ph="...">`, scores 1.0.

## Levels

`confidence_level(value)` and `ConfidenceBreakdown.level` name the band of a score. The lower bounds are in `CONFIDENCE_LEVELS`.

| Level | Lower bound |
| :--- | :--- |
| `low` | 0.0 |
| `medium` | 0.5 |
| `high` | 0.9 |

These bounds are placeholders until the benchmark fits them on the dev split. The table below gives the share of words that stay at each cut-off, so a caller can pick a cut-off from data.

## Measured on the dev split

The tables come from the training split. The measurement uses the dev split of the same dataset revision, which no table has seen, with the fit tiers `expert-human`, `lexicon-derived`, `crowd-scraped` and `llm-corrected`. A word is right when the segments of the transcription equal the segments of the gold or of an alternate. The set has 16,684 words in 274 languages, and 56.1% of them are right. `scripts/eval_confidence.py` writes `benchmarks/confidence_reliability.json`, and the numbers here come from that file.

| Score | AUROC | Kept at 0.3 | Kept at 0.5 | Kept at 0.7 | Kept at 0.9 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Reliability (`word_confidence`) | 0.773 | 44.6% words, 77.4% right | 30.8%, 81.5% | 19.2%, 83.1% | 8.3%, 86.3% |
| Lattice margin × coverage (`lattice`) | 0.539 | 99.7%, 56.3% | 99.6%, 56.3% | 27.8%, 62.1% | 27.7%, 62.2% |

AUROC is the chance that a right word scores higher than a wrong word. The lattice margin takes few distinct values, so it keeps almost all words at the lower cut-offs. The reliability score keeps 55.1% of the words at 75% precision, at a cut-off of 0.165. It keeps 4.2% of the words at 90% precision. The file also holds the AUROC of each language.

## Limits

- A table is as old as its last generation. After a change to a spec, the counts of its table describe the old rules, until someone regenerates the tables with `scripts/gen_confidence_tables.py`.
- A language with no table gets the pooled rate of all languages for every word.
- The score estimates agreement with the benchmark gold, including its notation. A correct transcription in another notation counts as a miss in the counts.
- A unit seen in fewer than 5 words has no entry, so a rare spelling pattern moves the score less than it should.
- The pooled override rate comes from the 16 override words of the training split, so it is a rough value.
- The Lua interpreter and the IR do not carry the score. The tables are read in Python only.

---
[← Lexicons and forced pronunciations](lexicon.md) · [Home](../index.md) · [Export a phonemizer to loom →](loom_export.md)
