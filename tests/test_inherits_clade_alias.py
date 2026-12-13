"""A spec whose ``inherits`` is an old ``x-clade-*`` tag still resolves through linguatag."""
import linguatag
import pytest

import orthography2ipa


@pytest.mark.parametrize("code, old, node", [
    ("ine", "x-clade-indo1319", "ine"),
    ("gem-x-ingvaeon", "x-clade-west2793", "gem-x-west"),
])
def test_old_clade_parent_resolves_to_node(code, old, node):
    spec = orthography2ipa.get(code)
    assert spec.inherits == old
    assert linguatag.canonical_tag(old) == (node, "renamed")
    assert orthography2ipa.get(old).clade
