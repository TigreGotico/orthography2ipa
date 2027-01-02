"""The IR table builder does not depend on ``phonetok``."""
from pathlib import Path

import orthography2ipa.ir.tables as tables

def test_tables_module_does_not_import_phonetok():
    source = Path(tables.__file__).read_text(encoding="utf-8")
    assert "phonetok" not in source


def test_grapheme_tables_values():
    from orthography2ipa.registry import get
    ipa, weights = tables.grapheme_tables(get("pt-PT"))
    assert ipa["ch"] == ("ʃ",)
    assert weights == {}
