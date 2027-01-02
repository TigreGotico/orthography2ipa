"""``scripts/snapshot_readings.py`` reports each reading that differs."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import snapshot_readings  # noqa: E402


@pytest.fixture
def files(tmp_path):
    old, new = tmp_path / "old.tsv", tmp_path / "new.tsv"
    old.write_text("nl-NL\tword\tkat\tˈkɑt\nnl-NL\tword\tcyclus\tˈsiklʏs\n", encoding="utf-8")
    return old, new


def test_equal_files_have_no_difference(files, capsys):
    old, new = files
    new.write_text(old.read_text(encoding="utf-8"), encoding="utf-8")
    assert snapshot_readings.main(["compare", str(old), str(new)]) == 0
    assert capsys.readouterr().out == "2 lines in, 2 lines out, 0 different\n"


def test_a_changed_a_lost_and_an_added_reading_are_reported(files, capsys):
    old, new = files
    new.write_text("nl-NL\tword\tcyclus\tˈkiklʏs\nnl-NL\tword\thond\tˈɦɔnt\n", encoding="utf-8")
    assert snapshot_readings.main(["compare", str(old), str(new)]) == 1
    assert capsys.readouterr().out.splitlines() == [
        "nl-NL\tword\tkat\tˈkɑt\t(absent)",
        "nl-NL\tword\tcyclus\tˈsiklʏs\tˈkiklʏs",
        "nl-NL\tword\thond\t(absent)\tˈɦɔnt",
        "2 lines in, 2 lines out, 3 different",
    ]


def test_an_empty_file_is_an_error(files):
    old, new = files
    new.write_text("", encoding="utf-8")
    with pytest.raises(SystemExit, match="holds no readings"):
        snapshot_readings.main(["compare", str(old), str(new)])


@pytest.mark.parametrize("code", ["nl-NL", "pt-PT", "pt-BR", "it-IT", "en-GB", "en-US"])
def test_the_set_holds_4000_words_and_300_sentences(code):
    words, sentences = snapshot_readings.inputs(code)
    assert (len(set(words)), len(set(sentences))) == (4000, 300)
