# Compile a spec and run the IR in Python and in Lua

<!-- agent-hint
covers: how to compile one spec to an IR file, run it with the Python interpreter and with the LuaJIT interpreter, and check that both agree
source: `orthography2ipa/ir/compiler.py:compile_spec`, `orthography2ipa/ir/interpreter.py:Interpreter`, `orthography2ipa/ir/interpreter.lua`, `scripts/ir_lua_cli.lua`
generated: no
verify: `luajit scripts/ir_lua_cli.lua pt-PT.ir.json 1 < in.txt`
see: `docs/engine/ir.md`, `docs/ir/o2i-ir-v1.md`, `docs/guide/loom_export.md`
-->

The IR is the compiled form of a spec. The Python interpreter and the Lua interpreter read the same IR document and agree on its output. The Lua interpreter has no host hooks and no lexicon, so it runs no normaliser, plugin rescorer, plugin syllabifier or sentence plugin, no phoneme markup, no per-word confidence and no lattice or candidate view. [plugins.md](../engine/plugins.md) lists what stays in the Python host. This page compiles `pt-PT`, runs the IR in both, and compares the results. You need `luajit` on your path.

## Step 1: compile and run in Python

Save this as `run.py`:

```python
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

Run it from the repository root, with `PYTHONPATH` set to the checkout:

```text
$ python run.py
ɔˈla ˈmũdu
```

The script also writes the IR document and one input line. The Lua interpreter reads text as decimal code points, one text for each line.

## Step 2: run the IR in Lua

`scripts/ir_lua_cli.lua` loads `orthography2ipa/ir/interpreter.lua`. Its second argument is the beam width:

```text
$ luajit scripts/ir_lua_cli.lua pt-PT.ir.json 1 < in.txt
596 712 108 97 32 712 109 361 100 117
lua: 1 texts in <time> s cpu
```

The output line holds the code points of the IPA. The timing line goes to stderr, and its time varies.

## Step 3: compare

Decode the code points:

```text
$ luajit scripts/ir_lua_cli.lua pt-PT.ir.json 1 < in.txt 2>/dev/null | python3 -c "import sys; print(''.join(chr(int(x)) for x in sys.stdin.read().split()))"
ɔˈla ˈmũdu
```

On the compiled IR, both interpreters give `ɔˈla ˈmũdu`. `scripts/ir_lua_parity.py` runs this comparison on a corpus. [loom_export.md](loom_export.md) shows how a voice ships the same IR to loom. The format is in [o2i-ir-v1.md](../ir/o2i-ir-v1.md).

---
[← Choose a language and a lect](lects_and_fallback.md) · [Home](../index.md) · [Lexicons and forced pronunciations →](lexicon.md)
