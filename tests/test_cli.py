import os
import subprocess
import sys

import pytest


def test_family_filter_matches_any_step_of_the_classification_path(capsys):
    """`family` is a Glottolog path ("Indo-European > Romance"). Filtering must
    accept the branch ("Romance") as well as the stock it sits in
    ("Indo-European", which selects every family beneath it), so normalising the
    field to a path does not break the short filter people actually type."""
    import pytest
    from orthography2ipa.cli import main

    for arg in ("Romance", "romance"):
        main(["list", "--family", arg])
        out = capsys.readouterr().out
        assert "Indo-European > Italic > Romance" in out
        assert "pt-PT" in out

    # The stock selects every family beneath it, not just an exact key.
    main(["list", "--family", "Indo-European"])
    out = capsys.readouterr().out
    assert "Indo-European > Italic > Romance" in out
    assert "Indo-European > Armenic" in out

    # An unknown family is still an error.
    with pytest.raises(SystemExit) as exc:
        main(["list", "--family", "Klingon"])
    assert exc.value.code == 1


@pytest.mark.parametrize("argv", [
    ["list"],
    ["list", "--families"],
    ["info", "pt-PT", "--json"],
    ["--version"],
    ["--help"],
], ids=" ".join)
def test_a_closed_pipe_ends_the_command_quietly(argv):
    """`orthography2ipa list | head` closes the pipe before the command is done.

    The read end is closed before the command starts, so every write fails, the
    same as the last write after `head` exits. The command must exit with
    status 1 and write nothing to stderr: no traceback, no "Exception ignored"
    from the flush at interpreter exit.
    """
    read_end, write_end = os.pipe()
    os.close(read_end)
    try:
        proc = subprocess.run(
            [sys.executable, "-m", "orthography2ipa.cli", *argv],
            stdout=write_end, stderr=subprocess.PIPE, timeout=120)
    finally:
        os.close(write_end)
    assert proc.stderr.decode() == ""
    assert proc.returncode == 1


def test_a_closed_stdout_at_start_still_runs_quietly():
    """`orthography2ipa --version >&-` starts with fd 1 closed, so sys.stdout is None."""
    proc = subprocess.run(
        [sys.executable, "-c",
         "import os, sys; os.close(1); sys.stdout = None; "
         "sys.argv = ['orthography2ipa', '--version']; "
         "from orthography2ipa.cli import main; main()"],
        stderr=subprocess.PIPE, timeout=120)
    assert proc.stderr.decode() == ""
    assert proc.returncode == 0


def test_an_error_after_the_reader_closed_still_reports():
    """A real error keeps its traceback when buffered output meets a closed pipe."""
    read_end, write_end = os.pipe()
    os.close(read_end)
    try:
        proc = subprocess.run(
            [sys.executable, "-c",
             "from orthography2ipa import cli\n"
             "def _run(argv):\n"
             "    print('partial output')\n"
             "    raise RuntimeError('boom')\n"
             "cli._run = _run\n"
             "cli.main([])\n"],
            stdout=write_end, stderr=subprocess.PIPE, timeout=120)
    finally:
        os.close(write_end)
    assert "RuntimeError: boom" in proc.stderr.decode()
    assert proc.returncode != 0


def test_reference_page_documents_every_subcommand():
    """The generated cli.md has one section for each subcommand."""
    import pathlib
    from orthography2ipa.cli import _build_parser

    page = (pathlib.Path(__file__).resolve().parent.parent / "docs" / "reference" / "cli.md").read_text(encoding="utf-8")
    sections = {line.split("`")[1].split()[-1] for line in page.splitlines()
                if line.startswith("## `orthography2ipa ")}
    choices = next(a.choices for a in _build_parser()._actions if a.dest == "command")
    assert sections == set(choices) == {"list", "info", "transcribe", "syllables", "distance", "validate"}


def test_transcribe_reads_the_lexicon_file_it_is_given(tmp_path, capsys):
    from orthography2ipa.cli import main

    path = tmp_path / "en-GB.tsv"
    path.write_text("nation\tˈneɪʃn̩\n", encoding="utf-8")

    main(["transcribe", "en-GB", "nation", "--lexicon", str(path)])
    assert capsys.readouterr().out == "/ˈneɪʃn̩/\n"

    main(["transcribe", "en-GB", "nation"])
    assert capsys.readouterr().out == "/ˈneɪʃən/\n"


def test_transcribe_with_a_missing_lexicon_file_fails(tmp_path, capsys):
    from orthography2ipa.cli import main

    with pytest.raises(SystemExit) as exc:
        main(["transcribe", "en-GB", "nation", "--lexicon", str(tmp_path / "gone.tsv")])
    assert exc.value.code == 1
    assert "gone.tsv" in capsys.readouterr().err


def test_transcribe_with_a_lexicon_that_is_not_utf8_fails(tmp_path, capsys):
    from orthography2ipa.cli import main

    path = tmp_path / "utf16.tsv"
    path.write_bytes("ação\tɐˈsɐ̃w̃".encode("utf-16"))
    with pytest.raises(SystemExit) as exc:
        main(["transcribe", "pt-PT", "casa", "--lexicon", str(path)])
    assert exc.value.code == 1
    assert "Cannot read the lexicon" in capsys.readouterr().err


def test_transcribe_names_each_faulty_lexicon_row(tmp_path, capsys):
    from orthography2ipa.cli import main

    path = tmp_path / "bad.tsv"
    path.write_text("\ufeffcasa\tkˈazɐ\nsol t\nlua\t\nMar\tm aɾ\npé \tpˈɛ\n", encoding="utf-8")
    main(["transcribe", "pt-PT", "casa", "--lexicon", str(path)])
    out, err = capsys.readouterr()
    assert out.strip() == "/kˈazɐ/"
    assert err.splitlines() == [
        f"{path}:2: expected 'word<TAB>ipa', got 1 fields",
        f"{path}:3: empty word or IPA",
        f"{path}:4: word not lowercase: 'Mar'; IPA not NFC / not IPA-only: 'm aɾ'",
        f"{path}:5: space beside the word: 'pé '",
    ]


def test_transcribe_gives_the_number_of_the_other_faulty_rows(tmp_path, capsys):
    from orthography2ipa.cli import main

    path = tmp_path / "bad.tsv"
    path.write_text("Sol\ts l\n" * 25, encoding="utf-8")
    main(["transcribe", "pt-PT", "casa", "--lexicon", str(path)])
    err = capsys.readouterr().err.splitlines()
    assert len(err) == 11
    assert err[-1] == f"{path}: 15 more faulty rows"


def test_transcribe_with_an_empty_lexicon_path_fails(capsys):
    from orthography2ipa.cli import main

    with pytest.raises(SystemExit) as failure:
        main(["transcribe", "pt-PT", "casa", "--lexicon", ""])
    assert failure.value.code == 1
    assert "Cannot read the lexicon" in capsys.readouterr().err


def test_transcribe_with_a_hub_lexicon_and_no_hub_package_fails(monkeypatch, capsys):
    from orthography2ipa.cli import main

    monkeypatch.setitem(sys.modules, "huggingface_hub", None)
    with pytest.raises(SystemExit) as failure:
        main(["transcribe", "pt-PT", "casa", "--lexicon", "hf://owner/repo/pt-PT.tsv"])
    assert failure.value.code == 1
    assert "Cannot read the lexicon" in capsys.readouterr().err


def test_load_lexicon_skips_a_byte_order_mark(tmp_path):
    from orthography2ipa import load_lexicon

    path = tmp_path / "bom.tsv"
    path.write_text("\ufeffcasa\tkˈazɐ\n", encoding="utf-8")
    assert load_lexicon(path) == {"casa": "kˈazɐ"}
