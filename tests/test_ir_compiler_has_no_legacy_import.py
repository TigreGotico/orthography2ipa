"""The IR compiler builds its grapheme tables without the legacy tokenizer."""
import re
from pathlib import Path

import orthography2ipa.ir.compiler as compiler
import orthography2ipa.ir.tables as tables

_TOKENIZER = re.compile(r"\bPhonetokTokenizer\b")


def test_compiler_does_not_name_the_legacy_tokenizer():
    assert not _TOKENIZER.search(Path(compiler.__file__).read_text(encoding="utf-8"))


def test_tables_module_does_not_import_phonetok():
    source = Path(tables.__file__).read_text(encoding="utf-8")
    assert "phonetok" not in source


def test_grapheme_tables_values():
    from orthography2ipa.registry import get
    ipa, weights = tables.grapheme_tables(get("pt-PT"))
    assert ipa["ch"] == ("ʃ",)
    assert weights == {}
