"""A generator script writes only when it is run with ``--write``.

Importing the module, ``--help`` and a run with no flag must leave every file
that git tracks or would add as it was, mtimes included.
"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = [
    "build_en_lexicon.py",
    "build_gold_corrections.py",
    "build_unidata.py",
    "gen_arabic_orthography_keys.py",
    "gen_burmese.py",
    "gen_explorer.py",
    "gen_ir_vectors.py",
    "gen_khmer.py",
    "gen_leaders_doc.py",
    "gen_locations.py",
    "gen_tibetan.py",
    "gen_vietnamese.py",
]
PATHS = [str(ROOT), str(ROOT / "scripts"), *filter(None, [os.environ.get("PYTHONPATH")])]
ENV = {**os.environ, "PYTHONPATH": os.pathsep.join(PATHS)}


def snapshot() -> dict:
    """Map every file that git tracks, or would add, to its mtime and size.

    Ignored files are left out: other test workers write caches at the same time.
    """
    names = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                           cwd=ROOT, capture_output=True, text=True, check=True).stdout
    files = {}
    for name in filter(None, names.split("\0")):
        path = ROOT / name
        if path.exists():
            st = path.stat()
            files[name] = (st.st_mtime_ns, st.st_size)
    return files


def run(*args: str) -> subprocess.CompletedProcess:
    before = snapshot()
    done = subprocess.run([sys.executable, *args], cwd=ROOT, env=ENV,
                          capture_output=True, text=True)
    after = snapshot()
    changed = sorted(n for n in before.keys() | after.keys() if before.get(n) != after.get(n))
    assert not changed, f"{args} changed {changed}\n{done.stdout}{done.stderr}"
    return done


@pytest.mark.parametrize("script", SCRIPTS)
def test_help_writes_nothing(script):
    done = run(f"scripts/{script}", "--help")
    assert done.returncode == 0, done.stderr
    assert "--write" in done.stdout and "--check" in done.stdout


@pytest.mark.parametrize("script", SCRIPTS)
def test_import_writes_nothing(script):
    done = run("-c", "import runpy, sys; runpy.run_path(sys.argv[1], run_name='not_main')",
               f"scripts/{script}")
    assert done.returncode == 0, done.stderr


@pytest.mark.parametrize("script", SCRIPTS)
def test_no_flag_writes_nothing(script):
    done = run(f"scripts/{script}")
    assert done.returncode == 2, done.stdout + done.stderr
    assert "--write" in done.stderr
