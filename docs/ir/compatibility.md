# o2i-IR compatibility

<!-- agent-hint
covers: what the claim "o2i-IR compatible" promises, who may make it, the three checkable requirements, what "experimental" means, the README block, and the libraries that ship fragments
source: `docs/ir/examples/test_parity_shape.py`, `orthography2ipa/ir/compiler.py:merge_fragments`, `orthography2ipa/ir/interpreter.py:Interpreter`, `orthography2ipa/ir/layout.py:SPEC_VERSION`
generated: no
verify: `python -m pytest tests/test_ir_docs_examples.py -k compatibility`
see: `docs/ir/why.md`, `docs/ir/fragments.md`, `docs/ir/o2i-ir-v1.md`, `docs/ir/host-hooks.md`
-->

A library that ships its rules as IR fragments lets a model carry them in one file, with no second program ([why.md](why.md)). This page states what the claim "o2i-IR compatible" promises, and what a library must show before it makes the claim.

## The claim

A library may make the claim when its behaviour ships as IR fragments ([fragments.md](fragments.md)). The claim says three things:

- The fragments of the library merge into the IR of a language.
- The IR gives the same output as the Python path of the library, on the inputs that its parity test names.
- The limits list names each part that the IR does not run, or runs with a different result.

A library with no parity test makes no claim.

## The three requirements

1. **The fragments ship in the package, and one command builds them.** The command writes the fragment files, or prints one. A reader runs it to get the fragment of the installed version.
2. **A parity test exists, and CI runs it.** The test runs the Python path of the library and the IR path on the same inputs, and asserts equal output. The IR path is `ir.interpreter.Interpreter` over an IR that the compiler built with the fragments merged.
3. **A limits list exists.** It names each part of the library that the IR does not run, or runs differently. The list comes from the `unsupported` part of the fragment, or a test checks it. The list is empty only when a parity test shows full parity.

This file is the expected shape of the parity test and of the limits test. A toy library has a word table, a Python function that reads it, and a fragment:

```python
"""The shape of the parity test of a library that ships an o2i IR fragment.

The library here is a word table with a Python function that reads it.
"""
from orthography2ipa import G2P
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter

WORDS = {"wifi": "ˈwifi", "email": "iˈmejl"}
LIMITS = ["plural: the library pluralises a table word, and the IR does not"]
INPUTS = ["wifi", "email", "casa", "mundo", "Wifi"]


def python_path(word: str) -> str:
    """What the library does in Python."""
    return WORDS.get(word.casefold()) or G2P("pt-PT").transcribe(word)


def fragment() -> dict:
    """What the library ships."""
    return {"ir_version": 1, "langs": ["pt-PT"], "words": WORDS, "unsupported": LIMITS}


def test_the_ir_path_gives_the_python_path():
    ir = Interpreter(layout.encode(build_ir("pt-PT", fragments=[fragment()])))
    print("IR spec", ".".join(map(str, layout.SPEC_VERSION)))
    assert [ir.transcribe(word) for word in INPUTS] == [python_path(word) for word in INPUTS]


def test_the_limits_are_the_unsupported_part():
    assert fragment()["unsupported"] == LIMITS
```

The file is `docs/ir/examples/test_parity_shape.py`, and a test of this repository runs it. A real library names its own inputs, such as a gold set, and its own Python path. The parity test of a library prints or asserts the IR spec version that it ran against. `orthography2ipa.ir.layout.SPEC_VERSION` holds that version ([o2i-ir-v1.md, 8.6](o2i-ir-v1.md#86-spec-versions)).

## What "experimental" means

The IR spec is versioned, and it grows by additions only ([8.1](o2i-ir-v1.md#81-versions-and-the-revision) and [8.6](o2i-ir-v1.md#86-spec-versions)). The word "experimental" marks the library side. Its fragments, its parity coverage and its limits list can change between releases of the library. The claim names the IR spec version that the parity test ran against.

## The README block

A library that makes the claim puts this block in its README, with the same wording in each repository:

```markdown
## o2i IR

**Experimental.** <name> is [o2i-IR compatible](https://github.com/TigreGotico/orthography2ipa/blob/dev/docs/ir/compatibility.md): its rules ship as IR fragments, and a parity test compares its Python output with the IR output.

Tested with IR spec <1.N>.

Build the fragments: `<one command>`

Limits:
- <each part that the IR does not run, or runs with a different result>
```

The block holds no copy of the IR description. The link carries it. The `Tested with` line holds the version that the parity test ran against.

## Libraries that ship fragments

The table lists what each repository holds on its `dev` branch. A column "README claim" says whether the README carries the block above.

| Library | Fragments that ship | Build command | Parity test | Limits | README claim |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [silabificador](https://github.com/TigreGotico/silabificador) | `syllable` tables of the written splitter | `python scripts/loom_fragment.py OUT.json` | Yes: `tests/test_loom_fragment.py` runs the IR with the fragment and compares its syllables with `syllabify` on the words of the gold sample | `unsupported` names `STRESSED-IU-UI` and `UNSTRESSED-IU`. A strict `xfail` test lists the hiatus words that differ | no |
| [silabificador](https://github.com/TigreGotico/silabificador) | `stress` keys, in `fragments/stress.json` | `python scripts/stress_fragment.py` | No: `tests/test_stress_export.py` reads the fragment with its own reader, `tests/stress_reader.py`, and does not run `Interpreter`. The compiler refuses the file: `fragment 0 stress: a stress part needs langs` ([silabificador issue 143](https://github.com/TigreGotico/silabificador/issues/143)) | Strict `xfail` tests list the classes of words that no key expresses, and `docs/stress_export.md` names the key that each one needs | no |
| [bifonia](https://github.com/TigreGotico/bifonia) | a `respell` fragment of the dominant reading of each homograph | `python -m bifonia.respell` | Partial: `tests/test_respell_export.py` compares `Interpreter.respell` with `respell.apply`, the Python application of the same fragment. It does not compare the contextual path of bifonia | the `unsupported` part, built from `UNSUPPORTED`: the context rules, the homographs with no stable reading and the readings that take no mark | no |

No README of these libraries carries the block. A library adds it when its parity test covers the claim that the block makes.

---
[← Fragments](fragments.md) · [Home](../index.md) · [Conformance vectors →](vectors.md)
