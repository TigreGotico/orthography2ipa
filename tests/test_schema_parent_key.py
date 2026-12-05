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
