"""An unknown language code raises a short KeyError that names close codes."""
import pytest

from orthography2ipa import registry


@pytest.mark.parametrize("code", ["xx-nope", "pt-XX", "zzz", ""])
def test_unknown_code_error_is_short(code):
    with pytest.raises(KeyError) as info:
        registry.get(code, strict=True)
    message = str(info.value)
    assert len(message) < 1000
    assert repr(code) in message
    assert "available_codes" in message


def test_unknown_code_error_lists_same_language_first():
    with pytest.raises(KeyError) as info:
        registry.get("pt-XX", strict=True)
    message = str(info.value)
    assert "pt-PT" in message
    assert "pt-BR" in message


def test_g2p_unknown_code_error_is_short():
    from orthography2ipa import G2P
    with pytest.raises(KeyError) as info:
        G2P("xx-nope")
    assert len(str(info.value)) < 1000
    assert "'xx-nope'" in str(info.value).lower()
