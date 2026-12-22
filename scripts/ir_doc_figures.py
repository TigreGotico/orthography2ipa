#!/usr/bin/env python3
"""Write the figures of docs/ir/index.md from the committed conformance vectors.

The figures are record counts of ``tests/conformance/ir-v1/*.jsonl``, the size
of the IR line of five leader languages, the size of ``interpreter.lua`` and the
loom parity result of ``benchmarks/loom_parity.json``. ``--write`` updates
``docs/ir/ir_figures.json``, the table between the ``figures`` markers of
``docs/ir/index.md`` and the table between the ``parity`` markers of
``docs/ir/why.md``. ``--check`` compares them with a fresh read and exits 1 on a
difference.

    python3 scripts/ir_doc_figures.py --write
    python3 scripts/ir_doc_figures.py --check
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
VECTORS = REPO / "tests" / "conformance" / "ir-v1"
FIGURES = REPO / "docs" / "ir" / "ir_figures.json"
INDEX = REPO / "docs" / "ir" / "index.md"
WHY = REPO / "docs" / "ir" / "why.md"
PARITY = REPO / "benchmarks" / "loom_parity.json"
FEATURES = VECTORS / "features.json"
LUA = REPO / "orthography2ipa" / "ir" / "interpreter.lua"
LEADERS = ("pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT")
KINDS = ("ir", "donor", "case", "syllables", "syllable_text")


def compact(obj) -> bytes:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def figures() -> dict:
    files = sorted(VECTORS.glob("*.jsonl"))
    records: Counter = Counter()
    ir_bytes = {}
    for path in files:
        for line in path.read_text(encoding="utf-8").splitlines():
            record = json.loads(line)
            records[record["kind"]] += 1
            if record["kind"] == "ir" and path.stem in LEADERS:
                ir_bytes[path.stem] = len(compact(record["ir"]))
    parity = json.loads(PARITY.read_text(encoding="utf-8"))
    return {"vector_files": len(files),
            "features": len(json.loads(FEATURES.read_text(encoding="utf-8"))),
            "records": {kind: records[kind] for kind in KINDS},
            "ir_bytes": {lang: ir_bytes[lang] for lang in LEADERS},
            "interpreter_lua_bytes": LUA.stat().st_size,
            "loom_parity": parity}


def render_parity(data: dict) -> str:
    parity = data["loom_parity"]
    vectors, gold = parity["vectors"], parity["gold"]
    skipped = vectors["syllables_cases_skipped"] + vectors["contact_cases_skipped"]
    alt = (f"The loom host gives the output of the Python package on each of the {vectors['cases']:,} vector cases "
           f"and {gold['sentences']:,} gold sentences that the run compared; it skipped {skipped:,} vector cases.")
    rows = [f"![{alt}](../img/loom_parity.png)", "",
            "`docs/img/plot_loom_parity.py` makes this figure from `benchmarks/loom_parity.json`, "
            "and the table has the same numbers:", "",
            "| Set | Compared | Identical | Skipped |", "| :--- | ---: | ---: | ---: |",
            f"| Conformance vectors, output cases ({vectors['files']} files) | {vectors['cases']:,} | {vectors['identical']:,} | {skipped:,} |",
            f"| Conformance vectors, error cases | {vectors['error_cases']:,} | {vectors['error_cases_refused']:,} | 0 |",
            f"| Gold sentences ({gold['lects']} lects) | {gold['sentences']:,} | {gold['identical']:,} | 0 |"]
    text = "\n".join(rows) + (
        f"\n\nThe table is one recorded run: orthography2ipa {parity['orthography2ipa']} and loom.cpp commit "
        f"`{parity['loom_commit'][:9]}`, on the {vectors['files']} vector files of that version.")
    newer = data["vector_files"] - vectors["files"]
    if newer:
        text += (f" The vector set of this revision has {data['vector_files']} files, so {newer} of them are not in "
                 "the run. The Python and Lua interpreters of this revision are checked on every file "
                 "([vectors.md](vectors.md)).")
    return text + (
        f"\n\nThe run skipped {vectors['syllables_cases_skipped']:,} syllable cases, because a loom host does not call "
        f"the splitter. It skipped {vectors['contact_files_skipped']:,} vector file with "
        f"{vectors['contact_cases_skipped']:,} cases, because that file needs donor interpreters and the loom host of "
        "the run did not read `loom.phonemizer.donors`.")


def render(data: dict) -> str:
    rec = data["records"]
    rows = ["| Measure | Value |", "| :--- | ---: |",
            f"| Conformance vector files | {data['vector_files']:,} |",
            f"| Features that the vectors cover | {data['features']:,} |",
            f"| Output cases (`case` records) | {rec['case']:,} |",
            f"| Syllable records (`syllables` and `syllable_text`) | {rec['syllables'] + rec['syllable_text']:,} |",
            f"| `interpreter.lua`, in bytes | {data['interpreter_lua_bytes']:,} |"]
    rows += [f"| IR of {lang}, in bytes | {size:,} |" for lang, size in data["ir_bytes"].items()]
    return "\n".join(rows)


def page_with(text: str, name: str, block: str) -> str:
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    head, _, rest = text.partition(start)
    _, _, tail = rest.partition(end)
    return f"{head}{start}\n{block}\n{end}{tail}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = figures()
    wanted_json = json.dumps(data, indent=1) + "\n"
    wanted = [(FIGURES, wanted_json),
              (INDEX, page_with(INDEX.read_text(encoding="utf-8"), "figures", render(data))),
              (WHY, page_with(WHY.read_text(encoding="utf-8"), "parity", render_parity(data)))]
    if args.write:
        for path, text in wanted:
            path.write_text(text, encoding="utf-8")
        print(f"{data['vector_files']} vector files in, {len(wanted)} files out")
        return 0
    stale = [path.name for path, text in wanted if path.read_text(encoding="utf-8") != text]
    for name in stale:
        print(f"STALE {name}")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
