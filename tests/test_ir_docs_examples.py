"""The examples and the generated tables of the IR pages run and say what the pages say.

The pages are docs/ir/embed.md, fragments.md and compatibility.md. Each expected
output is the output of the Python reference interpreter, or a value that the
fragment file gives.
"""
import functools
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from orthography2ipa import G2P, Pipeline
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir, compile_spec
from orthography2ipa.ir.interpreter import Interpreter

ROOT = Path(__file__).resolve().parent.parent
IR_DOCS = ROOT / "docs" / "ir"
EXAMPLES = IR_DOCS / "examples"
FRAGMENTS = EXAMPLES / "fragments"
EMBED = (IR_DOCS / "embed.md").read_text(encoding="utf-8")
FRAGMENTS_PAGE = (IR_DOCS / "fragments.md").read_text(encoding="utf-8")
COMPAT = (IR_DOCS / "compatibility.md").read_text(encoding="utf-8")
SPEC = (IR_DOCS / "o2i-ir-v1.md").read_text(encoding="utf-8")
NEW_PAGES = ("why.md", "index.md", "embed.md", "fragments.md", "compatibility.md")


def blocks(text: str, lang: str) -> list:
    return re.findall(rf"^```{lang}\n(.*?)^```", text, re.S | re.M)


def slug(heading: str) -> str:
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", heading.lower()))


# --- embed.md: the host -------------------------------------------------------


def test_the_page_shows_the_host_file():
    assert (EXAMPLES / "host.lua").read_text(encoding="utf-8") in blocks(EMBED, "lua")[0] + "\n"


@pytest.mark.skipif(shutil.which("luajit") is None, reason="needs luajit")
def test_the_host_prints_what_the_page_says_and_what_the_python_interpreter_gives(tmp_path):
    ir_file = tmp_path / "pt-PT.ir.json"
    subprocess.run([sys.executable, str(EXAMPLES / "compile_ir.py"), "pt-PT", str(ir_file)],
                   check=True, cwd=ROOT, env={**os.environ, "PYTHONPATH": os.pathsep.join([str(ROOT), os.environ.get("PYTHONPATH", "")])})
    run = subprocess.run(["luajit", str(EXAMPLES / "host.lua"), str(ROOT / "orthography2ipa" / "ir" / "interpreter.lua"),
                          str(ir_file), "olá mundo"], check=True, capture_output=True, text=True)
    python = Interpreter(compile_spec("pt-PT")).transcribe("olá mundo")
    assert run.stdout == python + "\n"
    command = next(b for b in blocks(EMBED, "bash") if "host.lua" in b)
    assert '"olá mundo"' in command
    assert blocks(EMBED, "text")[0] == run.stdout


def test_the_interpreter_calls_no_io_os_or_require():
    code = "\n".join(line.split("--", 1)[0] for line in
                     (ROOT / "orthography2ipa" / "ir" / "interpreter.lua").read_text(encoding="utf-8").splitlines())
    assert re.findall(r"(?<![\w.])(?:io|os)\.\w+|(?<![\w.])require\b", code) == []


# --- embed.md: the stage table, and the diagram at 3.1 ----------------------------


def _stage_lines():
    listing = re.search(r"^interpret\(ir, text, hooks\):\n(.*?)^```", SPEC, re.S | re.M).group(1)
    sections = {}
    for line in listing.splitlines():
        found = re.match(r"\s+(S\d+b?)\s.*?\s{2,}([\d., ]+)$", line)
        if found:
            sections[found.group(1)] = [s.strip() for s in found.group(2).split(",")]
    return sections


def test_the_stage_table_gives_the_sections_of_the_listing_at_3_1():
    listing = _stage_lines()
    listing["S9"] = ["3.8", "3.9", "3.12"]  # the lines a to f of S9 hold the sections
    table = dict(re.findall(r"^\| (S\d+b?) [^|]*\| (.*?) \|$", EMBED, re.M))
    assert set(table) == {f"S{n}" for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14)} | {"S2b", "S8b"}
    for stage, cell in table.items():
        assert re.findall(r"\[?(\d+(?:\.\d+)*)\]?", re.sub(r"\(.*?\)", "", cell)) == listing[stage], stage


def test_the_diagram_at_3_1_gives_the_sections_of_the_listing():
    diagram = re.search(r"```mermaid\nflowchart LR\n    subgraph text.*?```", SPEC, re.S).group(0)
    nodes = dict(re.findall(r'(S\d+b?)\["S\d+b? [^<]*<br/>([\d., ]+)"\]', diagram))
    listing = _stage_lines()
    listing["S9"] = ["3.8", "3.9", "3.12"]
    assert set(nodes) == set(listing)
    for stage, cell in nodes.items():
        assert [s.strip() for s in cell.split(",")] == listing[stage], stage


# --- o2i-ir-v1.md: the anchor table -------------------------------------------------


def _headings():
    return {m.group(1): m.group(0).lstrip("#").strip() for m in re.finditer(r"^#{2,4} (\d+(?:\.\d+)*)\.? .*$", SPEC, re.M)}


def _citing_text():
    skipped = {IR_DOCS / name for name in NEW_PAGES} | {IR_DOCS / "o2i-ir-v1.md"}
    paths = [p for folder in ("docs", "orthography2ipa", "tests", "scripts") for p in (ROOT / folder).rglob("*")
             if p.suffix in {".md", ".py"} and p not in skipped and "conformance" not in p.parts]
    return "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in paths if p != Path(__file__))


def test_each_row_of_the_anchor_table_is_a_heading_and_is_cited():
    rows = re.findall(r"^\| (\d+(?:\.\d+)*) \| [^|]+ \| `#([^`]+)` \|$", SPEC, re.M)
    headings, cited = _headings(), _citing_text()
    assert len(rows) == 21
    for number, anchor in rows:
        assert slug(headings[number]) == anchor, number
        plain = re.search(rf"o2i-ir-v1\.md,? (?:section )?{re.escape(number)}\b|section {re.escape(number)} of \S*o2i-ir-v1", cited)
        assert f"o2i-ir-v1.md#{anchor}" in cited or plain, number


@pytest.mark.parametrize("name", NEW_PAGES)
def test_each_link_into_the_spec_has_an_anchor(name):
    page = (IR_DOCS / name).read_text(encoding="utf-8")
    anchors = {slug(h) for h in re.findall(r"^#{1,6} (.*)$", SPEC, re.M)}
    wanted = set(re.findall(r"\]\((?:\.\./ir/|)o2i-ir-v1\.md#([^)]+)\)", page))
    assert wanted - anchors == set()


# --- compatibility.md: the parity shape ---------------------------------------------


def test_the_page_shows_the_parity_test_file():
    source = (EXAMPLES / "test_parity_shape.py").read_text(encoding="utf-8")
    assert blocks(COMPAT, "python")[0] == source


def test_the_parity_test_shape_passes():
    run = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                          str(EXAMPLES / "test_parity_shape.py")],
                         capture_output=True, text=True, cwd=ROOT, env={**os.environ, "PYTHONPATH": os.pathsep.join([str(ROOT), os.environ.get("PYTHONPATH", "")])})
    assert run.returncode == 0, run.stdout[-800:]


def test_the_readme_block_is_the_one_of_the_docs_standard():
    block = blocks(COMPAT, "markdown")[0]
    assert block.splitlines()[0] == "## o2i IR"
    assert "Tested with IR spec <1.N>." in block
    assert "docs/ir/compatibility.md" in block


# --- fragments.md ---------------------------------------------------------------------

FRAGMENT_FILES = ["docs/ir/examples/fragments/words.json", "tests/data/ir_fragment_respell.json",
                  "docs/ir/examples/fragments/sandhi.json", "docs/ir/examples/fragments/sandhi_word.json",
                  "tests/data/ir_fragment_syllable.json", "tests/data/ir_fragment_stress_words.json",
                  "tests/data/ir_fragment_allophony.json", "tests/data/ir_fragment_composition.json",
                  "docs/ir/examples/fragments/compounds.json", "tests/data/ir_fragment_contact.json",
                  "docs/ir/examples/fragments/unsupported.json"]
CLAIM = re.compile(r"^(\S+) (transcribe|syllables) (.+?): (.*?) -> (.*)$")


@functools.lru_cache(maxsize=None)
def _interpreter(code, index):
    fragments = [] if index is None else [json.loads((ROOT / FRAGMENT_FILES[index]).read_text(encoding="utf-8"))]
    return Interpreter(layout.encode(build_ir(code, fragments=fragments)))


def _run(interpreter, mode, text):
    return interpreter.transcribe(text) if mode == "transcribe" else ".".join(interpreter.syllables(text))


def test_the_claims_of_the_page_hold():
    """A claim line follows the json block of its fragment, and gives the output without and with the fragment."""
    sections = re.split(r"^(?=```json\n)", FRAGMENTS_PAGE, flags=re.M)[1:]
    assert len(sections) == len(FRAGMENT_FILES)
    checked = 0
    for index, section in enumerate(sections):
        for block in blocks(section, "text"):
            for line in block.splitlines():
                code, mode, text, before, after = CLAIM.match(line).groups()
                got = (_run(_interpreter(code, None), mode, text), _run(_interpreter(code, index), mode, text))
                assert got == (before, after), line
                checked += 1
    assert checked == 23


def test_the_unsupported_part_changes_no_ir():
    fragment = json.loads((ROOT / FRAGMENT_FILES[-1]).read_text(encoding="utf-8"))
    assert fragment["unsupported"]
    assert build_ir("pt-PT", fragments=[fragment]) == build_ir("pt-PT")


def test_the_pipeline_merges_a_fragment():
    fragment = json.loads((ROOT / FRAGMENT_FILES[0]).read_text(encoding="utf-8"))
    word, ipa = next(iter(fragment["words"].items()))
    assert G2P("pt-PT", pipeline=Pipeline(fragments=(fragment,))).transcribe(word) == ipa


def test_the_export_records_the_unsupported_names(tmp_path):
    gguf = pytest.importorskip("gguf")
    from orthography2ipa.export_to_loom import main
    out = tmp_path / "voice.gguf"
    path = ROOT / FRAGMENT_FILES[-1]
    main(["--langs", "pt-PT", "--fragment", str(path), "--out", str(out)])
    field = gguf.GGUFReader(str(out)).fields["loom.phonemizer.unsupported"].contents()
    assert list(field) == json.loads(path.read_text(encoding="utf-8"))["unsupported"]


# --- the figures ----------------------------------------------------------------------


def test_the_figures_are_the_ones_of_the_vector_files():
    sys.path.insert(0, str(ROOT / "scripts"))
    import ir_doc_figures
    vectors = sorted((ROOT / "tests" / "conformance" / "ir-v1").glob("*.jsonl"))
    cases = sum(p.read_text(encoding="utf-8").count('{"kind":"case"') for p in vectors)
    data = ir_doc_figures.figures()
    assert data["vector_files"] == len(vectors)
    assert data["records"]["case"] == cases
    assert subprocess.run([sys.executable, str(ROOT / "scripts" / "ir_doc_figures.py"), "--check"]).returncode == 0


def test_the_parity_block_says_that_the_run_did_not_see_every_vector_file(monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT / "scripts"))
    import ir_doc_figures
    data = ir_doc_figures.figures()
    run_files = data["loom_parity"]["vectors"]["files"]
    later = ir_doc_figures.render_parity({**data, "vector_files": run_files + 4})
    assert f"has {run_files + 4} files, and some of them are not in the run" in later
    assert "not in the run" not in ir_doc_figures.render_parity({**data, "vector_files": run_files})


# --- docs/img: the data of the parity figure ---------------------------------------------


def test_the_parity_figure_data_is_current():
    spec = importlib.util.spec_from_file_location("plot_loom_parity", ROOT / "docs" / "img" / "plot_loom_parity.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    parity = json.loads((ROOT / "benchmarks" / "loom_parity.json").read_text(encoding="utf-8"))
    rows = module.rows()
    assert rows[0][1:] == [parity["vectors"]["cases"], parity["vectors"]["identical"],
                           parity["vectors"]["syllables_cases_skipped"] + parity["vectors"]["contact_cases_skipped"]]
    assert rows[2][1:] == [parity["gold"]["sentences"], parity["gold"]["identical"], 0]
    assert json.loads((ROOT / "docs" / "img" / "loom_parity.json").read_text(encoding="utf-8")) == rows
