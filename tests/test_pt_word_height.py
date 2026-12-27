"""The height of a stressed mid vowel that the spelling does not show.

Sources: the Infopédia (pt-PT) and Michaelis (pt-BR) rows of the unified lexicon and WikiPron; the
alternation of the verbs is in Cunha & Cintra, *Nova Gramática do Português Contemporâneo*, pp. 429-433.
"""
import json
from pathlib import Path

import pytest

from orthography2ipa import G2P

DATA = Path(__file__).parent.parent / "orthography2ipa" / "data"
BRAZIL = [
    ("agora", "aˈɡɔɾɐ"), ("hora", "ˈɔɾɐ"), ("nova", "ˈnɔvɐ"), ("porta", "ˈpɔɾtɐ"), ("melhor", "meˈʎɔɾ"),
    ("mulher", "muˈʎɛɾ"), ("certo", "ˈsɛɾtu"), ("festa", "ˈfɛstɐ"), ("senhora", "sẽˈɲɔɾɐ"),
    # verbs: an open vowel in the first conjugation, and in the third person of the second
    ("espero", "isˈpɛɾu"), ("deve", "ˈdɛvi"), ("devo", "ˈdevu"), ("conhece", "kõˈɲɛsi"), ("conheço", "kõˈɲesu"),
    # the plural opens the vowel of the singular
    ("jogo", "ˈʒoɡu"), ("jogos", "ˈʒɔɡus"), ("esforços", "isˈfɔɾsus"), ("almoços", "awˈmosus"), ("olhos", "ˈɔʎus"),
    ("ideia", "iˈdɛjɐ"), ("heroico", "eˈɾɔjku"), ("meia", "ˈmejɐ"),
    # the plural keeps the vowel of the singular
    ("respostas", "ʁesˈpɔstɐs"), ("chefes", "ˈʃɛfis"), ("lojas", "ˈlɔʒɐs"), ("joias", "ˈʒɔjɐs"), ("raposas", "ʁaˈpozɐs"),
    # close in both sources, or a noun whose verb has the open vowel
    ("cor", "ˈkoɾ"), ("cores", "ˈkoɾis"), ("leia", "ˈlejɐ"), ("termo", "ˈteɾmu"), ("pastores", "pasˈtoɾis"),
    ("tetas", "ˈtetɐs"), ("teta", "ˈtetɐ"), ("piores", "piˈɔɾis"),
    ("medo", "ˈmedu"), ("esse", "ˈesi"), ("acordo", "aˈkoɾdu"), ("cabeça", "kaˈbesɐ"),
]
PORTUGAL = [
    ("teve", "ˈtevɨ"), ("esteve", "iʃˈtevɨ"), ("foste", "ˈfoʃtɨ"), ("devo", "ˈdevu"), ("conheço", "kuˈɲesu"),
    ("seres", "ˈseɾɨʃ"), ("terem", "ˈteɾɐ̃j̃"), ("cabeça", "kɐˈbesɐ"), ("senhora", "sɨˈɲoɾɐ"), ("novo", "ˈnovu"),
    ("bolsa", "ˈboɫsɐ"), ("suposto", "suˈpoʃtu"), ("olhe", "ˈɔʎɨ"), ("ordem", "ˈɔɾdɐ̃j̃"), ("major", "mɐˈʒɔɾ"),
    ("comboio", "kõˈbɔju"), ("dezoito", "dɨˈzɔjtu"), ("boia", "ˈbɔjɐ"), ("asteroide", "ɐʃtɨˈɾɔjdɨ"),
    ("rosto", "ˈʁoʃtu"), ("repolho", "ʁɨˈpoʎu"), ("elmo", "ˈɛɫmu"), ("flecha", "ˈflɛʃɐ"), ("mexo", "ˈmeʃu"),
    # Cunha & Cintra p. 198: open in the plural, and close
    ("esforços", "iʃˈfɔɾsuʃ"), ("almoços", "aɫˈmɔsuʃ"), ("lobos", "ˈlobuʃ"),
    # the plural keeps the vowel of the singular
    ("lobo", "ˈlobu"), ("modelos", "muˈdeluʃ"), ("forças", "ˈfoɾsɐʃ"), ("pescas", "ˈpɛʃkɐʃ"), ("demos", "ˈdɛmuʃ"),
    # Priberam prints the vowel of these plurals
    ("garotos", "ɡɐˈɾotuʃ"), ("golos", "ˈɡoluʃ"), ("mortos", "ˈmɔɾtuʃ"), ("opostos", "ɔˈpɔʃtuʃ"),
    # Infopédia: a noun or an adjective whose verb form has the open vowel
    ("começo", "kuˈmesu"), ("choro", "ˈʃoɾu"), ("aperto", "ɐˈpeɾtu"), ("torno", "ˈtoɾnu"), ("solto", "ˈsoɫtu"),
    # the verb form is as common as the noun
    ("gosto", "ˈɡɔʃtu"),
    ("deve", "ˈdɛvɨ"), ("prefere", "pɾɨˈfɛɾɨ"), ("dela", "ˈdɛlɐ"), ("nova", "ˈnɔvɐ"),
]


@pytest.mark.parametrize(("lang", "word", "ipa"), [
    *(("pt-BR", *row) for row in BRAZIL), *(("pt-PT", *row) for row in PORTUGAL),
])
def test_word(lang, word, ipa):
    assert G2P(lang).transcribe_word(word) == ipa


@pytest.mark.parametrize("lang", ["pt-BR", "pt-PT"])
def test_no_word_is_in_an_open_and_a_close_list(lang):
    rules = json.loads((DATA / f"{lang}.json").read_text(encoding="utf-8"))["allophone_rules"]
    for letter in "EO":
        lists = {rule["id"].split("_WORD_")[1]: set(rule["word"]) for rule in rules if "_WORD_" in rule["id"]}
        assert not lists.get(f"OPEN_{letter}", set()) & lists.get(f"CLOSE_{letter}", set())
