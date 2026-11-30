"""stress.syllable_tables: the written syllable tables a spec declares.

Each expected split is the Infopédia division of the word, as the
silabificador benchmark gold (benchmark/gold.py, source "infopedia") holds it.
"""
import dataclasses

import pytest
from pydantic import ValidationError

from orthography2ipa import registry
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter
from orthography2ipa.schema import StemCutModel


def interpreter(code, tables=None, fragments=()):
    spec = registry.get(code)
    if tables is not None:
        spec = dataclasses.replace(spec, stress=dataclasses.replace(spec.stress, syllable_tables=tables))
    return Interpreter(layout.encode(build_ir(code, spec=spec, fragments=list(fragments))))


# (table, word, Infopédia division)
CASES = [
    ("stem_cuts", "carnaubal", "car.na.u.bal"),
    ("stem_cuts", "faiscar", "fa.is.car"),
    ("prefix_boundaries", "subliminar", "sub.li.mi.nar"),
    ("prefix_boundaries", "sublocar", "sub.lo.car"),
    ("seams", "distribuidor", "dis.tri.bu.i.dor"),
    ("seams", "arduidade", "ar.du.i.da.de"),
    ("seams", "ingenuidade", "in.ge.nu.i.da.de"),
]


@pytest.mark.parametrize("code", ["pt-PT", "pt-BR"])
@pytest.mark.parametrize("table,word,split", CASES)
def test_the_spec_table_gives_the_split(code, table, word, split):
    assert interpreter(code).syllabify_text(word)[0] == split
    tables = {k: v for k, v in registry.get(code).stress.syllable_tables.items() if k != table}
    assert interpreter(code, tables).syllabify_text(word)[0] != split


# Infopédia: su.bli.me (no latinate stem after sub-), con.ti.gui.da.de (gu before the suffix).
@pytest.mark.parametrize("word,split", [("sublime", "su.bli.me"), ("contiguidade", "con.ti.gui.da.de")])
def test_the_spec_tables_leave_these_splits(word, split):
    assert interpreter("pt-PT").syllabify_text(word)[0] == split


def test_a_split_gives_the_offsets_of_its_dots():
    cuts = registry.get("pt-PT").stress.syllable_tables["stem_cuts"]
    assert cuts["adleriano"] == [2, 4, 6, 7]  # ad|le|ri|a|no
    assert cuts["alaudi"] == [1, 3]


def test_a_fragment_table_replaces_the_spec_table():
    fragment = {"ir_version": 1, "syllable": {"stem_cuts": {"adleriano": [2]}}}
    ir = build_ir("pt-PT", fragments=[fragment])
    assert [list(pair) for pair in ir["syllable"]["stem_cuts"]] == [["adleriano", [2]]]
    assert ir["syllable"]["seams"] == build_ir("pt-PT")["syllable"]["seams"]
    assert interpreter("pt-PT", fragments=[fragment]).syllabify_text("carnaubal")[0] == "car.nau.bal"


@pytest.mark.parametrize("split", ["carnaub", "car.na.ub.x", ".carnaub"])
def test_a_split_must_spell_its_stem_with_inner_dots(split):
    with pytest.raises(ValidationError, match="must be the stem with inner dots"):
        StemCutModel(stem="carnaub", split=split, source="x")
