"""The figure data check of scripts/gen_doc_charts.py, which runs without matplotlib."""
import json
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "scripts"))
import gen_doc_charts  # noqa: E402


def test_committed_figure_data_is_current():
    assert gen_doc_charts.main(["--check"]) == 0


def test_check_fails_on_a_changed_value(monkeypatch):
    real = gen_doc_charts.figure_data

    def changed(name):
        data = real(name)
        if name == "coverage":
            data["bars"][0][1] += 1
        return data

    monkeypatch.setattr(gen_doc_charts, "figure_data", changed)
    assert gen_doc_charts.main(["--check"]) == 1


def test_region_bars_match_the_index_table():
    with open(os.path.join(REPO, "docs", "img", "atlas_region.json"), encoding="utf-8") as fh:
        bars = dict(json.load(fh)["bars"])
    with open(os.path.join(REPO, "docs", "languages", "by-region.md"), encoding="utf-8") as fh:
        table = [ln for ln in fh if ln.startswith("| [Eurasia]")]
    assert bars["Eurasia"] == int(table[0].rstrip(" |\n").rsplit("| ", 1)[1])


def test_check_imports_no_matplotlib():
    code = ("import sys, gen_doc_charts; rc = gen_doc_charts.main(['--check']); "
            "assert 'matplotlib' not in sys.modules; sys.exit(rc)")
    path = [REPO, os.path.join(REPO, "scripts"), os.environ.get("PYTHONPATH", "")]
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(path))
    assert subprocess.run([sys.executable, "-c", code], env=env, cwd=REPO).returncode == 0
