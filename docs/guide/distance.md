# Distance Metrics

<!-- agent-hint
covers: how to measure how two languages differ in sound, spelling, script, ancestry, time and place
source: `orthography2ipa/distance.py`, `orthography2ipa/feats.py`, `linguatag`
generated: no
verify: `PYTHONPATH=$PWD python -m pytest tests/test_docs_prose.py tests/test_distance.py tests/test_typological_distances.py`
see: `docs/specs/ancestry.md`, `docs/reference/api.md`
-->

Languages relate along several independent axes, and a pair can be close on one axis and far apart on another. The `orthography2ipa.distance` module measures each axis on its own instead of folding them into one number. Unless a section says otherwise, a distance runs from 0.0 (identical) to 1.0 (maximally different).

| Axis | Question | Functions |
|---|---|---|
| Phonological | Do they use the same sounds? | `inventory_distance`, `allophone_overlap`, `phonological_distance`, `phoneme_coverage` |
| Reading | Given the same text, do they sound alike? | `grapheme_divergence` |
| Spelling | Given the same sound, do they write it alike? | `spelling_divergence` |
| Script | Are the writing systems alike in type? | `orthographic_distance`, `linguatag.script_distance_by_name` |
| Tone | Do they share tones? | `tone_distance` |
| Genealogical | Do they share ancestors? | `linguatag.ancestry_similarity` |
| Temporal | Were they spoken at the same time? | `linguatag.temporal_distance` |
| Geographic | Are they spoken in the same place? | `linguatag.geographic_distance` |
| Combined | All of these, weighted | `full_distance`, `weighted_full_distance`, `pairwise_distances` |

Reading and spelling are inverses, and Galician shows why both exist. The official norm of the [Real Academia Galega](https://academia.gal) (RAG) and the reintegrationist norm of the [Associaçom Galega da Língua](https://www.agal-gz.org) (AGAL) write one language with one phonology. One writes /ɲ/ as ⟨ñ⟩ and the other as ⟨nh⟩, so the two specs read alike and spell apart.

`spelling_divergence` is not in the module's `__all__`, so import it by name. The genealogical, temporal and geographic axes take language codes and live in `linguatag`.

## The feature system

The segment metrics use the distinctive features in `orthography2ipa.feats`. The matrix is adapted from [PyPhone](https://github.com/lingz/pyphone) (MIT licence), and it mixes the binary features of [*The Sound Pattern of English*](https://en.wikipedia.org/wiki/The_Sound_Pattern_of_English) (Chomsky and Halle 1968) with IPA categories such as `click` and `nasal_vowel`. `orthography2ipa.feats.NUM_FEATURES` is 23, and the features come in this order:

```text
syllabic, sonorant, consonantal, continuant, delayed_release, lateral,
nasal, strident, voice, spread_glottis, constricted_glottis, anterior,
coronal, distributed, labial, high, low, back, round, tense, long,
click, nasal_vowel
```

`orthography2ipa.feats.FEATURE_NAMES` holds these names as a tuple, in vector order.

A feature is boolean where it is defined. `None` marks a feature that is not defined for a phone. The features fall in groups:

| Group | Features |
| :--- | :--- |
| Major class | `syllabic`, `sonorant`, `consonantal` |
| Manner | `continuant`, `delayed_release` (affrication), `lateral`, `nasal`, `strident` |
| Laryngeal | `voice`, `spread_glottis` (aspiration), `constricted_glottis` (ejective or creaky) |
| Coronal place | `anterior` (dental or alveolar), `coronal`, `distributed` (blade or tip) |
| Labial place | `labial` (bilabial or labiodental) |
| Dorsal and vowel | `high` (high vowel, glide or palatal consonant), `low` (low vowel or pharyngealization), `back` (back vowel or dorsal consonant), `round` (lip rounding or labiovelar), `tense` |
| Length | `long` (the mark ː) |
| Extra | `click`, `nasal_vowel` |

The values are hand-curated for each IPA symbol.

The weights in `feats.feature_weights` give the major-class features (syllabic, sonorant, consonantal) the most weight. Each of them weighs eight times as much as the lightest features, such as `strident`, `voice` and `long`.

## `vectorize_phones`

`orthography2ipa.feats.vectorize_phones(phone)` returns the 23 values of a phone, in the order above. A value is `True` when the feature is present, `False` when it is absent and `None` when the feature is not defined for the phone. The function handles diacritics and modifiers such as ⟨ˤ ˞ ː⟩. It raises `ValueError` for a phone that it does not know. The distance functions treat an unknown segment as the neutral vector of 0.5 values.

```python
from orthography2ipa.feats import vectorize_phones

p = vectorize_phones("p")
[p[i] for i in (2, 8, 14, 12, 7)]   # [True, False, True, False, None]
```

The list holds the values of `consonantal`, `voice`, `labial`, `coronal` and `strident`.

## `segment_distance`

`segment_distance(seg_a, seg_b, strict=False)` returns the weighted feature distance between two IPA segments, from 0.0 to 1.0.

```python
from orthography2ipa.distance import segment_distance

segment_distance("p", "p")   # 0.0
round(segment_distance("p", "b"), 4)   # 0.0426
round(segment_distance("p", "f"), 4)   # 0.1702
round(segment_distance("p", "t"), 4)   # 0.2553
round(segment_distance("n", "ŋ"), 4)   # 0.4255
segment_distance("p", "a")   # 1.0
```

A vowel against a consonant always returns 1.0, because the two classes are compared on different feature sets. `feats.phonetic_distance` scores a consonant pair on twice the scale of a vowel pair, and `segment_distance` caps the result at 1.0. An empty segment or `∅` against any other segment returns 1.0.

A segment with a combining mark takes the features of its base and the feature that the mark carries. A tone mark (acute, grave, circumflex, macron, caron and the other tone marks) carries no feature, so `segment_distance("á", "a")` is 0.0. A vowel-quality, tongue-root or phonation mark such as ⟨ ̞ ̝ ̟ ̈ ̆ ̤ ̰⟩ costs one feature at the uniform weight: `round(segment_distance("o̞", "o"), 4)` is 0.072. The syllabic mark U+0329 sets the syllabic feature. A syllabic consonant stays in the consonant class and costs one feature flip against its plain base: `round(segment_distance("m̩", "m"), 4)` is 0.1073. A mark on an unknown base still gives 1.0.

The laminal mark ⟨ ̻⟩ sets the distributed feature and the apical mark ⟨ ̺⟩ clears it. Plain ⟨s z⟩ are not distributed, so the apical mark also adds a cost of 1/16: `segment_distance("s̺", "s")` is 0.0625 and `round(segment_distance("s̻", "s"), 4)` is 0.0426.

An affricate is a stop letter and a fricative letter with the same voicing and the same major place (labial, coronal or dorsal), as in ⟨tʃ t͡ɕ p͡f k͡x⟩. It is a non-continuant segment with a delayed release, with the place of the fricative. A tie bar adds nothing to it, and a mark applies to the whole affricate. Two letters that differ in place, such as ⟨ks⟩, take the merged features of both letters.

The `strict` flag controls unknown segments:

```python
segment_distance("ℵ", "p")                # 1.0
segment_distance("ℵ", "p", strict=True)   # ValueError: Unknown IPA segment: 'ℵ'
```

## `inventory_distance`

`inventory_distance(spec_a, spec_b)` compares the phoneme inventories of two languages. It reads each spec's declared `phonemes`, and it derives the inventory from `graphemes` only for a spec that declares none.

```python
import orthography2ipa
from orthography2ipa.distance import inventory_distance

inventory_distance(orthography2ipa.get("es"), orthography2ipa.get("pt-BR"))
# InventoryDistance(jaccard=0.719, feature=0.069, shared=18/59)
```

| Field | Type | Meaning |
|---|---|---|
| `jaccard` | float | [Jaccard distance](https://en.wikipedia.org/wiki/Jaccard_index) on the raw phoneme sets, 1 - \|A∩B\| / \|A∪B\| |
| `feature_mean` | float | mean of the nearest-phoneme feature distances, averaged over both directions |
| `size_a`, `size_b` | int | the number of phonemes in each language |
| `shared` | int | the number of phonemes in common |

The representation prints `shared` over the larger of the two sizes.

Jaccard measures set overlap. It is 0.0 for identical inventories and 1.0 for no overlap. The feature mean finds, for each phoneme in A, the nearest phoneme in B by feature distance. It averages those distances, does the same from B to A, and takes the mean of the two. So it sees near misses: a language with /θ/ against one with /s/ shows a low feature distance, although the phonemes differ.

## `grapheme_divergence`

`grapheme_divergence(spec_a, spec_b)` measures how differently two languages read the grapheme keys they share. The comparison ignores case.

```python
from orthography2ipa.distance import grapheme_divergence

grapheme_divergence(orthography2ipa.get("es"), orthography2ipa.get("it"))
# GraphemeDivergence(shared=45/87, ipa_dist=0.240, overlap=0.517)

grapheme_divergence(orthography2ipa.get("es"), orthography2ipa.get("ja"))
# GraphemeDivergence(shared=0/366, ipa_dist=1.000, overlap=0.000)
```

| Field | Type | Meaning |
|---|---|---|
| `shared_graphemes` | int | the number of grapheme keys in common |
| `total_graphemes` | int | the number of grapheme keys in the union |
| `mean_ipa_distance` | float | the mean feature distance between the IPA candidates of the shared keys |
| `overlap_ratio` | float | Jaccard similarity of the two key sets |

For each shared key, the function pairs each candidate with its nearest candidate on the other side and averages the distances. Two Latin-script languages can share many keys and still read them very differently, which gives a high `mean_ipa_distance`. A pair with no shared key returns a `mean_ipa_distance` of 1.0.

## `spelling_divergence`

`spelling_divergence(spec_a, spec_b)` measures how differently two orthographies write the same sounds. The reading metric asks whether the same text sounds alike, as ⟨j⟩ is /ʒ/ in Portuguese and /x/ in Spanish. The spelling metric asks whether the same sound is written alike.

The function inverts each grapheme map into `phoneme → {graphemes that write it}`. For each phoneme that both orthographies can spell, it takes the Jaccard distance of the two spelling sets. The result is the mean over the shared phonemes.

```python
from orthography2ipa.distance import spelling_divergence

gl = orthography2ipa.get("gl-ES")                  # RAG norm, /ɲ/ is ⟨ñ⟩
glr = orthography2ipa.get("gl-ES-x-reintegr")   # reintegrationist norm, /ɲ/ is ⟨nh⟩

round(grapheme_divergence(gl, glr).mean_ipa_distance, 4)   # 0.0176
round(spelling_divergence(gl, glr).mean_distance, 4)       # 0.071

sd = spelling_divergence(gl, glr)
sd.shared_phonemes, sd.identical_spellings, sd.disjoint_spellings   # (54, 49, 3)
```

| Field | Meaning |
|---|---|
| `shared_phonemes` | the phonemes both orthographies can spell |
| `total_phonemes` | the union of the two inverted maps |
| `mean_distance` | the mean spelling distance over the shared phonemes, 0.0 when spelled identically |
| `identical_spellings` | the shared phonemes the two spell exactly alike |
| `disjoint_spellings` | the shared phonemes for which they share no spelling |

A pair with no shared phoneme returns a `mean_distance` of 1.0. A silent grapheme, which maps to the empty string, spells no phoneme and adds nothing.

## `allophone_overlap`

`allophone_overlap(spec_a, spec_b)` returns the Jaccard similarity, not a distance, of the two allophone inventories. A value of 1.0 means identical inventories, and 0.0 means no overlap. Two specs with no allophones at all return 1.0.

```python
from orthography2ipa.distance import allophone_overlap

round(allophone_overlap(orthography2ipa.get("es"), orthography2ipa.get("pt")), 4)   # 0.5385
round(allophone_overlap(orthography2ipa.get("es"), orthography2ipa.get("ja")), 4)   # 0.3462
```

## `phonological_distance`

`phonological_distance(spec_a, spec_b, *, w_inventory=0.60, w_allophone=0.40)` is the combined sound distance:

```
combined = w_inventory × inventory.feature_mean + w_allophone × (1 - allophone_sim)
```

```python
from orthography2ipa.distance import phonological_distance

phonological_distance(orthography2ipa.get("la"), orthography2ipa.get("it-IT"))
# PhonologicalDistance(combined=0.266, inv=0.053, allo=0.414, [graph=0.108 not scored])
```

| Field | Type | Meaning |
|---|---|---|
| `inventory` | `InventoryDistance` | the inventory comparison |
| `allophone_sim` | float | the allophone Jaccard similarity |
| `combined` | float | the weighted combination of the two |
| `grapheme` | `GraphemeDivergence` | the reading divergence, reported but not part of `combined` |

The writing system takes no part in `combined`. Hindi in Devanagari and Urdu in the Arabic script have one phonology and two scripts. Serbian in Cyrillic and Croatian in Latin are the same case. A metric that read the spelling would put each pair far apart. A change to a spec's `graphemes` that leaves its `phonemes` alone does not move this number.

For the orthographic side, use `grapheme_divergence`, `spelling_divergence` or `orthographic_distance`. To weigh sound and spelling together, use `weighted_full_distance`, which has a `w_grapheme` term.

## `phoneme_coverage`

`phoneme_coverage(spec_native, spec_target)` is asymmetric. It returns the fraction of the target's phonemes that the native inventory already holds.

```python
from orthography2ipa.distance import phoneme_coverage

es = orthography2ipa.get("es-ES")
pt = orthography2ipa.get("pt-PT")

round(phoneme_coverage(es, pt), 4)   # 0.3103
round(phoneme_coverage(pt, es), 4)   # 0.7826
phoneme_coverage(es, es)   # 1.0
```

A value of 1.0 means the native language covers every target phoneme, and 0.0 means it covers none. A high value predicts an easier transfer for a second-language learner. A target with no phonemes returns 1.0.

## `orthographic_distance`

`orthographic_distance(spec_a, spec_b)` adds a script-type term from `linguatag.script_distance_by_name` to the grapheme divergence. For a same-script pair, the script term is 0.0 and the result is the plain `mean_ipa_distance`. For a cross-script pair, the result is `0.6 × script_distance + 0.4 × mean_ipa_distance`.

```python
from orthography2ipa.distance import orthographic_distance
from linguatag import script_distance_by_name

round(orthographic_distance(gl, glr), 4)               # 0.0176
round(script_distance_by_name("Latin", "Arabic"), 4)   # 0.57
pt_br, ar = orthography2ipa.get("pt-BR"), orthography2ipa.get("ar")
round(orthographic_distance(pt_br, ar), 4)             # 0.742
```

`script_distance_by_name` takes two script names, for example "Latin", not ISO codes. When linguatag does not hold a script name, `orthographic_distance` uses 0.0 for a same-name pair and 0.5 for any other pair.

## `tone_distance`

`tone_distance(spec_a, spec_b)` is the Jaccard distance on the tone inventories. Two languages without tones are 0.0 apart. A language without tones is 1.0 from a tonal one.

## Genealogical, temporal and geographic distance

These three axes read the language catalog of `linguatag`. Each function takes two language codes.

`linguatag.ancestry_similarity(a, b)` returns a similarity from 0.0 to 1.0. It reads the parent tree of the catalog. The deeper in a family the lines of two languages part, the higher the value. [ancestry.md](../specs/ancestry.md#ancestry-similarity) gives the rule.

```python
import linguatag

sim = linguatag.ancestry_similarity
sim("pt-PT", "pt-PT")                                    # 1.0
sim("pt-PT", "pt-PT-x-porto") > sim("pt-PT", "es-ES")    # True
sim("pt-PT", "es-ES") > sim("pt-PT", "ru")               # True
sim("es", "ja")                                          # 0.0
```

For two languages of one family, the relations come in this order, from the highest value to the lowest:

| Relation | Value |
| :--- | :--- |
| The same language | 1.0 |
| A dialect and its standard, or a language and a near ancestor | the highest values below 1.0 |
| Two languages of the same branch, such as two Romance languages | lower than a dialect and its standard |
| Two languages of the same family, in different branches | lower again |

The value of a language and its ancestor falls with each parent step between them. A far ancestor, many steps up the tree, can thus have a lower value than two sister languages.

A pair with no shared ancestor takes the weight of its contact link, such as an adstrate, and 0.0 when it has no link. That weight is outside the order above: a strong contact link can give a higher value than a remote relation in one family.

The exact values belong to `linguatag` and move when its catalog gains a level. The order of the relations in one family is the stable part.

`linguatag.temporal_distance(a, b, reference_year=2025)` compares the attestation periods of the two languages. It returns 1 minus the Jaccard index of the two intervals. A living language runs to `reference_year`. The function returns `None` when either language has no attestation period.

```python
linguatag.temporal_distance("osp", "es-ES")                # 1.0
round(linguatag.temporal_distance("es-ES", "pt-PT"), 4)    # 0.3527
```

`linguatag.geographic_distance(a, b, normalize=True)` returns the [great-circle distance](https://en.wikipedia.org/wiki/Great-circle_distance) between the representative points of the two languages. It returns kilometres when `normalize` is `False`. Otherwise it divides by half the Earth's circumference, the largest distance two points can have.

```python
round(linguatag.geographic_distance("pt-PT", "es-ES", normalize=False), 1)   # 377.8
round(linguatag.geographic_distance("pt-PT", "es-ES"), 4)                    # 0.0189

orthography2ipa.get("ca").location
# Location(latitude=41.453, longitude=1.569, source='glottolog',
#          notes="Glottolog's representative point for Catalan.")
```

A point is a rough proxy for an area, and the error is not uniform. For a dialect anchored to a region, the point is a fair summary. That is where the metric is useful: on a dialect continuum, the order of the points follows the order of the isoglosses. For a widespread macrolanguage, one point is arbitrary. Spanish spans two hemispheres, and its distance to anything says more about the point [Glottolog](https://glottolog.org) chose than about the language. A clade node's point is a computed centroid of its descendants, which is weaker still. Give this axis a low weight, or none, when you compare macrolanguages.

The function returns `None`, not 0.0, when either language has no location. Two languages of unknown position are not neighbours. A caller must handle `None` and not fold it into an average.

## `positional_divergence`

`positional_divergence(spec_a, spec_b)` measures how differently two specs use their [positional overrides](../engine/positional_graphemes.md). It returns 0.0 when neither spec has positional data.

```python
from orthography2ipa.distance import positional_divergence

round(positional_divergence(es, pt), 4)   # 0.9331
positional_divergence(es, es)   # 0.0
```

A grapheme with overrides in only one spec adds 1.0. For a grapheme with overrides in both, each position adds the `segment_distance` of the two first candidates, or 1.0 when only one spec declares that position, divided by the number of positions. The function divides the sum by the number of graphemes with any positional data and caps the result at 1.0.

## `full_distance`

`full_distance(spec_a, spec_b, *, w_phonological=0.60, w_ancestry=0.40)` combines the phonological distance with the ancestry similarity:

```
full = w_phonological × phonological_distance.combined + w_ancestry × (1 - linguatag.ancestry_similarity)
```

```python
from orthography2ipa.distance import full_distance, phonological_distance

sound = phonological_distance(es, pt).combined
ancestry = 1.0 - linguatag.ancestry_similarity(es.code, pt.code)
full_distance(es, pt) == 0.6 * sound + 0.4 * ancestry   # True
```

A lower value means a closer pair. The result does not include the orthography. The ancestry term is `linguatag.ancestry_similarity` of the two codes. `weighted_full_distance` and the `"ancestry"` metric of `pairwise_distances` use the same term.

## `weighted_full_distance`

`weighted_full_distance` is the configurable entry point for every component:

```text
weighted_full_distance(spec_a, spec_b, *, w_inventory=0.25, w_grapheme=0.20,
                       w_allophone=0.15, w_ancestry=0.40, w_temporal=0.0,
                       reference_year=2025)
```

```python
from orthography2ipa.distance import weighted_full_distance

result = weighted_full_distance(es, pt)
result.ancestry == linguatag.ancestry_similarity(es.code, pt.code)   # True
result.weights                                                       # (0.25, 0.2, 0.15, 0.4, 0.0)

only_inventory = weighted_full_distance(es, pt, w_inventory=1.0, w_grapheme=0.0,
                                        w_allophone=0.0, w_ancestry=0.0)
only_inventory.combined == only_inventory.inventory   # True
```

The result is an `orthography2ipa.types.WeightedDistance`:

| Field | Meaning |
|---|---|
| `inventory` | `feature_mean` from `inventory_distance` |
| `grapheme` | `mean_ipa_distance` from `grapheme_divergence` |
| `allophone` | the allophone similarity, higher for more overlap |
| `ancestry` | the ancestry similarity, higher for closer kin |
| `temporal` | the temporal distance, or `None` when a `timespan` is missing |
| `combined` | the weighted distance, from 0.0 to 1.0 |
| `weights` | the tuple `(w_inventory, w_grapheme, w_allophone, w_ancestry, w_temporal)` |

`allophone` and `ancestry` are similarities, and the formula turns them into distances:

```
combined = (w_inventory × inventory + w_grapheme × grapheme + w_allophone × (1 - allophone)
            + w_ancestry × (1 - ancestry) + w_temporal × temporal) / total_weight
```

The weights need not sum to 1.0, because the function divides by their total. When `temporal` is `None`, the temporal weight drops out of the total. The temporal term is off by default (`w_temporal=0.0`).

| Weight | Default | Reason |
|---|---|---|
| `w_inventory` | 0.25 | the phoneme inventory is a strong signal |
| `w_grapheme` | 0.20 | grapheme overlap matters for languages that share a script |
| `w_allophone` | 0.15 | the surface realisations |
| `w_ancestry` | 0.40 | relatedness is the dominant factor |
| `w_temporal` | 0.0 | off unless the caller sets it |

## `pairwise_distances`

`pairwise_distances(specs, metric="combined")` returns a symmetric N×N matrix with zeros on the diagonal. The `metric` values are `"combined"`, `"inventory"`, `"grapheme"`, `"allophone"` and `"ancestry"`. The first four read `phonological_distance` with its default weights. `"ancestry"` uses 1 minus `ancestry_similarity`. Any other value silently falls back to `"combined"`.

```python
from orthography2ipa.distance import pairwise_distances

langs = [orthography2ipa.get(c) for c in ("es", "pt", "it", "fr", "en")]
matrix = pairwise_distances(langs, metric="combined")
[round(d, 3) for d in matrix[0]]   # [0.0, 0.217, 0.265, 0.256, 0.376]
```

The `combined` metric has a narrow range. It gives 0.051 for `pt-BR` against `pt-PT` and 0.407 for `es` against `zh`, rounded. Use the `"ancestry"` metric or `weighted_full_distance` when relatedness matters.

---
[← Revisions and pinning](revisions.md) · [Home](../index.md) · [Known limitations →](known_limitations.md)
