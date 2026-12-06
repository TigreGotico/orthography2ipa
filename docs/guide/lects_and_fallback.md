# Choose a language and a lect

<!-- agent-hint
covers: how a code picks a spec, the order of the lookup, what happens when no spec has the exact code, junk names, and how to find out that a spec is a stub
source: `orthography2ipa/registry.py:_resolve_code`, `orthography2ipa/g2p.py:G2P`, `orthography2ipa/exceptions.py`
generated: no
verify: `PYTHONPATH=$PWD python -m pytest tests/test_docs_examples.py -k lects_and_fallback`
see: `docs/reference/registry.md`, `docs/specs/quality_tiers.md`
-->

A language code names one spec. A regional or local variety (a lect) has its own spec, whose code adds a region or a `-x-` private-use name, such as `pt-BR` or `pt-PT-x-algarve`. When no spec has the exact code, the registry picks the nearest spec without a warning, and `resolves_exactly(code)` tells you that it guessed. Only an unknown private-use name gives a warning (`UnknownVariantWarning`). This page shows eight tags and what each one gives, then explains the order of the lookup.

## Eight tags, eight results

`resolve` returns the code of the spec. `resolves_exactly` tells you whether the registry guessed. `get(code).quality` gives the tier of the spec:

```python
import warnings
import orthography2ipa as o2i

for code in ["pt-BR", "en-GB.sources", "ar-Latn-FR", "pga-Arab-SA", "dhd-Arab", "hr-Cyrl", "mwr", "aaa"]:
    resolved = o2i.resolve(code)
    try:
        tier = o2i.get(code).quality.value
    except KeyError:
        tier = "no spec"
    print(f"{code:14} -> {resolved:20} exact={o2i.resolves_exactly(code)!s:5} {tier}")
```

```text
pt-BR          -> pt-BR                exact=True  production
en-GB.sources  -> en-GB                exact=False research
ar-Latn-FR     -> ar-Latn-x-buckwalt   exact=False research
pga-Arab-SA    -> ar                   exact=False research
dhd-Arab       -> mve                  exact=False stub
hr-Cyrl        -> hr-Cyrl              exact=False no spec
mwr            -> mwr                  exact=True  stub
aaa            -> aaa                  exact=True  stub
```

Read the rows one at a time:

- `pt-BR` has a spec with that exact code. Nothing is guessed.
- `en-GB.sources` is not a valid BCP 47 tag. The registry does not clean it, so the nearest-code step finds `en-GB`.
- `ar-Latn-FR` names a Latin transliteration of Arabic with a region that no spec has. The nearest spec in Latin script is `ar-Latn-x-buckwalt`.
- `pga-Arab-SA` names Juba Arabic in Arabic script. The `pga` spec reads Latin script, so the registry goes up to the macrolanguage `ar`.
- `dhd-Arab` names Dhundari in Arabic script. `dhd` is a member of the macrolanguage `mwr`, and `mve` is the nearest spec that reads Arabic script. That spec is a `stub`.
- `hr-Cyrl` names Croatian in Cyrillic script. The `hr` spec reads Latin script, and the language distance data puts Croatian and Serbian too far apart to guess. The code stays as it is, and `get` raises `KeyError`.
- `mwr` and `aaa` have exact specs, but both are stubs with no grapheme table. An exact match says nothing about quality.

`G2P` builds a transcriber from a code. It resolves the code in the same way, and `is_stub` says whether the spec has no grapheme table:

```python
for code in ["en-NZ", "mwr"]:
    g2p = o2i.G2P(code)
    print(code, g2p.spec.code, g2p.is_stub)
```

```text
en-NZ en-GB False
mwr mwr True
```

## The order of the lookup

`get`, `resolve` and `G2P` use one function, and the first step that names a registered spec wins:

```mermaid
flowchart TD
    A[code] --> B{alias table or<br/>exact spec code?}
    B -- yes --> Z[spec]
    B -- no --> C{same code<br/>without regard to case,<br/>or after standardization?}
    C -- yes --> Z
    C -- no --> D{script dropped<br/>or private-use<br/>script dropped?}
    D -- yes --> Z
    D -- no --> E{bare language:<br/>spec of its default region?}
    E -- yes --> Z
    E -- no --> S{strict=True?}
    S -- yes --> K[KeyError]
    S -- no --> F{spec of the<br/>own language<br/>near enough?}
    F -- yes --> N[nearest spec,<br/>UnknownVariantWarning<br/>for a private-use name]
    F -- no --> G{spec of the same<br/>language that reads<br/>the script?}
    G -- yes --> N
    G -- no --> H{spec of the<br/>macrolanguage?}
    H -- yes --> N
    H -- no --> I{any spec near enough?}
    I -- yes --> N
    I -- no --> U[code unchanged,<br/>get raises KeyError]
```

1. The alias table, then an exact spec code. The table holds ISO 639-3 codes and private-use tags.
2. The same code without regard to case, then the standardized form of a valid tag.
3. The tag with its script subtag dropped, when the dropped script is the likely script of the rest of the tag. So `apc-Arab-SY` gives `apc-SY`.
4. For a bare language code, the spec of its default region, so `pt` gives `pt-PT`. A region table gives a curated default (`ar-SA` gives `ars-SA`), and for French a region tag reads the default region (`fr-SN` gives `fr-FR`). These count as exact: they run before the `strict` cut, so `get(code, strict=True)` accepts them.
5. The nearest spec among the codes of the tag's own language, with script and region taken into account. So `en-NZ` gives `en-GB`.
6. A spec of the same language that reads the requested script.
7. A spec of the macrolanguage that holds the requested language.
8. The nearest spec among all codes. When nothing is near enough, the code stays as it is.

`strict=True` skips steps 5 to 8. [registry.md](../reference/registry.md#code-resolution) holds the full text of each step, with the special cases for Arabic and Bosnian.

## Fallback to a spec that you did not ask for

A private-use name that no spec has gives the nearest spec and a warning:

```python
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    print(o2i.resolve("pt-x-typo"), "|", w[0].message)
```

```text
pt-PT | unknown variant subtag 'typo' in 'pt-x-typo'; using 'pt-PT' instead
```

Pass `strict=True` to `get` when a guess is not acceptable. It raises `KeyError` for a code that only steps 5 to 8 can resolve:

```python
try:
    o2i.get("en-NZ", strict=True)
except KeyError:
    print("no exact spec")
```

```text
no exact spec
```

`strict=True` refuses only those steps. The alias table, case folding and the default region of a bare tag still resolve, because each of them names a spec on purpose:

```python
print(o2i.get("pt", strict=True).code)
```

```text
pt-PT
```

## Junk names

A name that is not a valid language tag can still resolve. `en-GB.sources` is not a valid tag, the registry does not clean it, and the nearest-code step still finds `en-GB`. A name with no near spec comes back unchanged, and `get` and `G2P` raise `KeyError`:

```python
for junk in ["en-GB.sources", "zzzz", "not a tag", ""]:
    print(repr(junk), o2i.resolve(junk), o2i.resolves_exactly(junk))
    try:
        o2i.G2P(junk)
    except KeyError:
        print("  KeyError")
```

```text
'en-GB.sources' en-GB False
'zzzz' zzzz False
  KeyError
'not a tag' not a tag False
  KeyError
''  False
  KeyError
```

The two region defaults of step 4 resolve exactly, and `strict=True` accepts them:

```python
for code in ["ar-SA", "fr-SN"]:
    print(code, o2i.resolve(code), o2i.resolves_exactly(code), o2i.get(code, strict=True).code)
```

```text
ar-SA ars-SA True ars-SA
fr-SN fr-FR True fr-FR
```

## Pick a lect

The lect changes the output:

```python
print(o2i.transcribe("olá mundo", "pt-PT"))
print(o2i.transcribe("olá mundo", "pt-BR"))
```

```text
ɔˈla ˈmũdu
oˈla ˈmũdu
```

List the lects of a language with a prefix filter on `available_codes()`:

```python
print([c for c in o2i.available_codes() if c.startswith("pt-PT-x")][:4])
```

```text
['pt-PT-x-acores', 'pt-PT-x-alentejo', 'pt-PT-x-alfena', 'pt-PT-x-algarve']
```

## Dialect transforms

`apply_transform(ipa, profile, ortho=None, debias=True, allophone_weights=None)` turns a standard pt-PT IPA string into one dialect profile of Cintra (1971). `profile` is a key of `DIALECT_PROFILES`, such as `"transmontano"` or `"rionorese"`, and an unknown key raises `KeyError`. `ortho` is the source spelling, which settles context-sensitive rules such as the origin of a sibilant and the ⟨ou⟩ diphthong. With `debias=True`, a profile that has `requires_debiasing=True` first runs `debias_lisbon`. Pass `debias=False` for input that is already neutral.

eSpeak-NG and most Portuguese phonemizers target the Lisbon norm. `debias_lisbon(ipa, ortho=None)` corrects these systematic biases before a dialect rule runs:

| Rule | Change |
| :--- | :--- |
| DB1 | `ɐj` becomes `ej`, because Lisbon lowers /ej/ |
| DB2 | `o` becomes `ow` when `ortho` holds ⟨ou⟩, because Lisbon monophthongizes /ow/ |
| DB3 | Over-reduction of `ɨ` is flagged and not applied, because it is too context-sensitive |
| DB4, DB5, DB6 | `β ð ɣ` become `b d ɡ`, which normalizes allophonic spirantization |
| DB6b | `ɫ` becomes `l`, which normalizes coda velarization |
| DB7 | `ʁ` stays, because the Lisbon uvular is also standard |

`load_clup_profile(region, clup_csv)` reads the CLUP allophone analysis. It matches `region` as a case-insensitive substring and returns `None` when the region is absent. Otherwise it returns weight keys for `allophone_weights`. The flags are 1.0 when the region shows the allophone and 0.0 when it does not: `retroflex_sibilant`, `uvular_trill` (ʀ), `voiceless_uvular` (χ), `retroflex_tap` (ɽ), `retroflex_lateral` (ɭ), `aspiration` and `insular_vowel_shift` (front-rounded or open-back vowels). The ratios are `vowel_reduction_ratio` ([ɨ] over all vowels), `spirantization_rate`, `devoicing_rate` (each over all IPA characters), `retroflex_sibilant_rate` and `aspiration_rate`. When `allophone_weights` is given, the de-biasing of spirants (DB4 to DB6) is skipped if `spirantization_rate` is above 0.02, because that region does spirantize.

## Check the quality of a spec first

The `quality` tier of a spec and the warning of `transcribe` are two separate things. `StubSpecWarning` and an empty string happen only when the resolved spec has no grapheme table at all. A spec that has the tier `stub` but inherits a table transcribes with no warning.

A spec with no table gives an empty string and the warning:

```python
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    print(repr(o2i.transcribe("abc", "aaa")), w[0].category.__name__)
```

```text
'' StubSpecWarning
```

A stub spec that inherits a table transcribes, and nothing warns:

```python
c = "aeb-x-judeo"
print(o2i.get(c).quality.value, o2i.resolves_exactly(c))
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    print(repr(o2i.transcribe("كتاب", c)), len(w))
```

```text
stub True
'ˈktɛːb' 0
```

So read `get(code).quality` before you depend on a language: the absence of a warning does not mean that the rules were checked. Call `resolves_exactly(code)` to learn whether the code you asked for is the spec you got. The tiers and their bars are in [quality_tiers.md](../specs/quality_tiers.md).

---
[← Getting Started](getting_started.md) · [Home](../index.md) · [Compile a spec and run the IR in Python and in Lua →](run_ir_in_lua.md)
