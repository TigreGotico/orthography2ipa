"""Exact Dutch readings that a voice trained on the output must learn.

Expected values are pronunciations from these sources, written in the
notation of the specs. Where ipadict has a lax first vowel in a loan (station,
nationaal), the tense vowel is that of WikiPron:

- ipadict: ipa-dict nl (INT pronunciation data). It writes [x] for nl-NL [χ],
  drops the final [n] after schwa, and writes [eː øː oː] for nl-NL
  [ei øy ou], or [eᵊ øᵊ oᵊ] before r.
- WikiPron, nld broad.
- ANS: Algemene Nederlandse Spraakkunst (e-ans.ivdnt.org), by section.
- Gussenhoven, "Dutch", JIPA 22, 1992.

A case marked "guard" holds a reading that a neighbouring rule must not change.
"""
import pytest

from orthography2ipa import G2P

#: The segments and the stressed vowel are right. The engine puts the stress mark inside the cluster (#3359).
MARK_PLACE = pytest.mark.xfail(strict=True, reason="#3359: the stress mark splits a consonant cluster that no Dutch syllable starts with")


@pytest.fixture(scope="module")
def nl():
    return G2P("nl-NL")


@pytest.mark.parametrize("word, ipa", [
    ("de", "də"),
    ("het", "ət"),
    ("een", "ən"),
    ("je", "jə"),
    ("ze", "zə"),
    ("we", "ʋə"),
    ("me", "mə"),
    ("te", "tə"),
    ("van", "ˈvɑn"),  # guard
    ("niet", "ˈnit"),  # guard
])
def test_weak_function_words(nl, word, ipa):
    """ipadict gives /də ət ən jə zə tə/; ANS §1.2.5.1 on grammatical morphemes."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("nodig", "ˈnoudəχ"),
    ("rustig", "ˈrʏstəχ"),
    ("aardig", "ˈaːɹdəχ"),
    ("handig", "ˈɦɑndəχ"),
    ("prettig", "ˈprɛtəχ"),
    ("gezellig", "χəˈzɛləχ"),
    ("krachtig", "ˈkrɑχtəχ"),
    ("hongerig", "ˈɦɔŋərəχ"),
    ("koning", "ˈkounɪŋ"),  # guard
    ("honing", "ˈɦounɪŋ"),  # guard
])
def test_ig_has_schwa(nl, word, ipa):
    """ANS §1.2.5.1 and ipadict: the suffix -ig is [əχ]."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("politie", "pouˈlitsi"),
    ("vakantie", "vaːˈkɑnsi"),
    ("informatie", "ɪnfɔɹˈmaːtsi"),
    ("traditie", "traːˈditsi"),
    ("positie", "pouˈzitsi"),
    ("actie", "ˈɑksi"),
    ("functie", "ˈfʏŋksi"),
    ("directie", "diːˈrɛksi"),
    ("suggestie", "sʏˈχɛsti"),
    ("kwestie", "ˈkʋɛsti"),
    ("nationaal", "naːtʃouˈnaːl"),
    ("station", "staːˈtʃɔn"),
])
def test_tie_and_tion(nl, word, ipa):
    """ipadict: -tie is [tsi], and [si] after n; -ctie [ksi], -stie [sti]."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("best", "ˈbɛst"),  # guard
    ("beste", "ˈbɛstə"),
    ("lastig", "ˈlɑstəχ"),
    ("taxi", "ˈtɑksi"),
    ("lach", "ˈlɑχ"),  # guard
    ("pech", "ˈpɛχ"),  # guard
    ("kachel", "ˈkɑχəl"),
    ("lichaam", "ˈlɪχaːm"),
    ("richel", "ˈrɪχəl"),
])
def test_lax_vowel_before_s_cluster_ch_and_x(nl, word, ipa):
    """ANS §1.2.1.3: a lax vowel stands before these clusters; ipadict."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("ingang", "ˈɪŋχɑŋ"),
    ("ingaan", "ˈɪŋχaːn"),
    ("ongeveer", "ɔŋχəˈveᵊɹ"),
    ("ongeluk", "ˈɔŋχəlʏk"),
    ("aangenaam", "ˈaːŋχənaːm"),
    ("ongelooflijk", "ɔŋχəˈlouflək"),
    ("aangeven", "ˈaːŋχeivən"),
    ("ingeven", "ˈɪŋχeivən"),
])
def test_g_after_on_aan_in_stays_a_fricative(nl, word, ipa):
    """ipadict: the n is [ŋ] and the g is still pronounced."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    pytest.param("opvallend", "ɔpˈfɑlənt", marks=MARK_PLACE),
    ("opgave", "ˈɔpχaːvə"),  # guard
    ("advies", "ɑtˈfis"),
    ("opzij", "ɔpˈsɛi"),
    ("afzeggen", "ˈɑfsɛχən"),
])
def test_progressive_voicing_assimilation(nl, word, ipa):
    """ANS §1.3.2 and §1.5.2.1: a fricative loses voice after a voiceless obstruent."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("zakdoek", "ˈzɑɡduk"),
    ("voetbal", "ˈvudbɑl"),
    ("asbest", "ˈɑzbɛst"),
    ("zesde", "ˈzɛzdə"),
    ("liefde", "ˈlivdə"),
    ("opdoen", "ˈɔbdun"),
    ("hoofdstuk", "ˈɦouftstʏk"),  # guard: no voiced stop follows
    ("kwetsbaar", "ˈkʋɛtsbaːɹ"),  # guard: [s] after [t] stays voiceless
])
def test_regressive_voicing_assimilation(nl, word, ipa):
    """ANS §1.3.2 and §1.5.2.1: a stop or fricative takes voice before [b d].

    The blocked kwetsbaar follows WikiPron /k ʋ ɛ t s b aː r/.
    """
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("aanpak", "ˈaːmpɑk"),
    ("inpakken", "ˈɪmpɑkən"),
    ("aanbod", "ˈaːmbɔt"),
    ("onpraktisch", "ɔmˈprɑktis"),
    ("inbreken", "ˈɪmbreikən"),
    ("onbekend", "ɔmbəˈkɛnt"),
    ("aankomen", "ˈaːŋkoumən"),  # guard
    ("aankoop", "ˈaːŋkoup"),  # guard
    ("onweer", "ˈɔnʋeᵊɹ"),  # guard: no assimilation before [ʋ] in ipadict
])
def test_n_takes_the_place_of_the_next_consonant(nl, word, ipa):
    """ANS §1.5.2.2: [n] of on-, aan- and in- assimilates in place; ipadict."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("vasthouden", "ˈvɑstɦɑudən"),
    ("uithalen", "ˈœytɦaːlən"),
    ("onthouden", "ɔntˈɦɑudən"),
    ("uithoek", "ˈœytɦuk"),
    ("thee", "ˈtei"),  # guard: one [t]
    ("thuis", "ˈtœys"),  # guard
    ("thema", "ˈteimaː"),  # guard
])
def test_t_and_h_across_a_boundary(nl, word, ipa):
    """ipadict: t|h is [t ɦ] across a boundary, and th in a loan is [t]."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("gesprek", "χəˈsprɛk"),
    ("geschreven", "χəˈsχreivən"),
    ("bedrag", "bəˈdrɑχ"),
    ("verstaan", "vəɹˈstaːn"),
    ("gevaar", "χəˈvaːɹ"),
    ("terug", "təˈrʏχ"),
    ("bestaan", "bəˈstaːn"),
    ("gesloten", "χəˈsloutən"),
])
def test_prefix_schwa(nl, word, ipa):
    """ANS §1.6.4.4: be-, ge- and ver- are unstressed with schwa; ipadict, WikiPron."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, onset, stem", [
    ("besmet", "bə", "smɛt"),
    ("gesneden", "χə", "sneidən"),
    ("ontsnappen", "ɔnt", "snɑpən"),
])
def test_prefix_before_an_s_cluster_keeps_the_stem_stressed(nl, word, onset, stem):
    """ANS §1.6.4.4 and ipadict /bə.ˈsmɛt/, /ɔnt.ˈsnɑ.pə/.

    The place of the stress mark inside the cluster is not asserted: only that
    it stands after the prefix vowel and before the stem vowel.
    """
    out = nl.transcribe(word)
    assert out.replace("ˈ", "") == onset + stem
    stem_vowel = len(onset) + 2
    assert 1 < out.index("ˈ") <= stem_vowel


@pytest.mark.parametrize("word, ipa", [
    ("elkaar", "ɛlˈkaːɹ"),
    ("meteen", "məˈtein"),
    ("telefoon", "teiləˈfoun"),
    ("televisie", "teiləˈvizi"),
])
def test_pretonic_e(nl, word, ipa):
    """ipadict /ɛl.ˈkaːr/, /mə.ˈteːn/, /teː.lə.ˈfoːn/, /teː.lə.ˈviː.ziː/."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("opstaan", "ˈɔpstaːn"),  # guard
    ("afmaken", "ˈɑfmaːkən"),  # guard
    ("afstand", "ˈɑfstɑnt"),  # guard
    ("opeten", "ˈɔpeitən"),
    ("afval", "ˈɑfɑl"),
    ("vandaag", "vɑnˈdaːχ"),
    ("vanaf", "vɑˈnɑf"),
    ("vanavond", "vɑˈnaːvɔnt"),
    ("vanzelf", "vɑnˈzɛlf"),
    ("open", "ˈoupən"),  # guard: no prefix op-
    ("opening", "ˈoupənɪŋ"),  # guard
])
def test_op_af_van_compounds(nl, word, ipa):
    """ipadict: the parts of a compound keep their own vowels and syllables."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("muziek", "myˈzik"),
    ("natuurlijk", "naːˈtyːɹlək"),
    ("alleen", "ɑˈlein"),
    ("omdat", "ɔmˈdɑt"),
    ("waarom", "ʋaːˈrɔm"),
    ("daarna", "daːɹˈnaː"),
    ("vooral", "voᵊˈrɑl"),
    ("ineens", "ɪˈneins"),
    ("misschien", "mɪˈsχin"),
    ("hoewel", "ɦuˈʋɛl"),
    ("daarom", "ˈdaːrɔm"),  # guard
])
def test_stress_of_loans_and_adverbs(nl, word, ipa):
    """ipadict stress marks; ANS §1.6.1 and §1.6.5.4."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    # [d] before [b]: ipadict /ɔn.ˈzɪɣd.baːr/; [χ] as in WikiPron /ɔnzɪxtbaːr/.
    ("onzichtbaar", "ɔnˈzɪχdbaːɹ"),
    ("openbaar", "oupənˈbaːɹ"),
    ("voorzichtig", "voᵊɹˈzɪχtəχ"),
    ("onmogelijk", "ɔnˈmouχələk"),
    ("uiteindelijk", "œyˈtɛindələk"),
    pytest.param("verantwoordelijk", "vərɑntˈʋoᵊɹdələk", marks=MARK_PLACE),
    ("aantrekkelijk", "aːnˈtrɛkələk"),
    pytest.param("aanwezigheid", "aːnˈʋeizəχɦɛit", marks=MARK_PLACE),
    ("mogelijk", "ˈmouχələk"),  # guard
    ("vriendelijk", "ˈvrindələk"),  # guard
    ("eindelijk", "ˈɛindələk"),  # guard
])
def test_stress_before_baar_ig_lijk_and_igheid(nl, word, ipa):
    """ANS §1.6.4.3, table 1 (stress-shifting suffixes), and ipadict."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("calqueren", "kɑlˈkeᵊrən"),
    ("repareren", "reipaːˈreᵊrən"),
    ("organiseren", "ɔɹχaːniˈzeᵊrən"),
    ("studeren", "styˈdeᵊrən"),
    ("noteren", "nouˈteᵊrən"),
    ("waarderen", "ʋaːɹˈdeᵊrən"),
    ("parkeren", "pɑɹˈkeᵊrən"),
    ("herinneren", "ɦɛˈrɪnərən"),
    ("luisteren", "ˈlœystərən"),  # guard
    ("veranderen", "vəˈrɑndərən"),  # guard
    ("verbeteren", "vəɹˈbeitərən"),  # guard
])
def test_stress_of_eren_verbs(nl, word, ipa):
    """ipadict: a loan verb in -eren stresses [eᵊ]; a native verb does not."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("basis", "ˈbaːzɪs"),
    ("dosis", "ˈdouzɪs"),
    ("crisis", "ˈkrizɪs"),
    ("visie", "ˈvizi"),
    ("risico", "ˈrizikou"),
    ("positie", "pouˈzitsi"),
    ("fase", "ˈfaːzə"),
    ("analyse", "aːnaːˈlizə"),
])
def test_intervocalic_loan_s_is_voiced(nl, word, ipa):
    """ipadict and WikiPron give [z] in these loans."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("lang, word, ipa", [
    ("nl-BE", "politie", "poːˈlisi"),  # WikiPron /p oː l i s i/
    ("nl-BE", "vakantie", "vaːˈkɑnsi"),
    ("nl-BE", "het", "ɦət"),  # ANS §1.5.1.2: hət
    ("nl-BE", "nodig", "ˈnoːdəx"),
    ("nl-BE", "gaan", "ˈɣaːn"),  # guard
    ("nl-BE", "gezin", "ɣəˈzɪn"),  # guard
    ("nl-BE", "liggen", "ˈlɪɣən"),  # guard
])
def test_belgian_dutch(lang, word, ipa):
    """WikiPron for [si] in -tie; Verhoeven (JIPA 35, 2005) for [ɣ] and velar [x]."""
    assert G2P(lang).transcribe(word) == ipa


@pytest.mark.parametrize("lang, word, ipa", [
    ("nl-BE-x-antwerp", "het", "ɦət"),
    ("nl-BE-x-antwerp", "vakantie", "vaːˈkɑnsi"),
    ("nl-BE-x-antwerp", "nodig", "ˈnoːdəx"),
    ("nl-NL-x-polder", "politie", "pouˈlitsi"),
    ("nl-NL-x-polder", "het", "ət"),
    ("nl-NL-x-polder", "nodig", "ˈnoudəχ"),
    ("nl-NL-x-groninge", "politie", "pouˈlitsi"),
    ("nl-NL-x-groninge", "een", "ən"),
    ("nl-NL-x-groninge", "nodig", "ˈnoudəχ"),
    ("nl-NL-x-limburg", "politie", "pouˈlitsi"),
    ("nl-NL-x-limburg", "de", "də"),
    ("nl-NL-x-limburg", "nodig", "ˈnoudəx"),
])
def test_regional_specs_inherit_the_readings(lang, word, ipa):
    """The regional specs keep the parent reading of weak words, -ig and -tie."""
    assert G2P(lang).transcribe(word) == ipa


# ipadict: ophouden /ˈɔp.hɑu.də/, ophalen /ˈɔp.haː.lə/, opnemen /ˈɔp.neː.mə/,
# meenemen /ˈmeː.neː.mə/, goedkoopheid /xuːt.ˈkoːp.hɛit/. Dutch writes [f] as ⟨f⟩, and ⟨ph⟩ is [f] only in names.
@pytest.mark.parametrize("word, ipa", [
    ("ophouden", "ˈɔpɦɑudən"),
    ("ophalen", "ˈɔpɦaːlən"),
    ("opnemen", "ˈɔpneimən"),
    ("meenemen", "ˈmeineimən"),
    ("goedkoopheid", "χutˈkoupɦɛit"),
])
def test_p_and_h_of_two_parts(nl, word, ipa):
    assert nl.transcribe(word) == ipa


def test_ph_in_a_name_is_f(nl):  # guard
    assert "f" in nl.transcribe("Sophie")


# ipadict: belangrijk /bə.ˈlɑŋ.rɛik/, vindingrijk /ˈvɪn.dɪŋ.rɛik/, binnenkort, pizza, schadevergoeding, kruising.
@pytest.mark.parametrize("word, ipa", [
    ("belangrijk", "bəˈlɑŋrɛik"),
    ("vindingrijk", "ˈvɪndɪŋrɛik"),
    ("ingrijpen", "ˈɪŋχrɛipən"),
    ("mazzel", "ˈmɑzəl"),
    ("puzzel", "ˈpʏzəl"),
    ("schadevergoeding", "ˈsχaːdəvəɹχudɪŋ"),
    ("kruising", "ˈkrœysɪŋ"),
    ("luxe", "ˈlyksə"),
    ("lijkkist", "ˈlɛikɪst"),
    ("bijdrage", "ˈbɛidraːχə"),
    ("ouderen", "ˈɑudərən"),
    ("geschreeuw", "χəˈsχreːu"),
])
def test_rules_do_not_reach_across_a_boundary(nl, word, ipa):
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, segments", [
    ("binnenkort", "bɪnəŋkɔɹt"),
    ("buitenkant", "bœytəŋkɑnt"),
    ("pistool", "pistoul"),
])
def test_segments_across_a_boundary(nl, word, segments):
    assert nl.transcribe(word).replace("ˈ", "") == segments


# ipadict has a schwa in each of these syllables: inderdaad /ɪn.dər.ˈdaːt/, operatie /oː.pə.ˈraː.tsiː/.
@pytest.mark.parametrize("word, ipa", [
    ("alsjeblieft", "ɑlʃəˈblift"),
    ("inderdaad", "ɪndəɹˈdaːt"),
    ("luitenant", "lœytəˈnɑnt"),
    ("operatie", "oupəˈraːtsi"),
    ("interessant", "ɪntərɛˈsɑnt"),
    ("appartement", "ɑpɑɹtəˈmɛnt"),
    ("boerderij", "buɹdəˈrɛi"),
    ("element", "eiləˈmɛnt"),
    ("illegaal", "ɪləˈχaːl"),
    ("tevreden", "təˈvreidən"),
    ("plezier", "pləˈziːɹ"),
])
def test_medial_pretonic_e_is_a_schwa(nl, word, ipa):
    assert nl.transcribe(word) == ipa


# ipadict: directeur, identiteit and commentaar keep [ɛ] before the cluster.
@pytest.mark.parametrize("word, vowel", [
    ("directeur", "ɛk"), ("identiteit", "ɛnt"), ("commentaar", "ɛnt"), ("agressief", "ɛs"),
])
def test_medial_pretonic_e_before_a_loan_cluster(nl, word, vowel):  # guard
    assert vowel in nl.transcribe(word).replace("ˈ", "")


# ANS §1.2.5.1 for the weak forms; ipadict: zo'n /ˈzoːn/.
@pytest.mark.parametrize("text, ipa", [
    ("in 't huis", "ˈɪn ət ˈɦœys"),
    ("’t is", "ət ˈɪs"),
    ("m'n boek", "mən ˈbuk"),
    ("z’n boek", "zən ˈbuk"),
    ("'s avonds", "əs ˈaːvɔnts"),
    ("zo'n", "ˈzoun"),
    ("foto's", "ˈfoutous"),
    ("auto’s", "ˈɑutous"),
    ("'hallo'", "ɦɑˈlou"),
])
def test_apostrophe_in_running_text(nl, text, ipa):
    assert nl.transcribe(text) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("cafés", "kaːˈfeis"),
    ("Eén", "ˈein"),
    ("écht", "ˈɛχt"),
    ("hét", "ˈɦɛt"),
])
def test_e_acute(nl, word, ipa):
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("lang, word, ipa", [
    ("nl-BE", "beryl", "beːˈril"),
    ("nl-BE", "militair", "miliˈtɛːr̥"),
    ("nl-BE", "foto's", "ˈfoːtoːs"),
    ("nl-NL-x-limburg", "militair", "miliˈtɛːr"),
])
def test_each_variety_keeps_its_own_values(lang, word, ipa):
    assert G2P(lang).transcribe(word) == ipa


@MARK_PLACE
@pytest.mark.parametrize("word, ipa", [("terwijl", "tɛɹˈʋɛil"), ("vanwege", "vɑnˈʋeiχə"), ("ontslaan", "ɔntˈslaːn")])
def test_mark_before_the_stressed_onset(nl, word, ipa):
    assert nl.transcribe(word) == ipa


# A quotation mark is not part of the word. The words cover final devoicing, weak forms, prefixes, -tie and -os.
@pytest.mark.parametrize("lang", ["nl-NL", "nl-BE"])
@pytest.mark.parametrize("quoted", ["'{}'", "’{}’", "‘{}’", "'{}", "{}'", '"{}"'])
def test_a_quoted_word_reads_like_the_bare_word(lang, quoted):
    g2p = G2P(lang)
    for word in ("goed", "heb", "vriend", "slag", "de", "het", "waarom", "gewoon", "terug", "politie", "foto's"):
        assert g2p.transcribe(quoted.format(word)) == g2p.transcribe(word), word


@pytest.mark.parametrize("word, ipa", [
    ("aflevering", "ˈɑfleivərɪŋ"),
    ("opbrengst", "ˈɔbrɛŋst"),
    ("zojuist", "zouˈjœyst"),
    ("optimist", "ɔptiˈmɪst"),
    ("opa's", "ˈoupaːs"),
    ("taxi's", "ˈtɑksis"),
])
def test_stems_and_plurals(nl, word, ipa):
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("opmerking", "ˈɔpmɛɹkɪŋ"),
    ("samenwerking", "ˈsaːmənʋɛɹkɪŋ"),
    ("samenleving", "ˈsaːmənleivɪŋ"),
    ("afdeling", "ˈɑvdeilɪŋ"),
    ("beoordeling", "bəˈoᵊɹdeilɪŋ"),
    ("uitzending", "ˈœytsɛndɪŋ"),
    ("afspelen", "ˈɑfspeilən"),
    ("ingesteld", "ˈɪŋχəstɛlt"),
    ("voorstel", "ˈvoᵊɹstɛl"),
    ("toestel", "ˈtustɛl"),
    ("omzet", "ˈɔmzɛt"),
    ("vrijwel", "ˈvrɛiʋɛl"),
    ("keldervenster", "ˈkɛldəɹvɛnstəɹ"),
    ("winkelcentrum", "ˈʋɪŋkəlsɛntrʏm"),
    ("topsnelheid", "ˈtɔpsnɛlɦɛit"),
    ("eenentwintig", "ˈeinɛntʋɪntəχ"),
    ("maatregel", "ˈmaːtreiχəl"),
    ("onderwereld", "ˈɔndəɹʋeᵊrəlt"),
    ("losgeld", "ˈlɔsχɛlt"),
])
def test_full_e_in_the_second_part_of_a_word(nl, word, ipa):
    """ipadict: the ⟨e⟩ of a stem keeps its full vowel after the stress."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("tekening", "ˈteikənɪŋ"),
    ("wandeling", "ˈʋɑndəlɪŋ"),
    ("handeling", "ˈɦɑndəlɪŋ"),
    ("borstel", "ˈbɔɹstəl"),
    ("duizend", "ˈdœyzənt"),
    ("duizenden", "ˈdœyzəndən"),
    ("appel", "ˈɑpəl"),
])
def test_schwa_of_an_ending_stays(nl, word, ipa):  # guard
    """ipadict: these words have a suffix or a simple stem with a schwa."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("beveiliging", "bəˈvɛiləχɪŋ"),
    ("bevestiging", "bəˈvɛstəχɪŋ"),
    ("uitnodiging", "ˈœytnoudəχɪŋ"),
    ("verdediging", "vəɹˈdeidəχɪŋ"),
])
def test_ig_before_ing_has_a_schwa(nl, word, ipa):
    """ipadict: beveiliging /bə.ˈvɛi.lə.ɣɪŋ/."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("onderneming", "ɔndəɹˈneimɪŋ"),
    ("onderzoeken", "ɔndəɹˈzukən"),
    ("overtuigd", "ouvəɹˈtœyχt"),
    ("overlijden", "ouvəɹˈlɛidən"),
    ("herhalen", "ɦɛɹˈɦaːlən"),
    ("terugkomen", "təˈrʏχkoumən"),
    ("onderzoek", "ˈɔndəɹzuk"),  # guard
    ("onderwerp", "ˈɔndəɹʋɛɹp"),  # guard
    ("overval", "ˈouvəɹvɑl"),  # guard
])
def test_stress_after_a_native_prefix(nl, word, ipa):
    """ANS §1.6.4.4, tables 2 and 3: the stem has the main stress in a prefixed verb. ipadict has each word."""
    assert nl.transcribe(word) == ipa


# The base of each form has its stress in ipadict; -e, -en and the bare stem of -eren do not move it.
@pytest.mark.parametrize("word, ipa", [
    ("controleer", "kɔntrouˈleᵊɹ"),
    ("probeer", "prouˈbeᵊɹ"),
    ("digitale", "diχiˈtaːlə"),
    ("unieke", "yˈnikə"),
    ("studenten", "styˈdɛntən"),
    ("problemen", "prouˈbleimən"),
    ("fantastische", "fɑnˈtɑstisə"),
])
def test_stress_of_inflected_loans(nl, word, ipa):
    """ANS §1.6.4.2 names -eer and -iek as stressed suffixes; ipadict has digitaal, student, probleem and fantastisch /fɑn.ˈtɑs.tiːs/."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("onregelmatig", "ɔnreiχəlˈmaːtəχ"),
    ("congregatie", "kɔŋχreiˈχaːtsi"),
    ("tegengif", "ˈteiχəŋχɪf"),
    ("inmenging", "ˈɪnmɛŋɪŋ"),  # guard
    ("brengen", "ˈbrɛŋən"),  # guard
])
def test_reg_and_ng_across_a_boundary(nl, word, ipa):
    """ipadict: onregelmatig /ɔn.reː.ɣəl.ˈmaː.təx/, tegengif /ˈteː.ɣə.ɣɪf/."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word", ["geregistreerd", "gereguleerd", "geregisseerd", "gereserveerd"])
def test_tense_e_of_the_stem_after_ge(nl, word):
    """ipadict: registreren /reː.ɣiː.ˈstreː.rə/, gereserveerd /xə.reː.zər.ˈveːrt/."""
    assert nl.transcribe(word).startswith("χərei")


# WikiPron (nld, broad) has these rows, with no stress mark: betekent [b ə t eː k ə n t], kruldistels [k r ʏ l d ɪ s t ə l s].
@pytest.mark.parametrize("word, segments", [
    ("betekent", "bəteikənt"),
    ("oefent", "ufənt"),
    ("omes", "ouməs"),
    ("nevenstelling", "neivənstɛlɪŋ"),
    ("slavenstaat", "slaːvənstaːt"),
    ("Ravenstein", "raːvənstɛin"),
    ("glanzende", "χlɑnzəndə"),
    ("kruldistels", "krʏldɪstəls"),
    ("levendige", "leivəndəχə"),
    ("afrekenbaar", "aːfreikənbaːɹ"),
    ("zakmes", "zɑkmɛs"),  # guard
    ("scheermes", "sχeᵊɹmɛs"),  # guard
    ("proces", "prousɛs"),  # guard: ipadict proces /proː.ˈsɛs/
    ("serpent", "sɛɹpɛnt"),  # guard: ipadict serpent /sɛr.ˈpɛnt/
])
def test_schwa_of_an_inflected_form(nl, word, segments):
    assert nl.transcribe(word).replace("ˈ", "") == segments


# An inference: ipadict has the base (tekenen /ˈteː.kə.nə/, procedure /proː.sə.ˈdyː.rə/, ticket /ˈtɪ.kət/, investeerder /ɪn.vɛs.ˈteːr.dər/, openbaar /oː.pə.ˈbaːr/),
# and the endings -t, -d, -s and -e add no full vowel and do not move the stress (ANS §1.6.4.2).
@pytest.mark.parametrize("word, ipa", [
    ("tekent", "ˈteikənt"),
    ("rekent", "ˈreikənt"),
    ("opent", "ˈoupənt"),
    ("zegent", "ˈzeiχənt"),
    ("dames", "ˈdaːməs"),
    ("opnames", "ˈɔpnaːməs"),
    ("procedures", "prousəˈdyːrəs"),
    ("ambulances", "ɑmbyˈlɑnsəs"),
    ("tickets", "ˈtɪkəts"),
    ("bovenste", "ˈbouvənstə"),
    ("omsingeld", "ɔmˈsɪŋəlt"),
    ("openbare", "oupənˈbaːrə"),
    ("herkent", "ɦɛɹˈkɛnt"),
    ("gewelddadige", "χəʋɛlˈdaːdəχə"),
    ("onbeantwoorde", "ɔmbəˈɑntʋoᵊɹdə"),
    ("depressieve", "deiprɛˈsivə"),
    ("investeer", "ɪnvɛˈsteᵊɹ"),
    ("protesteer", "proutɛˈsteᵊɹ"),
])
def test_ending_keeps_the_reading_of_the_base(nl, word, ipa):
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("snijmes", "ˈsnɛimɛs"),  # guard
    ("losgeld", "ˈlɔsχɛlt"),  # guard
    ("ordeproblemen", "ˈɔɹdəproubleimən"),
    ("depressief", "deiprɛˈsif"),
])
def test_full_e_of_the_base_stays(nl, word, ipa):
    """ipadict: snijmes /ˈsnɛi.mɛs/, losgeld /ˈlɔs.xɛlt/, ordeproblemen /ˈɔr.də.proː.bleː.mə/, depressief /deː.prɛ.ˈsiːf/."""
    assert nl.transcribe(word) == ipa


def test_tolerering(nl):
    """WikiPron: tolerering [t oː l ə r eː r ɪ ŋ]. ipadict: tolereren /toː.lə.ˈreː.rə/."""
    assert nl.transcribe("tolerering") == "touləˈreᵊrɪŋ"


@pytest.mark.parametrize("word, ending", [
    ("raket", "raːˈkɛt"),
    ("loket", "louˈkɛt"),
    ("tourniquet", "niˈkɛt"),
    ("raketten", "raːˈkɛtən"),
    ("ticket", "ˈtɪkət"),  # guard
    ("basket", "ˈbɑskət"),
    ("activiteitenpakket", "ənpɑkɛt"),  # guard: the stress is not in pakket
    ("kerstpakket", "ˈkɛɹstpɑkɛt"),  # guard
])
def test_stress_of_words_in_ket(nl, word, ending):
    """ipadict: raket /raː.ˈkɛt/, tourniquet /tuːr.niː.ˈkɛt/, raketten /raː.ˈkɛ.tə/, basket /ˈbɑs.kət/, kerstpakket /ˈkɛrst.pɑ.kɛt/."""
    assert nl.transcribe(word).endswith(ending)


@pytest.mark.parametrize("word, ipa", [
    ("onafgedaan", "ɔˈnɑfχədaːn"),
    ("onafgelost", "ɔˈnɑfχəlɔst"),
    ("onafgerond", "ɔˈnɑfχərɔnt"),
    ("onafgesloten", "ɔˈnɑfχəsloutən"),
    ("onafgehandeld", "ɔˈnɑfχəɦɑndəlt"),
    ("onafgebroken", "ɔˈnɑfχəbroukən"),  # guard
    ("onafhankelijk", "ɔnɑfˈɦɑŋkələk"),  # guard
])
def test_stress_after_onaf(nl, word, ipa):
    """ipadict: onafgedaan /ɔn.ˈɑf.xə.daːn/, onafgelost /ɔn.ˈɑf.xə.lɔst/, onafhankelijk /ɔn.ɑf.ˈhɑŋ.kə.lək/. onafgerond, onafgesloten and onafgehandeld are inferences from the same prefix."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("onevenredig", "ɔneivənˈreidəχ"),
    ("onevenredige", "ɔneivənˈreidəχə"),
    ("onevenwicht", "ˈɔneivənʋɪχt"),
    ("onenigheden", "ɔˈneinəχɦeidən"),
    ("oneven", "ˈɔneivən"),  # guard
    ("oneerlijk", "ɔˈneᵊɹlək"),  # guard
])
def test_on_before_even_and_enig(nl, word, ipa):
    """ipadict: onevenredig /ɔn.eː.vən.ˈreː.dəx/, onenig /ɔn.ˈeː.nəx/, oneven /ˈɔn.eː.və/. onevenredige and onenigheden have the ending of the same words (ANS §1.6.4.2). The stress of onevenwicht is an inference from onbegrip /ˈɔm.bə.ɣrɪp/."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("kwispelen", "ˈkʋɪspələn"),
    ("haspelen", "ˈɦɑspələn"),
    ("lispelen", "ˈlɪspələn"),
    ("smiespelen", "ˈsmispələn"),
    ("verhaspelen", "vəɹˈɦɑspələn"),
    ("gelispel", "χəˈlɪspəl"),
    ("gospel", "ˈχɔspəl"),
    ("mispelboom", "ˈmɪspəlboum"),
    ("voorspel", "ˈvoᵊɹspɛl"),  # guard
])
def test_schwa_of_nouns_and_verbs_in_spel(nl, word, ipa):
    """ipadict: kwispelen /ˈkʋɪs.pə.lə/, haspelen /ˈhɑs.pə.lə/, lispelen /ˈlɪs.pə.lə/, smiespelen /ˈsmiːs.pə.lə/, verhaspelen /vər.ˈhɑs.pə.lə/, gelispel /xə.ˈlɪs.pəl/, gospel /ˈɡɔs.pəl/, mispelboom /ˈmɪs.pəl.boːm/, voorspel /ˈvoːr.spɛl/."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("nestel", "ˈnɛstəl"),
    ("genesteld", "χəˈnɛstəlt"),
    ("pustel", "ˈpʏstəl"),
    ("bostel", "ˈbɔstəl"),
    ("voorstel", "ˈvoᵊɹstɛl"),  # guard
    ("ingesteld", "ˈɪŋχəstɛlt"),  # guard
])
def test_schwa_of_nouns_in_stel(nl, word, ipa):
    """ipadict: nestel /ˈnɛs.təl/, pustel /ˈpʉs.təl/, bostel /ˈbɔs.təl/, voorstel /ˈvoːr.stɛl/, ingesteld /ˈɪŋ.ɣə.stɛlt/. genesteld has the schwa of nestelen /ˈnɛs.tə.lə/."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("luistervink", "ˈlœystəɹvɪŋk"),
    ("monsterverbond", "ˈmɔnstəɹvəɹbɔnt"),
    ("luisterverhaal", "ˈlœystəɹvəɹɦaːl"),
    ("schipperse", "ˈsχɪpəɹsə"),
    ("uitsterven", "ˈœytstɛɹvən"),  # guard
])
def test_er_before_a_second_part(nl, word, ipa):
    """ipadict: luistervink /ˈlœys.tər.vɪŋk/, monsterverbond /ˈmɔn.stər.vər.bɔnt/, schipperse /ˈsxɪ.pər.sə/, uitsterven /ˈœyt.stɛr.və/. luisterverhaal has the same first part."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("geldboete", "ˈχɛldbutə"),
    ("halfzoete", "ˈɦɑlfsutə"),
    ("oudtante", "ˈɑutɑntə"),
    ("aanverwante", "ˈaːnvəɹʋɑntə"),
    ("kwartfinale", "ˈkʋɑɹtfinaːlə"),
    ("geesteszieke", "ˈχeistəsikə"),
    ("schoolkranten", "ˈsχoulkrɑntən"),
    ("tussenschakel", "ˈtʏsənsχaːkəl"),
    ("opgeviste", "ˈɔpχəvɪstə"),
    ("uitgewiste", "ˈœytχəʋɪstə"),
    ("tandraderen", "ˈtɑndraːdərən"),
    ("politieke", "pouliˈtikə"),  # guard
    ("interessante", "ɪntərɛˈsɑntə"),  # guard
])
def test_stress_of_compounds(nl, word, ipa):
    """ipadict: geldboete /ˈxɛld.buː.tə/, oudtante /ˈɑu.tɑn.tə/, aanverwante /ˈaːn.vər.ʋɑn.tə/, kwartfinale /ˈkʋɑrt.fiː.naː.lə/, geesteszieke /ˈxeːs.tə.siː.kə/, tussenschakel /ˈtʉ.sə.sxaː.kəl/, schoolkrant /ˈsxoːl.krɑnt/, tandrad /ˈtɑnd.rɑt/. The stress of the first part in the other compounds and participles is an inference from these words."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("autohandelaars", "ˈɑutouɦɑndəlaːɹs"),
    ("wapenhandelaars", "ˈʋaːpənɦɑndəlaːɹs"),
    ("lichtschakel", "ˈlɪχtsχaːkəl"),
    ("tussenschakels", "ˈtʏsənsχaːkəls"),
    ("terugvinden", "təˈrʏχfɪndən"),
    ("terugvallen", "təˈrʏχfɑlən"),
    ("bedelaars", "ˈbeidəlaːɹs"),  # guard
    ("vrijmetselaars", "vrɛiˈmɛtsəlaːɹs"),  # guard
    ("onnozelaars", "ɔˈnouzəlaːɹs"),  # guard
    ("mirakel", "miːˈraːkəl"),  # guard
])
def test_stress_of_words_in_elaars_and_akel(nl, word, ipa):
    """ipadict: autohandelaar /ˈɑu.toː.hɑn.də.laːr/, tussenschakel /ˈtʉ.sə.sxaː.kəl/, terugvinden /tə.ˈrʉx.fɪn.də/, terugvallen /tə.ˈrʉx.fɑ.lə/, bedelaar /ˈbeː.də.laːr/, vrijmetselaar /vrɛi.ˈmɛt.sə.laːr/, onnozelaar /ɔ.ˈnoː.zə.laːr/. The plural keeps the stress of the singular. wapenhandelaars and lichtschakel are inferences from these compounds."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("terugval", "təˈrʏχfɑl"),
    ("terugvinden", "təˈrʏχfɪndən"),
    ("terugvoeren", "təˈrʏχfurən"),
    ("terugverdienen", "təˈrʏχfəɹdinən"),
    ("terugkomen", "təˈrʏχkoumən"),  # guard
    ("vliegveld", "ˈvliχfɛlt"),  # guard
])
def test_terug_ends_its_own_syllable(nl, word, ipa):
    """ipadict: terugval /tə.ˈrʉx.fɑl/, terugvinden /tə.ˈrʉx.fɪn.də/, terugvoeren /tə.ˈrʉx.fuː.rə/, terugverdienen /tə.ˈrʉx.fər.diː.nə/."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("dashboard", "ˈdɑʃbouɑɹt"),
    ("gecrasht", "χəˈkrɑʃt"),
    ("workshop", "ˈʋɔɹkʃɔp"),
    ("talkshow", "ˈtɑlkʃɔʋ"),
    ("slaapshirt", "ˈslaːpʃɪɹt"),
    ("huishouden", "ˈɦœysɦɑudən"),  # guard
    ("bedrijfshygiene", "bəˈdrɛifsɦiχinə"),  # guard
    ("bondshotel", "ˈbɔntsɦoutəl"),  # guard
    ("loshaken", "ˈlɔsɦaːkən"),  # guard
    ("ijshockey", "ˈɛisɦɔkəi"),  # guard
    ("grasshopper", "ˈχrɑsɦɔpəɹ"),  # guard
    ("molshopen", "ˈmɔlsɦoupən"),  # guard
    ("vuilnishopen", "ˈvœylnɪsɦoupən"),  # guard
    ("damesshirt", "ˈdaːməsɦɪɹt"),  # guard: no sound is lost
])
def test_english_sh_inside_a_word(nl, word, ipa):
    """The consonant [ʃ] is that of ipadict: dashboard /ˈdɛʃ.bɒːrt/, workshop /ˈʋʉrk.ʃɔp/, talkshow /ˈtɒːk.ʃoːʋ/. The English vowels of these words need a lexicon entry."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("verkoopprijs", "ˈvɛɹkouprɛis"),
    ("verkooppunt", "ˈvɛɹkoupʏnt"),
    ("verkoopcijfers", "ˈvɛɹkoupsɛifəɹs"),
    ("verkooppunten", "ˈvɛɹkoupʏntən"),
    ("verkoopster", "vəɹˈkoupstəɹ"),  # guard
    ("verkopen", "vəɹˈkoupən"),  # guard
    ("uitverkoop", "ˈœytfəɹkoup"),  # guard
])
def test_stress_of_compounds_with_the_noun_verkoop(nl, word, ipa):
    """ipadict: verkoopprijs /ˈvɛr.koː.prɛis/, verkooppunt /ˈvɛr.koː.pʉnt/, verkoopster /vər.ˈkoːp.stər/, uitverkoop /ˈœyt.fər.koːp/. verkoopcijfers and verkooppunten are inferences from the other compounds."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("aangezwengeld", "ˈaːŋχəzʋɛŋəlt"),
    ("gemangeld", "χəˈmɑŋəlt"),
    ("gerangeld", "χəˈrɑŋəlt"),
    ("gejengeld", "χəˈjɛŋəlt"),
    ("gebengeld", "χəˈbɛŋəlt"),
    ("gegorgeld", "χəˈχɔɹχəlt"),
    ("prijzengeld", "ˈprɛizəŋχɛlt"),
])
def test_geld_and_verbs_in_gelen(nl, word, ipa):
    """ipadict: jengelen /ˈjɛ.ŋə.lə/, gorgelen /ˈxɔr.ɣə.lə/, prijzengeld /ˈprɛi.zə.ɣɛlt/. The participles have the schwa of the infinitive."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("onbegrip", "ˈɔmbəχrɪp"),
    ("onbehagen", "ˈɔmbəɦaːχən"),
    ("onverstand", "ˈɔnvəɹstɑnt"),
    ("onverlaat", "ˈɔnvəɹlaːt"),
    ("onderdruk", "ˈɔndəɹdrʏk"),
    ("mijnentwil", "ˈmɛinəntʋɪl"),
    ("onzentwil", "ˈɔnzəntʋɪl"),
    ("gejodel", "χəˈjoudəl"),
    ("onbekend", "ɔmbəˈkɛnt"),  # guard
    ("eenentwintig", "ˈeinɛntʋɪntəχ"),  # guard
])
def test_nouns_with_an_initial_stress(nl, word, ipa):
    """ipadict: onbegrip /ˈɔm.bə.ɣrɪp/, onbehagen /ˈɔm.bə.haː.ɣə/, onverstand /ˈɔn.vər.stɑnt/, onverlaat /ˈɔn.vər.laːt/, onderdruk /ˈɔn.dər.drʉk/, mijnentwil /ˈmɛi.nənt.ʋɪl/, onzentwil /ˈɔn.zənt.ʋɪl/, gejodel /xə.ˈjoː.dəl/."""
    assert nl.transcribe(word) == ipa


@pytest.mark.parametrize("word, ipa", [
    ("lemmet", "ˈlɛmət"),
    ("target", "ˈtɑɹχət"),
    ("starlet", "ˈstɑɹlət"),
    ("omzet", "ˈɔmzɛt"),  # guard
])
def test_schwa_before_a_final_t(nl, word, ipa):
    """ipadict: lemmet /ˈlɛ.mət/, target /ˈtɑr.ɣət/, starlet /ˈstɑr.lət/, omzet /ˈɔm.zɛt/."""
    assert nl.transcribe(word) == ipa
