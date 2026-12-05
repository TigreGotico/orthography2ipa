"""Run an exported loom file the way the loom host runs a ``lua`` phonemizer.
``phonemizer_data`` reads the languages, then the donors."""
import json
import subprocess
from pathlib import Path

from gguf import GGUFReader

_HOST = """
local dir = %r
local languages = {%s}
function phonemizer_data(lang)
  local f = io.open(dir .. "/" .. languages[lang + 1] .. ".json", "rb")
  if not f then return nil end
  local s = f:read("*a"); f:close(); return s
end
dofile(dir .. "/script.lua")
%s
local a, b, c = %s({%s}, %d%s)
if c == nil then c, b = b, {} end  -- phonemize returns ipa, unmapped
io.write(table.concat(a, " "), "|", table.concat(b, " "), "|", table.concat(c, " "))
"""


def field(reader: GGUFReader, key: str):
    return reader.fields[key].contents()


def _call(reader: GGUFReader, entry: str, text: str, lang: int, tmp_path: Path, before: str = "",
          extra: str = ""):
    languages = field(reader, "loom.text.languages")
    if "loom.phonemizer.donors" in reader.fields:
        languages = languages + field(reader, "loom.phonemizer.donors")
    (tmp_path / "script.lua").write_text(field(reader, "loom.phonemizer.script"), encoding="utf-8")
    for code in languages:
        (tmp_path / f"{code}.json").write_text(field(reader, f"loom.phonemizer.data.{code}"), encoding="utf-8")
    host = _HOST % (str(tmp_path), ", ".join(json.dumps(c) for c in languages), before, entry,
                    ", ".join(str(ord(c)) for c in text), lang, extra)
    proc = subprocess.run(["luajit", "-e", host], capture_output=True, text=True, check=True)
    return [part.split() for part in proc.stdout.split("|")]


def _text(cps) -> str:
    return "".join(chr(int(x)) for x in cps)


def phonemize(reader: GGUFReader, text: str, lang: int, tmp_path: Path, before: str = ""):
    """The IPA and the unmapped text that the file's script gives for *text*."""
    ipa, _, unmapped = _call(reader, "phonemize", text, lang, tmp_path, before)
    return _text(ipa), _text(unmapped)


def syllables(reader: GGUFReader, text: str, lang: int, tmp_path: Path, mode: str = ""):
    """The syllabified text, the stressed syllables and the dropped text that the file's script gives.
    With no *mode*, the script gets two arguments."""
    extra = ", " + json.dumps(mode) if mode else ""
    dotted, stressed, dropped = _call(reader, "syllables", text, lang, tmp_path, extra=extra)
    return _text(dotted), [int(k) for k in stressed], _text(dropped)
