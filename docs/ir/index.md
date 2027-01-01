# The o2i IR

<!-- agent-hint
covers: what the IR is, the reading order of the IR pages and guides, the data flow from spec to IPA, the fragment merge, and the headline figures of the conformance vectors
source: `orthography2ipa/ir/compiler.py:compile_spec`, `orthography2ipa/ir/compiler.py:_FRAGMENT_PARTS`, `orthography2ipa/ir/interpreter.py:Interpreter`, `orthography2ipa/ir/interpreter.lua`, `orthography2ipa/export_to_loom.py:export_to_loom`, `scripts/ir_doc_figures.py`
generated: the figures table between the `figures` markers and `docs/ir/ir_figures.json` (`scripts/ir_doc_figures.py`)
verify: `python3 scripts/ir_doc_figures.py --check`
see: `docs/ir/why.md`, `docs/ir/o2i-ir-v1.md`, `docs/ir/embed.md`, `docs/engine/ir.md`
-->

The IR is the compiled form of a language spec: one JSON document that holds everything a language needs to turn text into IPA. Two interpreters read it and give the same output, byte for byte. One is Python and one is Lua. Because the IR is data and each interpreter is one file, a host can embed it anywhere that runs one of them.

- A compiler turns a cited spec, and optional fragments of a library, into one IR document.
- An interpreter runs the IR on text. It holds no language, so a new language or a new library adds data and no code.
- A loom model file carries the Lua interpreter and the IR, so a voice ships with its phonemizer. [why.md](why.md) gives the reasons.

## Reading order

| Page | Read it to |
| :--- | :--- |
| [why.md](why.md) | Learn why the IR exists and what a bundled phonemizer gains |
| [index.md](index.md) | See the data flow and the figures (this page) |
| [engine/ir.md](../engine/ir.md) | Follow one word through the compiler and the interpreter |
| [o2i-ir-v1.md](o2i-ir-v1.md) | Read the normative format, the stages and the versioning rules |
| [embed.md](embed.md) | Run an IR in a host program, or write an interpreter in another language |
| [guide/run_ir_in_lua.md](../guide/run_ir_in_lua.md) | Compile a spec and compare Python with Lua on texts and corpora |
| [fragments.md](fragments.md) | Ship the tables of a library as a fragment |
| [compatibility.md](compatibility.md) | Learn what "o2i-IR compatible" promises and what a library must show |
| [vectors.md](vectors.md) | Read the format of the conformance vector files, the acceptance test of an interpreter |
| [host-hooks.md](host-hooks.md) | Learn which host hooks the IR does not hold |
| [guide/loom_export.md](../guide/loom_export.md) | Write the phonemizer of a voice into one loom GGUF |

The folder `docs/ir/examples/` holds the scripts that [embed.md](embed.md) and [fragments.md](fragments.md) run.

## From spec to IPA

The compiler reads one spec with its inheritance chain, merges the fragments in scope, and writes the IR. Both interpreters read the same IR. The loom export writes the IR and `interpreter.lua` into one GGUF file.

```mermaid
flowchart LR
    spec["spec JSON<br/>orthography2ipa/data"] --> compiler["compiler<br/>ir/compiler.py"]
    fragments["fragments<br/>of a library"] --> compiler
    compiler --> ir["IR document<br/>JSON"]
    ir --> py["Python interpreter<br/>ir/interpreter.py"]
    ir --> lua["Lua interpreter<br/>ir/interpreter.lua"]
    py --> ipa(["IPA"])
    lua --> ipa
    ir --> export["export_to_loom"]
    lua --> export
    export --> gguf["loom GGUF<br/>one file"]
    gguf --> host["loom host<br/>runs the Lua interpreter"]
    host --> ipa
```

## The fragment merge

A fragment is a JSON object with an `ir_version` and any of eleven parts. The compiler checks every fragment and merges the parts of the fragments in scope. The diagram shows where each part lands in the IR. [fragments.md](fragments.md) has one example for each part.

```mermaid
flowchart LR
    frag["fragment"] --> version["ir_version<br/>must equal the IR"]
    frag --> langs["langs<br/>scope: the codes that resolve to the engine code"]
    frag --> words["words"] --> irwords["IR word.words"]
    frag --> sandhi["sandhi"] --> irsandhi["IR sandhi<br/>after the rules of the spec"]
    frag --> syllable["syllable"] --> irsyllable["IR syllable"]
    frag --> stress["stress<br/>needs langs"] --> irstress["IR stress and syllable<br/>keys replace the spec keys"]
    frag --> allophony["allophony<br/>needs langs"] --> irallophony["IR allophony<br/>between the rules of the spec"]
    frag --> composition["composition<br/>needs langs"] --> ircomposition["IR composition"]
    frag --> respell["respell"] --> irrespell["IR respell"]
    frag --> contact["contact"] --> ircontact["IR contact<br/>and donor IRs"]
    frag --> unsupported["unsupported"] --> gguf["no IR field<br/>GGUF field loom.phonemizer.unsupported"]
```

## Headline figures

The conformance vectors are the acceptance test of every interpreter ([vectors.md](vectors.md)). `scripts/ir_doc_figures.py` reads them, the file `benchmarks/loom_parity.json` and the size of `interpreter.lua`, and writes this table and `docs/ir/ir_figures.json`. A test compares both with a fresh read. The size of an IR is the length in bytes of its compact JSON in the vector file, without the `source` key.

<!-- figures:start -->
| Measure | Value |
| :--- | ---: |
| Conformance vector files | 160 |
| Features that the vectors cover | 122 |
| Output cases (`case` records) | 6,262 |
| Syllable records (`syllables` and `syllable_text`) | 162 |
| `interpreter.lua`, in bytes | 170,862 |
| IR of pt-PT, in bytes | 288,037 |
| IR of pt-BR, in bytes | 195,244 |
| IR of es-CO, in bytes | 108,737 |
| IR of fr-FR, in bytes | 208,441 |
| IR of it-IT, in bytes | 165,134 |
<!-- figures:end -->

The loom parity result is on [why.md](why.md#advantages-of-the-bundle).

---
[← Why a compiled IR](why.md) · [Home](../index.md) · [o2i IR v1 →](o2i-ir-v1.md)
