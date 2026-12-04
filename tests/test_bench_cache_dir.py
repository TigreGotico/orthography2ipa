"""The gold cache lives in one place shared by every worktree."""
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import bench_cache  # noqa: E402
import benchmark  # noqa: E402


def test_env_override_wins(monkeypatch, tmp_path):
    monkeypatch.setenv("O2I_BENCH_CACHE", str(tmp_path / "mine"))
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "xdg"))
    assert bench_cache.bench_cache_dir() == str(tmp_path / "mine")


def test_override_expands_home_and_relative_paths(monkeypatch, tmp_path):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("O2I_BENCH_CACHE", "~/gold")
    assert bench_cache.bench_cache_dir() == str(tmp_path / "gold")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("O2I_BENCH_CACHE", "rel/gold")
    assert bench_cache.bench_cache_dir() == str(tmp_path / "rel" / "gold")


def test_xdg_cache_home(monkeypatch, tmp_path):
    monkeypatch.delenv("O2I_BENCH_CACHE", raising=False)
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "xdg"))
    assert bench_cache.bench_cache_dir() == str(
        tmp_path / "xdg" / "orthography2ipa" / "benchmark")


def test_home_default(monkeypatch, tmp_path):
    monkeypatch.delenv("O2I_BENCH_CACHE", raising=False)
    monkeypatch.delenv("XDG_CACHE_HOME", raising=False)
    monkeypatch.setenv("HOME", str(tmp_path))
    assert bench_cache.bench_cache_dir() == str(
        tmp_path / ".cache" / "orthography2ipa" / "benchmark")


def test_empty_values_count_as_unset(monkeypatch, tmp_path):
    monkeypatch.setenv("O2I_BENCH_CACHE", "")
    monkeypatch.setenv("XDG_CACHE_HOME", "")
    monkeypatch.setenv("HOME", str(tmp_path))
    assert bench_cache.bench_cache_dir() == str(
        tmp_path / ".cache" / "orthography2ipa" / "benchmark")


def test_benchmark_uses_the_shared_directory(tmp_path):
    scripts = os.path.join(os.path.dirname(__file__), "..", "scripts")
    code = f"import sys; sys.path.insert(0, {scripts!r}); import benchmark; print(benchmark.CACHE_DIR)"
    env = {**os.environ, "O2I_BENCH_CACHE": str(tmp_path / "c")}
    out = subprocess.run([sys.executable, "-c", code], env=env, check=True,
                         capture_output=True, text=True).stdout
    assert out.strip() == str(tmp_path / "c")
