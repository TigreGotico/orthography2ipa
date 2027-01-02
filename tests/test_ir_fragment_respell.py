"""The respell fragment part (docs/ir/o2i-ir-v1.md, 3.2.1).

The expected reading of a respelled word is the reading of its hand-respelled
spelling by the IR without the fragment."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter

REPO = Path(__file__).resolve().parent.parent
FRAGMENT = json.loads((REPO / "tests" / "data" / "ir_fragment_respell.json").read_text(encoding="utf-8"))

# word -> its spelling after the fragment, worked by hand from the fragment rows.
RESPELLED = {
    "acção": "ação",  # words
    "Acção": "ação",  # words, on the casefolded word
    "phylo": "filo",  # rewrite: ph -> f, then fy -> fi
    "Phylo": "filo",
    "phyton": "biton",  # words: the rewrite rows do not run, so it is not "fiton"
    "casa": "casa",  # no row matches
}


@pytest.fixture(scope="module")
def doc():
    return layout.encode(build_ir("pt-PT", fragments=[FRAGMENT]))


@pytest.fixture(scope="module")
def plain():
    return Interpreter(layout.encode(build_ir("pt-PT")))


@pytest.mark.parametrize("word, spelled", RESPELLED.items())
def test_the_respell_part_gives_the_spelling_the_rules_read(doc, word, spelled):
    assert Interpreter(doc).respell(word) == (word if word == spelled else spelled)


@pytest.mark.parametrize("word, spelled", RESPELLED.items())
def test_a_respelled_word_reads_as_its_new_spelling(doc, plain, word, spelled):
    assert Interpreter(doc).transcribe(word) == plain.transcribe(spelled)


def test_a_words_hit_skips_the_rewrite_rows(plain, doc):
    assert plain.transcribe("biton") not in (plain.transcribe("fiton"), plain.transcribe("phyton"))
    assert Interpreter(doc).transcribe("phyton") == plain.transcribe("biton")


def test_the_word_result_keeps_the_surface(doc):
    assert [w.word for w in Interpreter(doc).transcribe_runs([("phylo acção", None)]).words] == ["phylo", "acção"]


def test_fragments_combine_in_order():
    later = {"ir_version": 1, "respell": {"words": {"acção": "assão"},
                                          "rewrite": [{"pattern": "lo$", "template": "lu"}]}}
    ir = build_ir("pt-PT", fragments=[FRAGMENT, later])
    it = Interpreter(layout.encode(ir))
    assert it.respell("acção") == "assão"
    assert it.respell("phylo") == "filu"


def test_the_ir_needs_the_respell_semantics(doc):
    assert doc["primitives"]["respell"] == 1
    assert "respell" not in layout.encode(build_ir("pt-PT"))["primitives"]


def test_a_fragment_for_another_lect_does_not_reach_pt_br():
    assert "respell" not in build_ir("pt-BR", fragments=[FRAGMENT])


@pytest.mark.parametrize("part, message", [
    ({"colour": 1}, "is not supported"),
    ({"words": {"Acção": "ação"}}, "lowercase NFC"),
    ({"words": {"hade": "há de"}}, "one word"),
    ({"rewrite": [{"pattern": "a"}]}, "'pattern' and 'template' are required"),
    ({"rewrite": [{"pattern": "a", "template": "b", "note": "x"}]}, "'pattern' and 'template' are required"),
])
def test_a_malformed_respell_part_fails_to_compile(part, message):
    with pytest.raises(ValueError, match=message):
        build_ir("pt-PT", fragments=[{"ir_version": 1, "respell": part}])


@pytest.mark.skipif(shutil.which("luajit") is None, reason="luajit is not installed")
def test_the_lua_interpreter_gives_the_python_reading(doc, tmp_path):
    path = tmp_path / "ir.json"
    path.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    texts = [*RESPELLED, "Phylo acção casa"]
    script = f"""
package.path = {json.dumps(str(REPO / "orthography2ipa" / "ir"))} .. "/?.lua;" .. package.path
local M = require("interpreter")
local f = assert(io.open({json.dumps(str(path))}, "rb"))
local it = M.new(M.json_decode(f:read("*a")))
f:close()
for _, cps in ipairs({{{", ".join("{" + ", ".join(str(ord(c)) for c in t) + "}" for t in texts)}}}) do
  io.write(table.concat(it:transcribe_cps(cps, 1), " "), "\\n")
end
"""
    out = subprocess.run(["luajit", "-e", script], capture_output=True, text=True, check=True).stdout
    lua = ["".join(chr(int(x)) for x in line.split()) for line in out.splitlines()]
    python = Interpreter(doc)
    assert lua == [python.transcribe(t) for t in texts]
