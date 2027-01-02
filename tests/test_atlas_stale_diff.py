"""The atlas CI check fails only for pages that the pull request makes stale."""
import importlib.util
import os

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location(
    "atlas_stale_diff", os.path.join(_ROOT, "scripts", "atlas_stale_diff.py"))
diff = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(diff)

RUN = "\nRun: PYTHONPATH=$PWD python scripts/gen_language_atlas.py --write"


def _text(pages):
    if isinstance(pages, str):
        return pages
    return ("stale: " + ", ".join(pages) + RUN if pages
            else "atlas up to date: 3 pages, 4 indexes")


def _run(tmp_path, head, base):
    paths = []
    for name, pages in (("head", head), ("base", base)):
        path = tmp_path / name
        path.write_text(_text(pages))
        paths.append(str(path))
    return diff.main(["x", *paths])


def test_head_that_did_not_complete_fails(tmp_path, capsys):
    for text in ("", "Traceback (most recent call last):\nKeyError: 'x'",
                 "template error: block summary missing"):
        assert _run(tmp_path, text, []) == 1
        assert "The head check did not complete" in capsys.readouterr().out


def test_head_stale_with_base_crash_fails_and_warns(tmp_path, capsys):
    assert _run(tmp_path, ["a.md"], "Traceback\nKeyError") == 1
    out = capsys.readouterr().out
    assert "::warning::The base check did not complete" in out and "a.md" in out


def test_new_stale_page_fails_and_is_named(tmp_path, capsys):
    assert _run(tmp_path, ["a.md", "b.md"], ["a.md"]) == 1
    out = capsys.readouterr().out
    assert "b.md" in out and "a.md" not in out


def test_page_stale_on_base_passes_with_notice(tmp_path, capsys):
    assert _run(tmp_path, ["a.md"], ["a.md", "c.md"]) == 0
    out = capsys.readouterr().out
    assert out.startswith("::notice::") and "a.md" in out and "c.md" not in out


def test_fresh_head_passes(tmp_path, capsys):
    assert _run(tmp_path, [], ["a.md"]) == 0
    assert capsys.readouterr().out == ""
