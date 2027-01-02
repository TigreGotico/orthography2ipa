"""``scripts/snapshot_readings.py`` reports each reading that differs."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import snapshot_readings  # noqa: E402


def text(*lines, codes="nl-NL", count=None):
    header = f"#\t{codes}\t{len(lines) if count is None else count}\to2i-lexicons 1.0"
    return "".join(line + "\n" for line in (header, *lines))


KAT, CYCLUS = "nl-NL\tword\tkat\tˈkɑt", "nl-NL\tword\tcyclus\tˈsiklʏs"


@pytest.fixture
def files(tmp_path):
    old, new = tmp_path / "old.tsv", tmp_path / "new.tsv"
    old.write_text(text(KAT, CYCLUS), encoding="utf-8")
    return old, new


def test_equal_files_have_no_difference(files, capsys):
    old, new = files
    new.write_text(old.read_text(encoding="utf-8"), encoding="utf-8")
    assert snapshot_readings.main(["compare", str(old), str(new)]) == 0
    assert capsys.readouterr().out.splitlines() == [
        "languages: nl-NL",
        "lexicons: o2i-lexicons 1.0 before, o2i-lexicons 1.0 after",
        "2 lines in, 2 lines out, 0 different",
    ]


def test_a_changed_a_lost_and_an_added_reading_are_reported(files, capsys):
    old, new = files
    new.write_text(text("nl-NL\tword\tcyclus\tˈkiklʏs", "nl-NL\tword\thond\tˈɦɔnt"), encoding="utf-8")
    assert snapshot_readings.main(["compare", str(old), str(new)]) == 1
    out = capsys.readouterr().out.splitlines()
    assert out[:3] == [
        "nl-NL\tword\tkat\tˈkɑt\t(absent)",
        "nl-NL\tword\tcyclus\tˈsiklʏs\tˈkiklʏs",
        "nl-NL\tword\thond\t(absent)\tˈɦɔnt",
    ]
    assert out[-1] == "2 lines in, 2 lines out, 3 different"


@pytest.mark.parametrize("content, message", [
    ("", "is not a file that `write` made"),
    (KAT + "\n" + CYCLUS + "\n", "is not a file that `write` made"),
    (text(KAT, count=2), "holds 1 readings in 1 lines, not 2"),
    (text(KAT, KAT), "holds 1 readings in 2 lines, not 2"),
    (text(KAT, CYCLUS)[:-3], "holds 1 readings in 1 lines, not 2"),
    (text(KAT, CYCLUS + "\tx"), "3: 5 fields, not 4"),
    (text(KAT, CYCLUS, codes="nl-BE"), "different languages"),
])
def test_a_file_that_does_not_hold_the_same_set_is_refused(files, content, message):
    old, new = files
    new.write_text(content, encoding="utf-8")
    with pytest.raises(SystemExit, match=message):
        snapshot_readings.main(["compare", str(old), str(new)])


def test_another_copy_of_the_engine_is_refused(monkeypatch, tmp_path):
    monkeypatch.setattr(snapshot_readings.orthography2ipa, "__file__", str(tmp_path / "__init__.py"))
    with pytest.raises(SystemExit, match="set PYTHONPATH="):
        snapshot_readings.check_checkout()


def test_a_missing_lexicon_is_refused(monkeypatch):
    monkeypatch.setattr(snapshot_readings, "packaged_lexicon_sources", lambda: {"nl-NL": "x"})
    with pytest.raises(SystemExit, match="no installed lexicon for en-GB, en-US, it-IT, pt-BR, pt-PT"):
        snapshot_readings.check_checkout()


def test_a_crash_leaves_no_file(monkeypatch, tmp_path):
    def crash(code):
        yield (code, "word", "kat"), "ˈkɑt"
        raise RuntimeError

    monkeypatch.setattr(snapshot_readings, "check_checkout", lambda: None)
    monkeypatch.setattr(snapshot_readings, "readings", crash)
    monkeypatch.setenv("O2I_IR_CACHE", "off")
    with pytest.raises(RuntimeError):
        snapshot_readings.write(tmp_path / "new.tsv", ["nl-NL"])
    assert not (tmp_path / "new.tsv").exists()


@pytest.mark.parametrize("code", ["nl-NL", "pt-PT", "pt-BR", "it-IT", "en-GB", "en-US"])
def test_the_set_holds_4000_words_and_300_sentences(code):
    words, sentences = snapshot_readings.inputs(code)
    assert (len(set(words)), len(set(sentences))) == (4000, 300)
