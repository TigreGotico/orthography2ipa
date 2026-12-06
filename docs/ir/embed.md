# Embed an IR in a host

<!-- agent-hint
covers: how a host program loads an IR and the Lua interpreter and prints IPA, how to write an interpreter in another language in what order, the stage to section map, and what a host provides and never does
source: `docs/ir/examples/compile_ir.py`, `docs/ir/examples/host.lua`, `orthography2ipa/ir/interpreter.lua`, `orthography2ipa/ir/layout.py:SEMANTICS`, `tests/conformance/ir-v1/features.json`
generated: no
verify: `python -m pytest tests/test_ir_docs_examples.py tests/test_docs_examples.py -k "embed or ir_docs"`
see: `docs/ir/o2i-ir-v1.md`, `docs/ir/vectors.md`, `docs/guide/run_ir_in_lua.md`, `docs/ir/host-hooks.md`
-->

This page has two walk-throughs. The first runs an IR in a host program through the Lua interpreter. The second lists what to build when you write an interpreter in another language.

## Run an IR in a host

Compile one language to an IR file, then run a host program that loads `interpreter.lua` and the IR. You need `luajit` and a checkout of the repository. Run both commands from the repository root:

```bash
python docs/ir/examples/compile_ir.py pt-PT pt-PT.ir.json
luajit docs/ir/examples/host.lua orthography2ipa/ir/interpreter.lua pt-PT.ir.json "olá mundo"
```

The host prints the IPA of the text:

```text
ɔˈla ˈmũdu
```

The first command writes the IR of `pt-PT` as one JSON file. The host is `docs/ir/examples/host.lua`:

```lua
-- A host program: luajit host.lua INTERPRETER.lua IR.json TEXT
-- It loads the interpreter and one IR, and prints the IPA of TEXT.
local interpreter_path, ir_path, text = arg[1], arg[2], arg[3]

local f = assert(io.open(ir_path, "rb"))
local json = f:read("*a")
f:close()

local interpreter = dofile(interpreter_path)
local it = interpreter.new(interpreter.json_decode(json))

-- The interpreter reads and writes arrays of code points.
local function to_codepoints(s)
  local cps, i = {}, 1
  while i <= #s do
    local b = s:byte(i)
    local n = b < 0x80 and 1 or b < 0xE0 and 2 or b < 0xF0 and 3 or 4
    local cp = n == 1 and b or b % (2 ^ (7 - n))
    for k = 1, n - 1 do cp = cp * 64 + s:byte(i + k) % 64 end
    cps[#cps + 1] = cp
    i = i + n
  end
  return cps
end

local function from_codepoints(cps)
  local out = {}
  for _, cp in ipairs(cps) do
    local c = cp < 0x80 and string.char(cp)
      or cp < 0x800 and string.char(0xC0 + math.floor(cp / 64), 0x80 + cp % 64)
      or cp < 0x10000 and string.char(0xE0 + math.floor(cp / 4096), 0x80 + math.floor(cp / 64) % 64, 0x80 + cp % 64)
      or string.char(0xF0 + math.floor(cp / 262144), 0x80 + math.floor(cp / 4096) % 64,
                     0x80 + math.floor(cp / 64) % 64, 0x80 + cp % 64)
    out[#out + 1] = c
  end
  return table.concat(out)
end

local beam_width = 1
print(from_codepoints(it:transcribe_cps(to_codepoints(text), beam_width)))
```

The host does four things. It reads the IR file. It loads the interpreter with `dofile`. It builds an interpreter object from the decoded IR. It converts text to code points and back, because the interpreter works on arrays of code points. The IR holds the language, so the host holds no language.

The entry points of `interpreter.lua` that a host uses:

| Call | Input | Output |
| :--- | :--- | :--- |
| `interpreter.json_decode(text)` | the text of an IR file | the IR as a Lua table |
| `interpreter.new(doc, donors)` | the IR table, and the donor interpreters of an IR with a `contact` part | an interpreter object |
| `it:transcribe_cps(cps, width)` | an array of code points and a beam width | the code points of the IPA |
| `it:syllabify_text_cps(cps, mode)` | an array of code points and `written` or `phonological` | the code points of the text with `.` between syllables, then the stressed syllable of each word |
| `it:set_lexicon(entries)` | pairs of word and IPA code point arrays | nothing |

[run_ir_in_lua.md](../guide/run_ir_in_lua.md) keeps the longer walk-through: the command line tool, the comparison with Python on a corpus and the lexicon. [loom_export.md](../guide/loom_export.md) shows the same interpreter inside a loom file.

## What a host provides and what it never does

A host provides these:

- A LuaJIT 2.1 runtime, or a loom host that embeds one.
- The IR, as the text of one JSON file or as a table that it built itself.
- Text as an array of code points, and a beam width. The conformance vectors use width 1.
- Its own number and date expansion. The IR holds none ([why.md](why.md#limits)).

A host never does these:

- It gives the interpreter no network, no file access and no callback. `interpreter.lua` calls no `io` function, no `os` function and no `require`, and the IR holds no code.
- It runs no Python hook. A hook of [host-hooks.md](host-hooks.md) is code of the caller, and the IR does not hold it. A host that needs the behaviour of a hook uses the fragment part that replaces it.
- It does not edit the IR. The revision of the IR names the exact output ([o2i-ir-v1.md, 8.1](o2i-ir-v1.md#81-versions-and-the-revision)).

## Write an interpreter in another language

An interpreter reads one IR document and one text and writes one IPA string. It passes when it gives the expected output of every record of the conformance vectors. Build it in this order:

1. **Decode the document.** The IR is one JSON object. Every string that the interpreter compares or emits is an array of code points, held once in the `strings` table. Every number is an integer in the exact range of an IEEE double ([2.1](o2i-ir-v1.md#21-encoding), [2.2](o2i-ir-v1.md#22-top-level)).
2. **Check the versions and refuse.** The IR has an `ir_version` and a `primitives` table of semantics versions. Ship your own table of the versions that you implement, and refuse an IR that needs another one, with the error text `unsupported primitive version: NAME needs V, this interpreter has W`. [8.3](o2i-ir-v1.md#83-compatibility) states the rule, and the record file `unknown-version.jsonl` tests it. The primitives are in [2.3](o2i-ir-v1.md#23-the-primitive-set), and `layout.SEMANTICS` lists their versions.
3. **Implement the stages in order.** Start with the stages that every language needs: preparation, tokenisation, the beam and the output join. Then add the stages that the IR of a language uses. The table below gives the section of each stage.
4. **Run the vectors after each stage.** A file of the vectors holds one IR and the expected output of its inputs. A record of a language that uses a stage that you have not built fails.
5. **Run the whole corpus.** Your interpreter passes the acceptance test when every record of every file passes.

The stages are the stages of [3.1](o2i-ir-v1.md#31-stage-order-and-host-hooks):

| Stage | Section |
| :--- | :--- |
| S1 prepare | [3.2](o2i-ir-v1.md#32-preparation-s1) |
| S2 group words | [3.11](o2i-ir-v1.md#311-words-punctuation-and-compounds-s2-s10) |
| S2b respell | [3.2.1](o2i-ir-v1.md#321-respell-s2b) |
| S3 override | [3.5](o2i-ir-v1.md#35-overrides-and-grammatical-endings-s3-s8b) |
| S4 tokenise | [3.3](o2i-ir-v1.md#33-tokenisation-candidates-and-the-beam-s4-s6-s8) |
| S5 syllables and stress index | [3.7](o2i-ir-v1.md#37-syllabification-s5-s9f), [3.8](o2i-ir-v1.md#38-stress-s5-s9e-s9f) |
| S6 positional readings | [3.4](o2i-ir-v1.md#34-positional-readings-s6) |
| S7 allophony | [3.6](o2i-ir-v1.md#36-allophony-s7) |
| S8 beam | [3.3](o2i-ir-v1.md#33-tokenisation-candidates-and-the-beam-s4-s6-s8) |
| S8b grammatical endings | [3.5](o2i-ir-v1.md#35-overrides-and-grammatical-endings-s3-s8b) |
| S9 word finalisation | [3.8](o2i-ir-v1.md#38-stress-s5-s9e-s9f), [3.9](o2i-ir-v1.md#39-tone-and-abugida-word-finalisation-s9a-s9c-s9d), [3.12](o2i-ir-v1.md#312-output-s9b-s12-s14) |
| S10 compound stress | [3.11](o2i-ir-v1.md#311-words-punctuation-and-compounds-s2-s10) |
| S11 sandhi | [3.10](o2i-ir-v1.md#310-sandhi-s11-and-dialect-profiles-s13) |
| S12 join | [3.12](o2i-ir-v1.md#312-output-s9b-s12-s14) |
| S13 dialect program | [3.10.2](o2i-ir-v1.md#3102-dialect-profiles) |
| S14 final clean-up | [3.12](o2i-ir-v1.md#312-output-s9b-s12-s14) |

The vectors do not group their records by stage. A `case` record tests the whole pipeline on one input. A `syllables` record and a `syllable_text` record test S5 alone ([vectors.md](vectors.md)). The file `features.json` maps the name of each feature to the first record that needs it, as a file name and the 0-based index of the record among the records after the `ir` line. A feature is a primitive, a field with its own version, or a predicate node:

```python
import json

features = json.load(open("tests/conformance/ir-v1/features.json", encoding="utf-8"))
features["beam"]  # ['ml.jsonl', 4]
features["collapse_geminates"]  # ['gv.jsonl', 1]
```

To find the work that remains, run the vectors and list the files that fail. Then look up the features of the first failing file in `features.json`.

## Check an interpreter

```bash
luajit scripts/ir_lua_conformance.lua tests/conformance/ir-v1/*.jsonl
python -I scripts/gen_ir_vectors.py --check
```

The first command is the Lua runner of the vectors: it prints the passed records of each file and exits with code 1 when one fails. The second command checks that the committed files equal a fresh run of the Python interpreter. [vectors.md](vectors.md) states the record format that your runner reads.

---
[← o2i IR v1](o2i-ir-v1.md) · [Home](../index.md) · [Fragments →](fragments.md)
