"""The shape of the parity test of a library that ships an o2i IR fragment.

The library here is a word table with a Python function that reads it.
"""
from orthography2ipa import G2P
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter

WORDS = {"wifi": "ˈwifi", "email": "iˈmejl"}
LIMITS = ["plural: the library pluralises a table word, and the IR does not"]
INPUTS = ["wifi", "email", "casa", "mundo", "Wifi"]


def python_path(word: str) -> str:
    """What the library does in Python."""
    return WORDS.get(word.casefold()) or G2P("pt-PT").transcribe(word)


def fragment() -> dict:
    """What the library ships."""
    return {"ir_version": 1, "langs": ["pt-PT"], "words": WORDS, "unsupported": LIMITS}


def test_the_ir_path_gives_the_python_path():
    ir = Interpreter(layout.encode(build_ir("pt-PT", fragments=[fragment()])))
    print("IR spec", ".".join(map(str, layout.SPEC_VERSION)))
    assert [ir.transcribe(word) for word in INPUTS] == [python_path(word) for word in INPUTS]


def test_the_limits_are_the_unsupported_part():
    assert fragment()["unsupported"] == LIMITS
