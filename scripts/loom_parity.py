"""Run the conformance vectors and the bundled gold sentences through a loom host.

    python scripts/loom_parity.py HOST LOOM_COMMIT [--out benchmarks/loom_parity.json] [--skip-gold]

HOST is a build of scripts/loom_host. The result counts the texts where the loom
output equals the Python output byte for byte. The exit code is 1 when a text
differs, when an error case is not refused, or when the host returns fewer
outputs than it got texts. The exported files are not signed, so the host runs
with LOOM_VERIFY=warn unless the caller sets that variable.
"""
import argparse
import collections
import glob
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import orthography2ipa as o2i
from orthography2ipa import export_to_loom as loom


def run_host(host: str, lang: str, texts: list, tmp: str, ir: dict = None) -> subprocess.CompletedProcess:
    """Export *lang* and run *texts* through *host*. *ir* replaces the compiled IR."""
    gguf = Path(tempfile.mkdtemp(dir=tmp)) / f"{lang}.gguf"
    compile_irs = loom.compile_irs
    if ir is not None:
        loom.compile_irs = lambda langs, rev=None, fragments=(): {lang: ir}
    try:
        loom.export_to_loom([lang], gguf)
    finally:
        loom.compile_irs = compile_irs
    return subprocess.run([host, str(gguf), "0"], input="\n".join(texts) + "\n",
                          capture_output=True, text=True, env={"LOOM_VERIFY": "warn", **os.environ})


def outputs(proc: subprocess.CompletedProcess, n: int) -> list:
    if proc.returncode != 0:
        raise RuntimeError(f"host exited {proc.returncode}: {proc.stderr[-300:]}")
    return proc.stdout.split("\n")[:-1][:n]


def split_file(records: list) -> tuple:
    """The head IR record, the cases and whether the head needs donors.
    The head is the first record after the ``donor`` records. A head that needs
    donors is skipped: the loom host of the recorded run reads no donor table."""
    head, *rows = [r for r in records if r["kind"] != "donor"]
    needs_donors = len(rows) + 1 < len(records) or "contact" in head["ir"]
    return head, rows, needs_donors


def vectors(host: str, tmp: str) -> dict:
    """Run each vector file on its own IR. An error case passes when the host
    stops with the expected message."""
    paths = sorted(glob.glob("tests/conformance/ir-v1/*.jsonl"))
    cases = returned = same = errors = errors_same = skipped = contact_files = contact_cases = 0
    error_files = set()
    for path in paths:
        records = [json.loads(line) for line in open(path, encoding="utf-8")]
        head, rows, needs_donors = split_file(records)
        if needs_donors:
            contact_files += 1
            contact_cases += len(rows)
            continue
        # A loom host runs only transcription; the syllables and syllable_text cases test the splitter.
        runs = [r for r in rows if "expect" in r and r.get("kind") == "case"]
        skipped += sum(r.get("kind") in ("syllables", "syllable_text") for r in rows)
        if runs:
            texts = ["".join(map(chr, r["input"])) for r in runs]
            got = outputs(run_host(host, head["lang"], texts, tmp, head["ir"]), len(texts))
            cases += len(runs)
            returned += len(got)
            same += sum(g == "".join(map(chr, r["expect"])) for g, r in zip(got, runs))
        for row in (r for r in rows if "expect_error" in r):
            proc = run_host(host, head["lang"], ["".join(map(chr, row["input"]))], tmp, head["ir"])
            errors += 1
            error_files.add(path)
            errors_same += proc.returncode != 0 and row["expect_error"] in proc.stderr
    return {"files": len(paths), "cases": cases, "returned": returned, "identical": same,
            "syllables_cases_skipped": skipped,
            "contact_files_skipped": contact_files, "contact_cases_skipped": contact_cases,
            "error_files": len(error_files), "error_cases": errors, "error_cases_refused": errors_same}


def gold(host: str, tmp: str) -> dict:
    by_lect = collections.defaultdict(set)
    for path in glob.glob("orthography2ipa/data/gold/*.jsonl"):
        for line in open(path, encoding="utf-8"):
            row = json.loads(line)
            text = row["sentence"].replace("\n", " ").strip()
            if text:
                by_lect[row["lect"]].add(text)
    texts_n = returned = same = 0
    for lect, texts in sorted(by_lect.items()):
        texts = sorted(texts)
        got = outputs(run_host(host, lect, texts, tmp), len(texts))
        texts_n += len(texts)
        returned += len(got)
        same += sum(g == o2i.transcribe(t, lect) for g, t in zip(got, texts))
    return {"lects": len(by_lect), "sentences": texts_n, "returned": returned, "identical": same}


def failures(result: dict) -> list:
    """One line for each rule that *result* breaks; empty when the run passes."""
    out = []
    v = result["vectors"]
    if v["cases"] == 0:
        out.append("vectors: no case ran")
    if v["error_cases"] == 0:
        out.append("vectors: no error case ran")
    if v["returned"] != v["cases"]:
        out.append(f"vectors: {v['cases']} cases in, {v['returned']} outputs out")
    if v["identical"] != v["cases"]:
        out.append(f"vectors: {v['cases'] - v['identical']} of {v['cases']} cases differ")
    if v["error_cases_refused"] != v["error_cases"]:
        out.append(f"vectors: {v['error_cases'] - v['error_cases_refused']} of {v['error_cases']} error cases not refused")
    g = result.get("gold")
    if g and g["sentences"] == 0:
        out.append("gold: no sentence ran")
    if g and g["returned"] != g["sentences"]:
        out.append(f"gold: {g['sentences']} sentences in, {g['returned']} outputs out")
    if g and g["identical"] != g["sentences"]:
        out.append(f"gold: {g['sentences'] - g['identical']} of {g['sentences']} sentences differ")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("host")
    ap.add_argument("loom_commit")
    ap.add_argument("--out", default="benchmarks/loom_parity.json")
    ap.add_argument("--skip-gold", action="store_true", help="run the conformance vectors only")
    args = ap.parse_args()
    try:
        with tempfile.TemporaryDirectory() as tmp:
            result = {"orthography2ipa": o2i.__version__, "loom_commit": args.loom_commit,
                      "vectors": vectors(args.host, tmp)}
            if not args.skip_gold:
                result["gold"] = gold(args.host, tmp)
    except (OSError, RuntimeError) as error:
        # The host is missing, or it stopped on a text that is not an error case.
        print("FAIL", error, file=sys.stderr)
        sys.exit(1)
    Path(args.out).write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(result))
    v = result["vectors"]
    print(f"vectors: cases in {v['cases']}, outputs out {v['returned']}, identical {v['identical']}; "
          f"error cases {v['error_cases']}, refused {v['error_cases_refused']}")
    print(f"skipped: {v['contact_files_skipped']} contact files ({v['contact_cases_skipped']} cases), "
          f"{v['syllables_cases_skipped']} syllable cases")
    if "gold" in result:
        g = result["gold"]
        print(f"gold: sentences in {g['sentences']}, outputs out {g['returned']}, identical {g['identical']}")
    broken = failures(result)
    for line in broken:
        print("FAIL", line, file=sys.stderr)
    sys.exit(1 if broken else 0)


if __name__ == "__main__":
    main()
