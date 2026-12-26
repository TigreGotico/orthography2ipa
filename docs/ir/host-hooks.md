# Host hooks of the IR

<!-- agent-hint
covers: the host hooks H0 to H3, H5 and H7, the lexicon (H4) that the export writes as a word table, and the syllables hook, what each does, who uses it in the TigreGotico repos, which fragment part replaces it, and the export guard
source: orthography2ipa/export_to_loom.py:host_hooks, orthography2ipa/ir/interpreter.py:Hooks, docs/ir/o2i-ir-v1.md section 3.1
generated: no
verify: .venv312/bin/python -m pytest tests/test_export_host_hooks.py tests/test_export_lexicon_words.py
see: docs/ir/o2i-ir-v1.md, docs/ir/fragments.md, docs/ir/why.md, docs/guide/loom_export.md, docs/engine/plugins.md
-->

A host hook is code that the caller of an engine runs inside the transcription. The compiled IR holds no hook, so the Lua interpreter in a loom bundle runs none. An engine with a hook and a bundle of its language give different output.

[why.md](why.md#limits) says why a bundle holds no hook. [fragments.md](fragments.md) shows the parts that replace them.

## The export refuses a hook

The command `python -m orthography2ipa.export_to_loom` exports by language code. It carries no engine, so it cannot see a hook. `export_engine(engine, out_path)` exports the language of one `G2P` engine, with the fragments of its pipeline, and it raises `HostHooksError` when the engine has a hook. The message lists each hook with its number and name:

```python
>>> from orthography2ipa import G2P, Pipeline
>>> from orthography2ipa.export_to_loom import export_engine
>>> export_engine(G2P("ar", pipeline=Pipeline(rescore=(DropSchwa(),))), "ar.gguf")
HostHooksError: a loom bundle carries no host hook, and these engines have some: ar H5 rescore: DropSchwa. Move the behaviour into a plugin fragment, or pass allow_host_hooks=True to export without it
```

`allow_host_hooks=True` exports anyway. The bundle then lists each dropped hook in the GGUF field `loom.phonemizer.dropped_host_hooks`, and the returned metadata lists them under `dropped_host_hooks`. A bundle of an engine with no hook has no such field and is byte-equal to `export_to_loom([code], out_path)`. `host_hooks(engine)` returns the same list for one engine.

The lexicon of an engine (H4, `Pipeline.lexicon`) is not a hook for the export. The export writes its entries as the `words` table of the language, as a plugin fragment with the scope of the engine. The table ranks before the fragment words of the pipeline, the spec exceptions and the rules. The exception of a cliticless word comes before all of them. This is the order of the lexicon, so the Lua interpreter and the Python engine give the same output. A key must be lowercase NFC, and `ValueError` stops the export for a key that is not. Two engines of one language must have the same lexicon. The Python and Lua outputs are the same for `Pipeline(lexicon=...)`. The deprecated process-wide `register_lexicon` is not exported.

The bundle holds the IR of the registry spec with default compile options. `export_engine` raises `ValueError` for an engine with a caller spec or with a non-default `dialect_profile`, `apply_stress`, `apply_allophony`, `apply_sandhi`, `expand_allophones` or `expose_ambiguous_endings`. `export_to_loom(langs, ..., engines=[...])` applies the same hook guard to several engines. It raises `ValueError` for an engine whose language is not in `langs`.

## The hooks

The stage order is in section 3.1 of [o2i-ir-v1.md](o2i-ir-v1.md). The column "Users" counts the places in our repos that set the hook, outside tests. The commands are at the end of this page.

| Hook | What it does | Users outside orthography2ipa | Fragment part that replaces it |
| :--- | :--- | :--- | :--- |
| H0 | Splits `<phoneme>` markup into plain runs and forced words | none: the markup is part of the input | none: input syntax, not engine state |
| H1 `Pipeline.expand` | Writes out one plain run before the engine prepares it | tugaphone `lattice_core.py` (1) | `respell` for a spelling rewrite; none yet for number or date expansion |
| H2 `Pipeline.mark` | Adds marks to the whole sentence | tugaphone `lattice_core.py` (1) | none yet |
| H3 `normalizer=`, declared `normalize` plugins | Rewrites the text of a run before the engine prepares it | euskaphone `lattice_core.py` (1); arbtok entry point `orthography2ipa.normalize` (1) | `respell` for a spelling rewrite; none yet for diacritization |
| H4 `Pipeline.lexicon` | Gives the IPA of a whole word before the rules run | tugaphone `lattice_core.py` (1); o2i-lexicons entry points `lexicons` and `lexicon_patches` (6 lines) | `words` (the export writes it) |
| H5 `Pipeline.rescore`, declared `rescore` plugins | Re-costs the candidates of a word before the allophone rules | arbtok entry point `orthography2ipa.rescore` (1) | none yet |
| H7 `Pipeline.sandhi`, declared `sandhi` plugins | Changes the IPA between words | arbtok entry point `orthography2ipa.sandhi` (1) | `sandhi` for rules of the spec kind; none yet for the rest |
| S5 `Pipeline.syllabifier` | Replaces the written syllable splitter | none | `syllable` |

The `syllables` hook has no H-number. Its stage is S5. udarnik and markovphone set no hook.

## The work list

A row with "none yet" in the last column is behaviour that the IR cannot hold. Each one needs a new primitive or fragment part before its plugin exports without a hook. The rows with a part name need the plugin to ship that part: the plugin then exports a fragment, and the hook goes.

## Commands that give the counts

The commands count lines in `*.py` files, without virtual environments, build folders and worktrees. `hookgrep` is this loop over `orthography2ipa`, `arbtok`, `euskaphone`, `udarnik`, `markovphone`, `o2i-lexicons` and `tugaphone`:

```
grep -rnE "<pattern>" <repo> --include=*.py --exclude-dir=.venv --exclude-dir=.venv312 --exclude-dir=.worktrees --exclude-dir=.claude --exclude-dir=build --exclude-dir=.git
```

The patterns are `Pipeline\(`, `expand=`, `mark=`, `normalizer=`, `lexicon=`, `syllabifier=`, `rescore=|rescorer=` and `sandhi=`. The entry points are in the `pyproject.toml` files: `grep -n "orthography2ipa\." <repo>/pyproject.toml`.

---
[← Conformance vectors](vectors.md) · [Home](../index.md) · [Architecture →](../engine/architecture.md)
