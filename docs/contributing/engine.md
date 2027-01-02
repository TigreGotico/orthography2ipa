# Engine changes

<!-- agent-hint
covers: the rules for a change to the engine code and the review gate that each such change passes
source: orthography2ipa/*.py, orthography2ipa/ir/, orthography2ipa/revision.py:ENGINE_MODULES, scripts/check_engine_agnostic.py
generated: no
verify: `PYTHONPATH=$PWD python -m pytest tests/test_docs_prose.py "tests/test_docs_hint_sources.py::test_hint_sources_exist[docs/contributing/engine.md]"`
see: docs/engine/architecture.md, docs/contributing/behaviour_is_data.md, docs/reference/api_stability.md
-->

This page gives the rules for a change to the engine, the Python code in
`orthography2ipa/`, and the review gate that every such change passes.
[architecture.md](../engine/architecture.md) describes how the engine works
and holds the module map.

## The engine is language-agnostic

No language name, script name or language code may drive a branch in
`orthography2ipa/*.py`. A spec may not carry logic either. If a language
needs a behaviour that the engine cannot express, add a generic capability,
such as a context class or a rule field. Then use it from the data.
Never special-case the language in code, and never fake the capability by
enumerating data.

Tag resolution in `registry.py` is the one exception. It maps a tag to a
spec before any transcription runs, and holds named fallbacks: `fr` regions
without a spec read as the motherland variety, a Bosnian Cyrillic tag reads
as `bs`, and an Arabic region that no Arabic spec names reads as `ar`.

The same rule holds in the IR, with one difference. The compiler in `orthography2ipa/ir/compiler.py` may hold a table of language facts, because it writes data. The interpreters may not, and `scripts/check_engine_agnostic.py` refuses a language code, a script name or a family name in them. [behaviour_is_data.md](behaviour_is_data.md) gives the rules for the IR and the checks.

A closed set in engine code is allowed only when it is a cross-linguistic
class with a citation at the constant. The transparent-suffix graphemes in
`positional.py` are an example: the set holds ⟨s⟩ and ⟨x⟩, the French plural
and agreement markers, and its comment cites Tranel,
[*The Sounds of French*](https://doi.org/10.1017/CBO9780511620645) (1987), §3.

## Accuracy outranks the score

A benchmark number is evidence, never a justification. If an enumeration, a
hack or a special case improves a score, it is still wrong, and it is still
removed. The score is allowed to drop. Removing a violation changes output,
and that change is the violation being undone. Ask "is this how the language
works?" and "can the architecture express it?". Do not ask whether the change
lowers PER.

## Compare the readings before and after a refactoring

`scripts/snapshot_readings.py` reads 26,000 words in 26 languages and 1,800 sentences in six varieties. Write one file before the change and one after it, with the same `o2i-lexicons` installed:

```bash
PYTHONPATH=$PWD python scripts/snapshot_readings.py write before.tsv
PYTHONPATH=$PWD python scripts/snapshot_readings.py write after.tsv
PYTHONPATH=$PWD python scripts/snapshot_readings.py compare before.tsv after.tsv
```

`compare` prints each reading that differs and exits 1 when there is one. `write` compiles every spec again, because a cached spec can hide a change of the compiler.

The set does not cover every spec or every rule field. Tone rules and inherent vowels, for example, occur in none of its languages. The [conformance vectors](../ir/vectors.md) hold cases for more fields, so run `python -I scripts/gen_ir_vectors.py --check` too.

## Add a capability

1. Add the capability as a language-neutral predicate or rule field, such as
   a `followed_by` class in `vowels.py` or `allophony.py`.
2. Add the field in four places: the dataclass and its docstring in
   `types.py`, the validation in `schema.py`, the parse in `json_loader.py`
   and the user documentation in
   [`SCHEMA.md`](../../orthography2ipa/data/SCHEMA.md).
3. Adopt the field in the specs that needed it. Delete the enumeration that
   stood in for it.
4. Add engine tests, and add a case to the family test file of each spec
   that adopts the field.

`json_loader.py` builds each rule from an explicit key list. A field absent
from that list is dropped when the spec loads, and the rule then matches on
its other conditions alone. Nothing warns. The tests in
`tests/test_allophone_rules.py::TestOffsetContext` pin the offset fields for
this reason. `tests/test_schema_documents_loader_keys.py` fails when the
loader reads a key that `SCHEMA.md` does not name.

## Plugins are steps, not engines

A package can supply a step of the pipeline. A caller passes the step to
one engine in a `Pipeline` field: `expand` and `mark` prepare the text,
`syllabifier` splits a word into syllables, `rescore` re-costs the lattice
and `sandhi` acts between words. The stress step takes no plugin, because
the stress rules of the spec place the stress. The
[pluggable steps](../engine/architecture.md#pluggable-steps) give the
contract of each step. A downstream engine
such as [arbtok](https://github.com/TigreGotico/arbtok) or
[tugaphone](https://github.com/TigreGotico/tugaphone) is built on this
library, not plugged into it
([downstream engines](../engine/architecture.md#downstream-engines)).

## The review gate for engine code

Every pull request that touches `orthography2ipa/*.py` answers to these
points before it merges. A review that skips them is incomplete.

1. One concept, one place. A new rule condition is one field, checked in one
   place in the match loop, and documented in one docstring. If a behaviour
   needs two cooperating helper predicates, merge them into one named
   function with one documented contract first.
2. Additions mirror an existing pattern. A positive condition mirrors its
   negative twin (`followed_by_grapheme` and `followed_by_grapheme_not`). A
   new stress value extends the existing conditional. A new shape of code is
   an architecture change: name it in the pull request and justify it.
3. No language names in engine code.
4. Flat beats clever. The match loop is a flat sequence of independent
   condition checks. Keep it so: no nested dispatch, no metaprogramming, and
   no condition that reads another condition's result.
5. A new field lands in the four places listed above, or it does not land.
6. Leave it cleaner. If the diff touches a function that already has a smell,
   such as three cooperating predicates, a boolean parameter that flips the
   meaning, or a conditional longer than 20 lines, clean it or name the smell
   in the pull request.

No linter or type checker runs in CI. The code uses
`from __future__ import annotations` and typed dataclasses, and new code
follows that style.

---
[← Board regeneration](board.md) · [Home](../index.md) · [Behaviour is data →](behaviour_is_data.md)
