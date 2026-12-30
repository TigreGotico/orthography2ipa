# Why a compiled IR

<!-- agent-hint
covers: the problem that the IR solves, what loom is, the advantages of a phonemizer bundled inside a model file with the proof of each, the same argument for a satellite library, and the limits
source: `orthography2ipa/export_to_loom.py`, `orthography2ipa/ir/layout.py:spec_revision`, `scripts/check_engine_agnostic.py`, `benchmarks/loom_parity.json`, `scripts/ir_doc_figures.py`
generated: the parity table between the `parity` markers (`scripts/ir_doc_figures.py`)
verify: `python3 scripts/ir_doc_figures.py --check`
see: `docs/ir/index.md`, `docs/ir/compatibility.md`, `docs/guide/loom_export.md`, `docs/ir/host-hooks.md`
-->

This page says why the IR exists and what a model gains when the phonemizer travels inside its file. It is the first page of the IR set. [index.md](index.md) lists the other pages.

## The problem

A voice, or any model that takes phonemes as input, needs a phonemizer. A phonemizer is usually a separate program. It has its own runtime, its own dependencies and its own data. Someone writes it again for each host that runs the model: a Python package for a server, a port for a phone, a port for a small board.

Each copy can drift from the others. A model learns the phonemes that one copy gives. When another copy gives other phonemes, the model hears input that it never saw.

## What loom is

[loom.cpp](https://github.com/loom-ai-org/loom.cpp) is a small inference engine for speech, audio and language models. Each model is one GGUF file that carries its weights, its graphs and the script that drives them, so the engine hardcodes no model. The post [loom.cpp: AI on a $20 computer](https://huggingface.co/blog/fdemelo/loom-cpp-ai-on-a-20-dollars-computer) tells the story of the engine.

A phoneme voice can carry its phonemizer in the same file. The compiled IR is that phonemizer: a data document and one small interpreter, `interpreter.lua`. [loom_export.md](../guide/loom_export.md) shows how to write the file.

## Advantages of the bundle

Each row names a claim and the place where you can check it.

| Advantage | Why it holds | Where to check it |
| :--- | :--- | :--- |
| One file to ship | The file holds the Lua interpreter, the IR of each language and the metadata of the phonemizer: its languages, its phoneme sets, its donor languages, its limits and its identity. A voice file holds its weights and graphs too. The host needs no phonemizer package, no Python and no data file beside it | [loom_export.md](../guide/loom_export.md), the table of GGUF keys |
| The model and its rules cannot drift | The file records the revision of each IR: a SHA-256 over the manifest of primitive versions and the canonical IR. The revision moves when the output can move | [o2i-ir-v1.md, 8.1](o2i-ir-v1.md#81-versions-and-the-revision), `orthography2ipa.ir.layout.spec_revision` |
| One implementation, no hand port | The rules are data. The interpreters hold no language, script or phoneme class, and a script refuses a violation | `python3 -I scripts/check_engine_agnostic.py`, rule 16 of `AGENTS.md` |
| Equal output on each host | Every interpreter must give the recorded output of the Python interpreter on every conformance vector, and the loom host is measured against Python (the table below) | [vectors.md](vectors.md), `benchmarks/loom_parity.json` |
| The rules of an older release | `--rev` compiles the spec data of a git tag or commit, so a voice keeps the rules of its training run | [loom_export.md, step 3](../guide/loom_export.md#step-3-pin-the-spec-data-of-the-training-run) |
| A closed set of operations in a Lua state of its own | The IR is data for a fixed set of primitives, and an interpreter refuses an unknown primitive version. loom runs the script in its own Lua state, without `io` and `os` | [o2i-ir-v1.md, 8.3](o2i-ir-v1.md#83-compatibility), [loom_export.md, step 4](../guide/loom_export.md#step-4-run-it-in-loom), [ADR-145 of loom.cpp](https://github.com/loom-ai-org/loom.cpp/blob/main/docs/adrs/adr-145-a-phoneme-voice-carries-its-rule-based-phonemizer.md) |
| Small | The interpreter and the IR sizes of five languages are in the table of [index.md](index.md#headline-figures) | `scripts/ir_doc_figures.py` |

The parity run compares the loom host with the Python package.

<!-- parity:start -->
![The loom host gives the output of the Python package on each of the 6,307 vector cases and 6,369 gold sentences that the run compared; it skipped 57 vector cases.](../img/loom_parity.png)

`docs/img/plot_loom_parity.py` makes this figure from `benchmarks/loom_parity.json`, and the table has the same numbers:

| Set | Compared | Identical | Skipped |
| :--- | ---: | ---: | ---: |
| Conformance vectors, output cases (151 files) | 6,307 | 6,307 | 57 |
| Conformance vectors, error cases | 1 | 1 | 0 |
| Gold sentences (188 lects) | 6,369 | 6,369 | 0 |

The table is one recorded run: orthography2ipa 7.138.0a1 and loom.cpp commit `4ef50a3f4`, on the 151 vector files of that version. The vector set of this revision has 159 files, and some of them are not in the run. The Python and Lua interpreters of this revision are checked on every file ([vectors.md](vectors.md)).

The run skipped 36 syllable cases, because a loom host does not call the splitter. It skipped 1 vector file with 21 cases, because that file needs donor interpreters and the loom host of the run did not read `loom.phonemizer.donors`.
<!-- parity:end -->

## The same argument for a satellite library

A library that is not o2i can ship its tables in the same file. It writes them as a fragment: a small JSON document that the compiler merges into the IR of a language ([fragments.md](fragments.md)). The fragment then travels with the model, and the host needs no copy of the library.

A part of the library that stays in Python brings back the separate program. The library therefore lists in its fragment each part that the IR does not run. [compatibility.md](compatibility.md) states what a library must show before it calls itself o2i-IR compatible.

## Limits

- The host hooks do not travel. A bundle carries no rescorer, no plugin syllabifier, no markup step and no lexicon function. The lexicon of an engine is a table, and it travels as the IR `words` table. The export refuses an engine that has one. [host-hooks.md](host-hooks.md) lists each hook and the fragment part that replaces it.
- The IR does not expand numbers or dates. A caller expands them before the phonemizer.
- The Lua interpreter offers no lattice view, no phoneme markup and no per-word confidence ([run_ir_in_lua.md](../guide/run_ir_in_lua.md)).

---
[← Public API stability](../reference/api_stability.md) · [Home](../index.md) · [The o2i IR →](index.md)
