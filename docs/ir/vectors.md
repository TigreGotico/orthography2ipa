# Conformance vectors

<!-- agent-hint
covers: where the IR conformance vector files are, the fields of each record, the record kinds, how an interpreter treats an error record, how to regenerate and check the files, and how another interpreter runs them
source: `scripts/gen_ir_vectors.py`, `tests/test_ir_conformance.py`, `scripts/ir_lua_conformance.lua`
generated: no
verify: `python -I scripts/gen_ir_vectors.py --check`
see: `docs/ir/o2i-ir-v1.md`, `docs/ir/embed.md`, `docs/guide/run_ir_in_lua.md`, `docs/guide/loom_export.md`
-->

A conformance vector file holds one IR and the expected output of that IR for a list of inputs. The Python interpreter writes the expected output. An interpreter in another language passes when it gives that output for every record. [o2i-ir-v1.md](o2i-ir-v1.md#84-conformance-vectors) states the rules for the corpus and the targeted cases. This page states the file format. [embed.md](embed.md) says how to use the files as the acceptance test of an interpreter in another language.

## Where the files are

`tests/conformance/ir-v1/` holds one `<stem>.jsonl` file for each spec, lect, dialect profile and fragment variant, and `features.json`. A stem is a language code, `<code>@<profile>` for a dialect profile, or a name such as `pt-PT-syllable` for an IR that carries a plugin fragment. Each file embeds its IR, so a spec change does not change a file until you regenerate it.

## One file

A file is JSON Lines: one JSON object for each line, with a `kind` field. The order of the lines is fixed:

1. Zero or more `donor` lines, for an IR with a `contact` part.
2. One `ir` line.
3. Zero or more `syllables` lines.
4. The `case` lines. The last one has an empty input.
5. Zero or more `syllable_text` lines.

A text is an array of decimal code points, so a runner needs no UTF-8 decoder.

## Records

| Kind | Field | Type | Meaning |
| :--- | :--- | :--- | :--- |
| `ir` | `lang` | string | The code of the spec that the IR was compiled from |
| `ir` | `revision` | string | `sha256:` and the hex digest of the IR (`spec_revision`) |
| `ir` | `ir` | object | The IR document, without its `source` key |
| `donor` | `lang` | string | The code of the donor language of a contact entry |
| `donor` | `ir` | object | The IR document of the donor |
| `donor` | `words` | array of pairs | The `donor_words`: each pair is a word and its IPA, both code point arrays |
| `case` | `input` | array of integers | The text to transcribe |
| `case` | `expect` | array of integers | The IPA that the interpreter gives at beam width 1 |
| `case` | `expect_error` | string | Replaces `expect` in an error record: a text that the error message must contain |
| `syllables` | `input` | array of integers | One word |
| `syllables` | `expect` | array of arrays | The written syllables of the word, each a code point array |
| `syllable_text` | `input` | array of integers | A text |
| `syllable_text` | `expect` | array of integers | The text with `.` between the written syllables of each word |
| `syllable_text` | `stressed` | array of integers | The 0-based stressed syllable of each word, -1 for no stress |
| `syllable_text` | `mode` | string | `written` or `phonological`. A record with no `mode` uses `written` |

The `donor` lines come first because the interpreter reads the donors when it loads the `ir` line. A `case` record has either `expect` or `expect_error`, never both.

## The error record

A record with `expect_error` passes when the interpreter raises an error whose message starts with the `expect_error` text. The Python test checks the start of the message. The Lua runner searches the message for the text. No runner compares the name of the error class. When the interpreter refuses the `ir` line, the error counts as the error of each record of the file that follows.

`unknown-version.jsonl` is the file of the error record. It holds the IR of `cop` with one primitive version raised by one, and one record with an empty `input` that expects `unsupported primitive version`.

## Run the files

An interpreter loads the `ir` line, then runs each record of the file against it:

- `case`: transcribe `input` at beam width 1, and compare the code points with `expect`.
- `syllables`: split `input` into its written syllables, and compare the list with `expect`.
- `syllable_text`: syllabify `input` in `mode`, and compare the text with `expect` and the stress list with `stressed`.

An interpreter passes when every record gives the expected output. Two runners are in the repository:

```bash
python -m pytest tests/test_ir_conformance.py
luajit scripts/ir_lua_conformance.lua tests/conformance/ir-v1/*.jsonl
```

The first command runs the Python interpreter and the Lua interpreter. The second prints the count of passed records for each file, then the total, and exits with code 1 when a record fails. [loom_export.md](../guide/loom_export.md#check-loom-against-python) shows the run on a loom host.

## Regenerate and check

```bash
python -I scripts/gen_ir_vectors.py --write
python -I scripts/gen_ir_vectors.py --check
python -I scripts/gen_ir_vectors.py --write --lang de-DE
```

The first command writes every file. `--check` compiles and transcribes in memory, compares the result with the files on disk, prints `STALE <file>` for each difference, and exits with code 1 when one exists. Each command prints the counts of specs, files and cases after it compiles and before it writes or compares. `--lang` writes the file of one stem and keeps the targeted cases that `features.json` names for it. Only a full run chooses a targeted case.

`features.json` maps the name of each IR feature to the file and the 0-based index, among the records after the `ir` line, of the first record that needs it.

---
[← o2i-IR compatibility](compatibility.md) · [Home](../index.md) · [Host hooks of the IR →](host-hooks.md)
