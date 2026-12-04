"""Export compiled o2i IRs as one self-contained loom GGUF.

The file carries one compiled IR (docs/ir/o2i-ir-v1.md) per requested
language and the Lua interpreter that runs it. Nothing else of the spec data
goes in: the compiler has already resolved inheritance, so the IR of a
language is its whole closure. A voice exports the languages it was trained
with, and ``rev`` compiles them from the spec data of that git ref, so the
file keeps the rules that produced its training phonemes.

The file is a loom phonemizer of kind ``lua``. ``loom.phonemizer.script`` is
the interpreter, and ``loom.phonemizer.data.<lang>`` is the IR JSON of each
language. loom passes only numbers between host and script; ``lang`` is a
0-based index into ``loom.text.languages``:

* the host defines ``phonemizer_data(lang) -> string``, and the script calls it
  the first time it needs a language;
* ``phonemize(codepoints, lang) -> ipa, unmapped`` returns the IPA and the
  codepoints that the transcription drops (``Interpreter.unmapped``);
* ``syllables(codepoints, lang[, mode]) -> codepoints, stressed, dropped``
  returns the text with "." between the syllables of each word, the 0-based
  stressed syllable of each word (-1: no stress), and the dropped codepoints
  as ``phonemize`` gives them (``Interpreter.syllabify_text``). *mode* is
  "written" (the default: car.ro, pas.so) or "phonological" (ca.rro, the
  syllables of the transcription);
* a language with a ``contact`` part (docs/ir/o2i-ir-v1.md, 3.5.1) reads
  its loanwords with a donor IR. ``loom.phonemizer.donors`` lists the donor
  codes, and ``loom.phonemizer.data.<donor>`` holds each donor IR. The
  ``lang`` of ``phonemizer_data`` counts the languages first, then the donors
  in list order. A donor is not in ``loom.text.languages``, and the script
  refuses to phonemize with it. The script holds the index and the
  ``donor_words`` of each donor;
* ``set_lexicon(lang, entries)`` merges ``{word codepoints, ipa codepoints}``
  pairs into the run-time lexicon of the language. The ruleset does not cover
  it, so the host records it.

    python -m orthography2ipa.export_to_loom --langs pt-PT,kab --out X.gguf [--rev REF] [--fragment PATH ...]

A fragment is a JSON file of plugin data (docs/ir/o2i-ir-v1.md, 3.5). The export
merges each ``--fragment`` into the IR of each language in its scope and records the sha256
of each fragment in the ruleset through each IR revision. The names that the fragments list as
``unsupported`` go to ``loom.phonemizer.unsupported``: the rules the plugin still runs as a host hook.

Python callers use :func:`export_to_loom`, which returns the metadata it writes.

A G2P engine can carry host hooks (docs/ir/o2i-ir-v1.md, 3.1), and a bundle
holds none. ``engines`` names the engines whose pipelines the bundle must
stand for: the export raises :class:`HostHooksError` when one has a hook, and
``allow_host_hooks=True`` exports anyway and records the dropped hooks in
``loom.phonemizer.dropped_host_hooks`` (docs/ir/host-hooks.md).
"""
import argparse
import json
from importlib import resources
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from orthography2ipa.g2p import G2P
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir, contact_entries, fragment_digest, fragment_unsupported
from orthography2ipa.registry import resolve
from orthography2ipa.version import VERSION_STR

ARCHITECTURE = "o2i"
INTERPRETER = "interpreter.lua"

# loom refuses a file with no graph and no tensors; a rules-only model needs
# both checks relaxed upstream, so the export carries one inert graph and one
# marker tensor until then.
_INERT_TOPOLOGY = {
    "version": 1,
    "inputs": [],
    "nodes": [],
    "output": "o2i.ruleset",
}


class HostHooksError(ValueError):
    """An engine to export has host hooks, which a bundle cannot carry."""


def host_hooks(engine: G2P) -> List[str]:
    """The non-empty host hooks of *engine* as ``"H5 rescore: name"`` strings, in stage order.

    The ``syllables`` hook has no H-number (docs/ir/o2i-ir-v1.md, 3.7.5) and
    reads ``"S5 syllables: name"``. H0 is the markup of the input, which an
    engine does not hold.
    """
    pipeline, stages = engine.pipeline, engine._stage_plugins
    found = []
    if pipeline.expand is not None:
        found.append(("H1", "expand", _label(pipeline.expand)))
    if pipeline.mark is not None:
        found.append(("H2", "mark", _label(pipeline.mark)))
    normalizers = ([engine.normalizer] if engine.normalizer is not None else []) + stages.get("normalize")
    found += [("H3", "normalize", _label(n)) for n in normalizers]
    if pipeline.lexicon:
        found.append(("H4", "lexicon", f"{len(pipeline.lexicon)} entries"))
    if pipeline.syllabifier is not None:
        found.append(("S5", "syllables", _label(pipeline.syllabifier)))
    found += [("H5", "rescore", _label(r)) for r in engine._host_rescorers]
    found += [("H6", "sentence rescore", _label(r)) for r in engine._sentence_rescorers]
    sandhi = [pipeline.sandhi] if pipeline.sandhi is not None else stages.get("sandhi")
    found += [("H7", "sandhi", _label(p)) for p in sandhi]
    return [f"{h} {stage}: {name}" for h, stage, name in found]


def _label(hook) -> str:
    return getattr(hook, "__qualname__", None) or type(hook).__qualname__


def compile_irs(codes: List[str], rev: Optional[str] = None,
                fragments: Sequence[dict] = ()) -> Dict[str, dict]:
    """The canonical IR document of each code, compiled at spec data ``rev``
    with the plugin *fragments* merged in."""
    return {code: layout.encode(build_ir(code, rev, fragments=fragments)) for code in codes}


def compile_donors(irs: Dict[str, dict], rev: Optional[str] = None,
                   fragments: Sequence[dict] = ()) -> Dict[str, Tuple[dict, Dict[str, str]]]:
    """The canonical IR document and the ``donor_words`` of each donor that the
    ``contact`` parts of *irs* name, in the order of first use.

    Raises:
        ValueError: two contact parts give one donor different ``donor_words``.
    """
    donors: Dict[str, Tuple[dict, Dict[str, str]]] = {}
    for doc in irs.values():
        ir = layout.decode(doc)
        if not ir.get("contact"):
            continue
        for entry, (donor_ir, words) in contact_entries(fragments, ir["lang"], ir, rev):
            donor = entry["donor"]
            if donor in donors and donors[donor][1] != words:
                raise ValueError(f"export_to_loom: donor {donor} has two different donor_words tables")
            donors.setdefault(donor, (layout.encode(donor_ir), words))
    return donors


def check_donors(langs: List[str], donors: List[str]) -> None:
    """Refuse a donor that is also a language, as a loom host does at load.
    The donor table is a dict of compiled IRs, so a duplicate or a donor with no IR cannot occur."""
    for code in donors:
        if code in langs:
            raise ValueError(f"export_to_loom: donor {code} is also an exported language")


def revisions(irs: Dict[str, dict]) -> Dict[str, str]:
    return {code: layout.spec_revision(layout.decode(doc)) for code, doc in irs.items()}


_DRIVER = """
local M = (function()
%s
end)()
local LANGUAGES = %d
local DONORS = {%s}
local engines = {}
local donors
local function load(index)
  local doc = phonemizer_data(index)
  if doc == nil then error("no IR for language index " .. tostring(index)) end
  return M.json_decode(doc)
end
local function donor_table()
  if donors then return donors end
  donors = {}
  for _, d in ipairs(DONORS) do
    local words = {}
    for _, p in ipairs(d.words) do words[M.from_cps(p[1])] = M.from_cps(p[2]) end
    donors[M.from_cps(d.code)] = {M.new(load(d.index)), words}
  end
  return donors
end
local function engine(lang)
  local it = engines[lang]
  if not it then
    if lang >= LANGUAGES then error("language index " .. tostring(lang) .. " is a donor") end
    it = M.new(load(lang), donor_table())
    engines[lang] = it
  end
  return it
end
function phonemize(cps, lang)
  local it = engine(lang)
  return it:transcribe_cps(cps, 1), it:unmapped_cps(cps)
end
function set_lexicon(lang, entries)
  engine(lang):set_lexicon(entries)
end
function syllables(cps, lang, mode)
  local it = engine(lang)
  local text, stressed = it:syllabify_text_cps(cps, mode)
  return text, stressed, it:unmapped_cps(cps)
end
"""


def _cps(text: str) -> str:
    return "{" + ",".join(str(ord(c)) for c in text) + "}"


def driver_script(n_langs: int = 0, donors: Optional[Dict[str, Dict[str, str]]] = None) -> str:
    """The interpreter in a closure, with the entry points of a loom ``lua`` phonemizer.
    *donors* maps each donor code, in the order of ``loom.phonemizer.donors``,
    to its ``donor_words``; donor k has the data index ``n_langs + k``."""
    lua = resources.files("orthography2ipa.ir").joinpath(INTERPRETER).read_text(encoding="utf-8")
    table = ", ".join(
        "{code=%s, index=%d, words={%s}}" % (_cps(code), n_langs + k,
                                             ", ".join("{%s, %s}" % (_cps(w), _cps(ipa))
                                                       for w, ipa in sorted(words.items())))
        for k, (code, words) in enumerate((donors or {}).items()))
    return _DRIVER % (lua, n_langs, table)


def ir_json(doc: dict) -> str:
    return json.dumps(doc, ensure_ascii=False, separators=(",", ":"))


def ruleset(codes: List[str], revs: Dict[str, str], rev: Optional[str]) -> str:
    head = f"orthography2ipa {VERSION_STR}" + (f" data_ref={rev}" if rev else "")
    return "; ".join([head] + [f"{c}={revs[c]}" for c in codes])


def phonemizer_identity(code: str, revision: str) -> Dict[str, Optional[str]]:
    """The identity of *code* with the keys of scriptconv's ``PhonemizerIdentity``,
    as a phoonnx voice records it in ``phonemizer_identity``."""
    return {"backend": "orthography2ipa", "distribution": "orthography2ipa", "version": VERSION_STR,
            "lang": code, "revision": revision, "frontend": None}


def export_to_loom(langs: List[str], out_path: Path, *, data_ref: Optional[str] = None,
                   expect_revisions: Optional[Dict[str, str]] = None,
                   fragments: Sequence[dict] = (), engines: Sequence[G2P] = (),
                   allow_host_hooks: bool = False) -> dict:
    """Write the GGUF of *langs* to *out_path* and return the metadata it holds.

    Without a git checkout of orthography2ipa, the export compiles the
    installed data, and *data_ref* must be ``None``. *expect_revisions* maps a
    language to its IR revision (``layout.spec_revision``, the value of
    the ruleset), not to ``orthography2ipa.spec_revision``. A
    language whose IR revision differs stops the export before any file is
    written. *fragments* are plugin fragments merged into each language in their scope; the
    metadata lists their sha256 digests and the rules they name as unsupported.
    *engines* are the engines that the bundle stands for. A bundle carries no
    host hook, so an engine with one stops the export, unless *allow_host_hooks*
    is true: the file then lists each dropped hook in ``dropped_host_hooks``.

    Raises:
        HostHooksError: an engine in *engines* has a host hook and
            *allow_host_hooks* is false.
        RuntimeError: *data_ref* is set and orthography2ipa is not a git checkout.
        ValueError: an engine in *engines* has a language that *langs* does not hold;
            *expect_revisions* names a language that is not exported,
            or a revision differs.
    """
    import numpy as np
    from gguf import GGUFWriter

    from orthography2ipa.ir import compiler

    if data_ref is not None and compiler._checkout() is None:
        raise RuntimeError(f"data_ref={data_ref!r} needs a git checkout of orthography2ipa; "
                           f"an installed package exports only its own data (data_ref=None)")
    stray = sorted({engine.lang for engine in engines} - {resolve(code) for code in langs})
    if stray:
        raise ValueError(f"engines of languages that are not exported: {', '.join(stray)}")
    dropped = [f"{engine.lang} {hook}" for engine in engines for hook in host_hooks(engine)]
    if dropped and not allow_host_hooks:
        raise HostHooksError(
            "a loom bundle carries no host hook, and these engines have some: " + "; ".join(dropped)
            + ". Move the behaviour into a plugin fragment, or pass allow_host_hooks=True to export without it")
    expect_revisions = expect_revisions or {}
    unknown = sorted(set(expect_revisions) - set(langs))
    if unknown:
        raise ValueError(f"expect_revisions names languages that are not exported: {', '.join(unknown)}")
    irs = compile_irs(langs, data_ref, fragments)
    donors = compile_donors(irs, data_ref, fragments)
    check_donors(langs, list(donors))
    revs = revisions(irs)
    for code, expected in expect_revisions.items():
        if revs[code] != expected:
            raise ValueError(f"{code}: expected revision {expected}, the data gives {revs[code]}")
    meta = {
        "ruleset": ruleset(langs, revs, data_ref),
        "o2i_version": VERSION_STR,
        "spec_revisions": {c: revs[c] for c in langs},
        "phonemes": {c: layout.decode(irs[c])["phonemes"] for c in langs},
        "phonemizer_identity": {c: phonemizer_identity(c, revs[c]) for c in langs},
        "fragments": [fragment_digest(f) for f in fragments],
        "unsupported": fragment_unsupported(fragments),
        "donors": list(donors),
        "dropped_host_hooks": dropped,
    }
    writer = GGUFWriter(str(out_path), ARCHITECTURE)
    writer.add_string("loom.task", "text2phonemes")
    writer.add_string("loom.input.kind", "text")
    writer.add_string("loom.output.kind", "phonemes")
    writer.add_string("loom.text.phoneme_alphabet", "ipa")
    writer.add_array("loom.text.languages", langs)
    writer.add_string("loom.phonemizer.kind", "lua")
    writer.add_string("loom.phonemizer.ruleset", meta["ruleset"])
    writer.add_string("loom.phonemizer.script",
                      driver_script(len(langs), {code: words for code, (_, words) in donors.items()}))
    for code in langs:
        writer.add_string(f"loom.phonemizer.data.{code}", ir_json(irs[code]))
        if meta["phonemes"][code]:
            writer.add_array(f"loom.phonemizer.phonemes.{code}", meta["phonemes"][code])
    if donors:
        writer.add_array("loom.phonemizer.donors", list(donors))
    for code, (doc, _) in donors.items():
        writer.add_string(f"loom.phonemizer.data.{code}", ir_json(doc))
    if meta["unsupported"]:
        writer.add_array("loom.phonemizer.unsupported", meta["unsupported"])
    if dropped:
        writer.add_array("loom.phonemizer.dropped_host_hooks", dropped)
    writer.add_string("loom.phonemizer.identity", json.dumps(meta["phonemizer_identity"], sort_keys=True))
    writer.add_string("model.graph_topology", json.dumps(_INERT_TOPOLOGY))
    writer.add_tensor("o2i.ruleset", np.zeros(1, dtype=np.float32))
    writer.write_header_to_file()
    writer.write_kv_data_to_file()
    writer.write_tensors_to_file()
    writer.close()
    return meta


_COMPILE_DEFAULTS = {"dialect_profile": None, "apply_stress": True, "apply_allophony": True,
                     "apply_sandhi": True, "expand_allophones": False, "expose_ambiguous_endings": True}


def export_engine(engine: G2P, out_path: Path, *, allow_host_hooks: bool = False, **kw) -> dict:
    """Write the GGUF of the language of *engine* to *out_path*, and return its metadata.

    The bundle holds the IR of the registry spec with the fragments of the
    engine's pipeline. *kw* goes to :func:`export_to_loom`.

    Raises:
        HostHooksError: *engine* has a host hook and *allow_host_hooks* is false.
        ValueError: *engine* has a caller spec or a compile option that is not the
            default, so the bundle would not stand for it.
    """
    changed = [name for name, default in _COMPILE_DEFAULTS.items() if getattr(engine, name) != default]
    if engine._caller_spec or changed:
        raise ValueError(f"export_engine: the bundle holds the IR of the registry spec with default options, "
                         f"and this engine has {'a caller spec' if engine._caller_spec else ', '.join(changed)}")
    return export_to_loom([engine.lang], out_path, fragments=[*kw.pop("fragments", ()), *engine.pipeline.fragments],
                          engines=[engine], allow_host_hooks=allow_host_hooks, **kw)


def main(argv: Optional[List[str]] = None) -> None:
    ap = argparse.ArgumentParser(prog="python -m orthography2ipa.export_to_loom")
    ap.add_argument("--langs", required=True, help="comma-separated language codes")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--rev", help="git tag or commit of the spec data to compile")
    ap.add_argument("--fragment", type=Path, action="append", default=[],
                    help="a plugin fragment JSON file; repeat for several")
    args = ap.parse_args(argv)
    codes = [c.strip() for c in args.langs.split(",") if c.strip()]
    fragments = [json.loads(path.read_text(encoding="utf-8")) for path in args.fragment]
    export_to_loom(codes, args.out, data_ref=args.rev, fragments=fragments)
    print(args.out)


if __name__ == "__main__":
    main()
