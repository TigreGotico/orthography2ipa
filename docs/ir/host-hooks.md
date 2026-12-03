# Host hooks of the IR

<!-- agent-hint
covers: the host hooks H0 to H7 and the syllables hook, what each does, who uses it in the TigreGotico repos, which fragment part replaces it, and the export guard
source: orthography2ipa/export_to_loom.py:host_hooks, orthography2ipa/ir/interpreter.py:Hooks, docs/ir/o2i-ir-v1.md section 3.1
generated: no
verify: .venv312/bin/python -m pytest tests/test_export_host_hooks.py
see: docs/ir/o2i-ir-v1.md, docs/guide/loom_export.md, docs/engine/plugins.md
-->

A host hook is code that the caller of an engine runs inside the transcription. The compiled IR holds no hook, so the Lua interpreter in a loom bundle runs none. An engine with a hook and a bundle of its language give different output.

## The export refuses a hook

`export_to_loom` takes the engines that the bundle stands for in `engines`. It raises `HostHooksError` when one of them has a hook. The message lists each hook with its number and name:

```
a loom bundle carries no host hook, and these engines have some: ar H5 rescore: DropSchwa. ...
```

`allow_host_hooks=True` exports anyway. The bundle then lists each dropped hook in the GGUF field `loom.phonemizer.dropped_host_hooks`, and the returned metadata lists them under `dropped_host_hooks`. A bundle of engines with no hook has no such field and is byte-equal to the bundle of the language codes alone. `host_hooks(engine)` returns the same list for one engine.

## The hooks

The stage order is in section 3.1 of [o2i-ir-v1.md](o2i-ir-v1.md). The column "Users" counts the places in our repos that set the hook, outside tests. The commands are at the end of this page.

| Hook | What it does | Users outside orthography2ipa | Fragment part that replaces it |
| :--- | :--- | :--- | :--- |
| H0 | Splits `<phoneme>` markup into plain runs and forced words | none: the markup is part of the input | none: input syntax, not engine state |
| H1 `Pipeline.expand` | Writes out one plain run before the engine prepares it | tugaphone `lattice_core.py` (1) | `respell` for a spelling rewrite; none yet for number or date expansion |
| H2 `Pipeline.mark` | Adds marks to the whole sentence | tugaphone `lattice_core.py` (1) | none yet |
| H3 `normalizer=`, declared `normalize` plugins | Rewrites the text of a run before the engine prepares it | euskaphone `lattice_core.py` (1); arbtok entry point `orthography2ipa.normalize` (1) | `respell` for a spelling rewrite; none yet for diacritization |
| H4 `Pipeline.lexicon` | Gives the IPA of a whole word before the rules run | tugaphone `lattice_core.py` (1); o2i-lexicons entry points `lexicons` and `lexicon_patches` (6 lines) | `words` |
| H5 `Pipeline.rescore`, declared `rescore` plugins | Re-costs the candidates of a word before the allophone rules | arbtok entry point `orthography2ipa.rescore` (1) | none yet |
| H6 `sentence_rescorer=` | Re-costs a whole sentence after the sandhi rules | none | none yet |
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

The patterns are `Pipeline\(`, `expand=`, `mark=`, `normalizer=`, `lexicon=`, `syllabifier=`, `rescore=|rescorer=`, `sentence_rescorer=` and `sandhi=`. The entry points are in the `pyproject.toml` files: `grep -n "orthography2ipa\." <repo>/pyproject.toml`.
