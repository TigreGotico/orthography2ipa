# Compile a spec and run the IR in Python and in Lua

<!-- agent-hint
covers: how to compile one spec to an IR file, run it with the Python interpreter and with the LuaJIT interpreter, compare both, and run the conformance and parity tools
source: `orthography2ipa/ir/compiler.py:compile_spec`, `orthography2ipa/ir/interpreter.py:Interpreter`, `orthography2ipa/ir/interpreter.lua`, `scripts/ir_lua_cli.lua`, `scripts/ir_lua_conformance.lua`, `scripts/ir_lua_parity.py`
generated: no
verify: `luajit scripts/ir_lua_conformance.lua tests/conformance/ir-v1/*.jsonl`
see: `docs/engine/ir.md`, `docs/ir/o2i-ir-v1.md`, `docs/guide/loom_export.md`
-->

The IR is the compiled form of a spec. The Python interpreter and the Lua interpreter read the same IR document and agree on its output. This page compiles `pt-PT`, runs the IR in both interpreters and compares the results. You need `luajit` on your path, and you run every command from the repository root.

The Lua interpreter has no host hooks. It runs no normaliser, plugin rescorer, plugin syllabifier or sentence plugin, and it gives no phoneme markup, no per-word confidence and no lattice or candidate view. [plugins.md](../engine/plugins.md) lists what stays in the Python host.

The compiled IR of a language holds no lexicon unless a fragment brings a `words` table. The Lua interpreter starts with an empty run-time lexicon, and the host adds entries at run time with `set_lexicon`, as step 6 shows. The export to loom writes the lexicon of an engine as the `words` table of the IR. It stops with `HostHooksError` for an engine with any other host hook, unless the caller passes `allow_host_hooks=True`. The exported file then lists the dropped hooks and holds no markup or confidence ([host-hooks.md](../ir/host-hooks.md)).

The Python blocks on this page use the fence `py`, so the test of the examples does not run them. They write files into the current directory.

## Step 1: compile and run in Python

Save this as `run.py`:

```py
import json
from orthography2ipa.ir.compiler import compile_spec
from orthography2ipa.ir.interpreter import Interpreter

doc = compile_spec("pt-PT")
with open("pt-PT.ir.json", "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False)
print(Interpreter(doc).transcribe("olá mundo"))
with open("in.txt", "w") as f:
    f.write(" ".join(str(ord(c)) for c in "olá mundo") + "\n")
```

Run it with `PYTHONPATH` set to the checkout:

```text
$ python run.py
ɔˈla ˈmũdu
```

The script also writes the IR document (about 240,000 bytes for `pt-PT`) and one input line. The Lua interpreter reads text as decimal code points, one text for each line.

## Step 2: run the IR in Lua

`scripts/ir_lua_cli.lua` loads `orthography2ipa/ir/interpreter.lua`. Its second argument is the beam width:

```text
$ luajit scripts/ir_lua_cli.lua pt-PT.ir.json 1 < in.txt
596 712 108 97 32 712 109 361 100 117
lua: 1 texts in 0.006 s cpu
```

The output line holds the code points of the IPA. The timing line goes to stderr, and its time varies. Decode the code points:

```text
$ luajit scripts/ir_lua_cli.lua pt-PT.ir.json 1 < in.txt 2>/dev/null | python3 -c "import sys; print(''.join(chr(int(x)) for x in sys.stdin.read().split()))"
ɔˈla ˈmũdu
```

The word `syllables` in place of the width makes the interpreter split the text. The line holds the code points of the text with `.` between syllables, then `|`, then the 0-based stressed syllable of each word:

```text
$ luajit scripts/ir_lua_cli.lua pt-PT.ir.json syllables < in.txt 2>/dev/null
111 46 108 225 32 109 117 110 46 100 111 | 1 0
```

Decoded, the line is `o.lá mun.do | 1 0`. The command `orthography2ipa syllables pt-PT "olá mundo"` prints the same split from Python ([command_line.md](command_line.md)).

## Step 3: compare on three texts

Save this as `compare.py`. It runs the three texts through both interpreters and prints one line for each:

```py
import json
import subprocess
from orthography2ipa.ir.interpreter import Interpreter

with open("pt-PT.ir.json", encoding="utf-8") as f:
    interp = Interpreter(json.load(f))
texts = ["olá mundo", "bom dia", "obrigado"]
lines = "".join(" ".join(str(ord(c)) for c in t) + "\n" for t in texts)
run = subprocess.run(["luajit", "scripts/ir_lua_cli.lua", "pt-PT.ir.json", "1"],
                     input=lines, capture_output=True, text=True, check=True)
for text, line in zip(texts, run.stdout.splitlines()):
    lua = "".join(chr(int(x)) for x in line.split())
    py = interp.transcribe(text)
    print(f"{text:10} python={py} lua={lua} same={py == lua}")
```

```text
$ python compare.py
olá mundo  python=ɔˈla ˈmũdu lua=ɔˈla ˈmũdu same=True
bom dia    python=ˈbõ ˈdiɐ lua=ˈbõ ˈdiɐ same=True
obrigado   python=ɔbɾiˈɡadu lua=ɔbɾiˈɡadu same=True
```

## Step 4: run the conformance records

The conformance records in `tests/conformance/ir-v1/` hold one file for each spec, lect or dialect profile ([vectors.md](../ir/vectors.md)). The Lua tool checks every record against the expected output. The counts in the last line change when the files change:

```text
$ luajit scripts/ir_lua_conformance.lua tests/conformance/ir-v1/*.jsonl
...
total: files 153, N in 6435, N pass 6435, N fail 0
```

`python -m pytest tests/test_ir_conformance.py` runs the same records through the Python interpreter and the Lua interpreter. `python -I scripts/gen_ir_vectors.py --check` compares the record files with a fresh run.

## Step 5: compare on a corpus

`scripts/ir_lua_parity.py` compiles the IR once, runs each text through both interpreters, and prints N in, N out, N identical, the mismatches and the speed of each side:

```text
python -I scripts/ir_lua_parity.py --lang pt-PT --corpus FILE
python -I scripts/ir_lua_parity.py --dialect-corpus tests/data/ep_dialect_sentences.csv
python -I scripts/ir_lua_parity.py --gold-langs --gold-cache DIR --lang kab
python -I scripts/ir_lua_parity.py --fuzz
```

With a file of the three texts of step 3, one for each line, the first command prints:

```text
$ python -I scripts/ir_lua_parity.py --lang pt-PT --corpus corpus.txt
pt-PT: N in 3, N out 3, N identical 3, mismatches 0 (errors py 0 lua 0; python 488 texts/s, lua 200 texts/s)
```

The speeds vary with the machine and its load. The first command reads one text for each line of `FILE`. The tool runs with an empty lexicon. [loom_export.md](loom_export.md) shows how a voice ships the same IR to loom. The format is in [o2i-ir-v1.md](../ir/o2i-ir-v1.md).

## Step 6: add a lexicon entry

`set_lexicon` takes a list of pairs. Each pair holds the code points of a word and the code points of its IPA. The interpreter NFC-normalises the word to make the key, so give the word in lowercase: the lookup uses the lowercase form of each text word. A later pair replaces an earlier pair with the same key. The lookup runs after the `exceptions` of the spec and before the fragment words, and a hit replaces the rules for that word. Save this as `lex.lua`:

```lua
local M = dofile("orthography2ipa/ir/interpreter.lua")
local f = assert(io.open(arg[1], "rb"))
local it = M.new(M.json_decode(f:read("*a")))
f:close()
local text = {111, 108, 225, 32, 109, 117, 110, 100, 111}  -- olá mundo
print(table.concat(it:transcribe_cps(text, 1), " "))
it:set_lexicon({{{109, 117, 110, 100, 111}, {712, 109, 117, 331, 100, 111}}})  -- mundo -> ˈmuŋdo
print(table.concat(it:transcribe_cps(text, 1), " "))
```

Run it from the repository root with the IR file of step 1. Each line holds code points. The first line is the output of the rules, and the second line is the output with the entry:

```text
$ luajit lex.lua pt-PT.ir.json
596 712 108 97 32 712 109 361 100 117
596 712 108 97 32 712 109 117 331 100 111
```

Decoded, the lines are `ɔˈla ˈmũdu` and `ɔˈla ˈmuŋdo`. In a loom bundle, the script of the export defines `set_lexicon(lang, entries)` with the same pairs. The ruleset does not hold the entries, so the host calls it.

---
[← Choose a language and a lect](lects_and_fallback.md) · [Home](../index.md) · [Use the command line →](command_line.md)
