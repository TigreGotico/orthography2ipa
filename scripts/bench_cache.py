"""Location of the benchmark gold cache, shared by every worktree."""
import os
from pathlib import Path


def bench_cache_dir() -> str:
    """``$O2I_BENCH_CACHE``, else ``${XDG_CACHE_HOME:-~/.cache}/orthography2ipa/benchmark``."""
    override = os.environ.get("O2I_BENCH_CACHE")
    if override:
        return os.path.abspath(os.path.expanduser(override))
    base = os.environ.get("XDG_CACHE_HOME") or str(Path.home() / ".cache")
    return os.path.join(base, "orthography2ipa", "benchmark")
