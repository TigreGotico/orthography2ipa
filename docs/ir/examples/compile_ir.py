"""Compile one language to an IR file: python compile_ir.py CODE OUT.json"""
import json
import sys

from orthography2ipa.ir.compiler import compile_spec

code, out = sys.argv[1:3]
with open(out, "w", encoding="utf-8") as f:
    json.dump(compile_spec(code), f, ensure_ascii=False)
