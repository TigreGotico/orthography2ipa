"""The Lua that a loom file carries uses only what the loom script sandbox offers.

loom runs a file's scripts with the base, coroutine, table, string, math and bit
libraries, without `io`, `os`, `debug`, `package`, the FFI and the chunk loaders
(loom.cpp ADR-147). A name outside that set is nil in loom, so the script would
stop at its first use.
"""
import re
from pathlib import Path

import pytest

from orthography2ipa import export_to_loom

REPO = Path(__file__).resolve().parent.parent
ALLOWED_REQUIRE = {"bit", "coroutine", "math", "string", "table"}
SOURCES = {
    "interpreter.lua": (REPO / "orthography2ipa" / "ir" / "interpreter.lua").read_text(encoding="utf-8"),
    "export driver": export_to_loom._DRIVER,
}


def closed_names(lua: str) -> list:
    """The uses in *lua* of a name that the sandbox does not offer."""
    code = re.sub(r"--[^\n]*", "", lua)
    found = [m.group(0) for m in re.finditer(r"(?<![\w.:])(?:io|os|debug|package|ffi|jit)\s*[.\[:]", code)]
    found += [m.group(0) for m in re.finditer(r"(?<![\w.:])(?:loadstring|dofile|loadfile|setfenv|getfenv)\b", code)]
    found += [m.group(0) for m in re.finditer(r"string\s*\.\s*dump\b", code)]
    found += [f"require {name}" for name in re.findall(r"""(?<![\w.:])require\s*\(?\s*["'](\w+)["']""", code)
              if name not in ALLOWED_REQUIRE]
    # `load` is closed too; a script may define its own local function of that name.
    if re.search(r"(?<![\w.:])load\s*\(", code) and not re.search(r"local\s+function\s+load\s*\(", code):
        found.append("load(")
    return found


@pytest.mark.parametrize("name", sorted(SOURCES))
def test_the_lua_names_nothing_the_sandbox_closes(name):
    assert closed_names(SOURCES[name]) == []


def test_the_guard_finds_each_closed_name():
    assert closed_names('local f = io.open("x")') == ["io."]
    assert closed_names("os.clock()") == ["os."]
    assert closed_names('local ffi = require("ffi")') == ["require ffi"]
    assert closed_names('local bit = require("bit")') == []
    assert closed_names("loadstring(s)()") == ["loadstring"]
    assert closed_names("return load(s)") == ["load("]
    assert closed_names("local function load(i) end\nreturn load(1)") == []
    assert closed_names("pos.x = radio.y -- io.open") == []
    assert closed_names("string.dump(f)") == ["string.dump"]
