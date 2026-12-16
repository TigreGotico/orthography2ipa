import json

import pytest
from pydantic import ValidationError

from orthography2ipa.schema import validate_spec_file

MINIMAL = {"code": "xx-x-test", "name": "Test", "script": "Latin"}


def _write(tmp_path, **keys):
    path = tmp_path / "xx-x-test.json"
    path.write_text(json.dumps({**MINIMAL, **keys}))
    return path


def test_the_parent_key_is_refused_as_an_unknown_key(tmp_path):
    with pytest.raises(ValidationError, match=r"parent\s+Extra inputs are not permitted"):
        validate_spec_file(_write(tmp_path, parent="pt"))


def test_the_inherits_key_validates(tmp_path):
    assert validate_spec_file(_write(tmp_path, inherits="pt")).inherits == "pt"


def test_the_loader_refuses_the_parent_key(tmp_path, monkeypatch):
    from orthography2ipa import json_loader

    monkeypatch.setitem(json_loader._index, "xx-x-test", _write(tmp_path, parent="pt"))
    with pytest.raises(ValueError, match="use 'inherits'"):
        json_loader.load_json_spec("xx-x-test")
