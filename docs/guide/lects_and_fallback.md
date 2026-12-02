# Choose a language and a lect

<!-- agent-hint
covers: how a code picks a spec, what happens when no spec has the exact code, and how to find out that a spec is a stub
source: `orthography2ipa/registry.py`, `orthography2ipa/g2p.py:G2P`, `orthography2ipa/exceptions.py`
generated: no
verify: `PYTHONPATH=$PWD python -c "import orthography2ipa as o; print(o.resolve('en-NZ'))"`
see: `docs/reference/registry.md`, `docs/specs/quality_tiers.md`
-->

A language code names one spec. A regional or local variety (a lect) has its own spec, whose code adds a region or a `-x-` private-use name, such as `pt-BR` or `pt-PT-x-algarve`. When no spec has the exact code, the registry picks the nearest spec and tells you.

## See which spec a code gives

`resolve` returns the code of the spec. `resolves_exactly` tells you whether the registry guessed:

```python
import warnings
import orthography2ipa as o2i

for code in ["pt", "pt-BR", "en-NZ", "ar-FR"]:
    print(code, "->", o2i.resolve(code), o2i.resolves_exactly(code))
# pt -> pt-PT True
# pt-BR -> pt-BR True
# en-NZ -> en-GB False
# ar-FR -> ar False
```

A bare language code goes to the spec of its default region, so `pt` gives `pt-PT`. A code with no spec goes to the nearest spec, so `en-NZ` gives `en-GB`. The full steps are in [registry.md](../reference/registry.md#code-resolution).

## Fallback to a spec that you did not ask for

A private-use name that no spec has gives the nearest spec and a warning:

```python
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    print(o2i.resolve("pt-x-typo"), "|", w[0].message)
# pt-PT | unknown variant subtag 'typo' in 'pt-x-typo'; using 'pt-PT' instead
```

Pass `strict=True` to `get` when a guess is not acceptable. It raises `KeyError` for a code that only the nearest-language step can resolve:

```python
try:
    o2i.get("en-NZ", strict=True)
except KeyError:
    print("no exact spec")
# no exact spec
```

`strict=True` refuses only the nearest-language step. The alias table, case folding and the default region of a bare tag still resolve, because each of them names a spec on purpose:

```python
print(o2i.get("pt", strict=True).code)
# pt-PT
```

## Pick a lect

The lect changes the output:

```python
print(o2i.transcribe("olá mundo", "pt-PT"))
print(o2i.transcribe("olá mundo", "pt-BR"))
# ɔˈla ˈmũdu
# oˈla ˈmũdu
```

List the lects of a language with a prefix filter on `available_codes()`:

```python
print([c for c in o2i.available_codes() if c.startswith("pt-PT-x")][:4])
# ['pt-PT-x-acores', 'pt-PT-x-alentejo', 'pt-PT-x-alfena', 'pt-PT-x-algarve']
```

## Check the quality of a spec first

The `quality` tier of a spec and the warning of `transcribe` are two separate things. `StubSpecWarning` and an empty string happen only when the resolved spec has no grapheme table at all. A spec that has the tier `stub` but inherits a table transcribes with no warning.

A spec with no table gives an empty string and the warning:

```python
print(o2i.get("pt-PT").quality.value, o2i.get("aaa").quality.value)
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    print(repr(o2i.transcribe("abc", "aaa")), w[0].category.__name__)
# research stub
# '' StubSpecWarning
```

A stub spec that inherits a table transcribes, and nothing warns:

```python
c = "aeb-x-judeo"
print(o2i.get(c).quality.value, o2i.resolves_exactly(c))
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    print(repr(o2i.transcribe("كتاب", c)), len(w))
# stub True
# 'ˈktɛːb' 0
```

So read `get(code).quality` before you depend on a language: the absence of a warning does not mean that the rules were checked. Call `resolves_exactly(code)` to learn whether the code you asked for is the spec you got. The tiers and their bars are in [quality_tiers.md](../specs/quality_tiers.md).

---
[← Getting Started](getting_started.md) · [Home](../index.md) · [Compile a spec and run the IR in Python and in Lua →](run_ir_in_lua.md)
