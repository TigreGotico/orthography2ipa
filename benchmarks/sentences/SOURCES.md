# Sentences

<!-- agent-hint
covers: the source, the licence, the selection and the score of the sentences in `benchmarks/sentences/`
source: `benchmarks/sentences/*.tsv`, `scripts/score_sentences.py`
generated: no
verify: `PYTHONPATH=$PWD python -m pytest tests/test_snapshot_readings.py`
see: `benchmarks/README.md`
-->

Each file holds 300 sentences of one variety. The columns are `id`, `text`, `source`, `source_id_or_url`, `licence` and `tags`.

CC BY and CC BY-SA text needs attribution, so keep the source and licence columns when you copy a row. A CC BY-SA row keeps its licence in a copy.

## Sources

| Variety | Source | URL | Licence, and where it is stated | Why the text is of this variety |
| :--- | :--- | :--- | :--- | :--- |
| nl-NL | Rijksoverheid.nl FAQ pages | https://www.rijksoverheid.nl/ | CC0 1.0 (https://www.rijksoverheid.nl/copyright) | Publisher is the government of the Netherlands. |
| nl-NL | CBS news releases, 2015 and later | https://www.cbs.nl/nl-nl/nieuws | CC BY 4.0, cite CBS (https://www.cbs.nl/nl-nl/over-ons/website/copyright) | Publisher is Statistics Netherlands. |
| pt-PT | UD Portuguese-Bosque, sentence IDs `CP*` only | https://github.com/UniversalDependencies/UD_Portuguese-Bosque | CC BY-SA 4.0 (LICENSE.txt) | The README says that the treebank has a European (CETEMPublico) and a Brazilian (CETENFolha) part. The `# source =` line of the `CP` sentences names CETEMPúblico. |
| pt-PT | Portuguese Wikipedia | https://pt.wikipedia.org/ | CC BY-SA 4.0 (the site's `rightsinfo` API) | The page or its talk page carries `Predefinição:Português europeu` and not the Brazilian one. |
| pt-BR | UD Portuguese-Porttinari (base) | https://github.com/UniversalDependencies/UD_Portuguese-Porttinari | CC BY 4.0 (README, LICENSE.txt) | The README describes a Brazilian Portuguese treebank of news text. |
| pt-BR | Portuguese Wikipedia | https://pt.wikipedia.org/ | CC BY-SA 4.0 (as above) | `Predefinição:Português brasileiro` and not the European one. |
| it-IT | Tatoeba, Italian | https://tatoeba.org/ | CC BY 2.0 FR (https://tatoeba.org/en/terms_of_use). The author name is in `source_id_or_url`. | The author declares Italian at level 5 (native). This does not prove the country. |
| it-IT | Common Voice `server/data/it` (`sentence-collector.txt`, `wiki.it.txt`) | https://github.com/common-voice/common-voice | CC0 for the sentences (README, "Licensing and content source"). The code is MPL 2.0. | Italian locale. |
| it-IT | Italian Wikipedia, random pages | https://it.wikipedia.org/ | CC BY-SA 4.0 (`rightsinfo` API) | Italian-language project. |
| en-GB | GOV.UK guides, detailed guides and answers | https://www.gov.uk/ | Open Government Licence v3.0 (https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). The page says it is compatible with CC BY 4.0. Terms: https://www.gov.uk/help/terms-conditions | Publisher is the UK government. |
| en-GB | English Wikipedia | https://en.wikipedia.org/ | CC BY-SA 4.0 (`rightsinfo` API) | The page carries `Use British English` and not `Use American English`. |
| en-US | NASA press releases | https://www.nasa.gov/ | US government work. The NASA media page (https://www.nasa.gov/nasa-brand-center/images-and-media/) says that NASA content is "generally not subject to copyright in the United States". Its list names media files and does not name text. | Publisher is a US agency. |
| en-US | English Wikipedia | https://en.wikipedia.org/ | CC BY-SA 4.0 | `Use American English` and not the British one. |

The licence of a UD treebank is the statement of its authors. The text comes from newspapers: Público in Bosque, and Folha de S.Paulo in Porttinari.

## Expected readings

`nl-NL.gold.tsv` holds the reading of each spoken word in the sentences `nl-NL-001` to `nl-NL-050`. The readings come from dictionaries. No phonemizer makes them, so they can measure one.

| Column | Content |
| :--- | :--- |
| `sentence_id` | The `id` of the sentence. |
| `n` | The number of the spoken word in the sentence, from 1. |
| `written` | The word as the sentence has it, without the punctuation around it. |
| `spoken` | The lower-case word that a Dutch reader says. |
| `reading` | The reading in the notation of the dictionary. ` \| ` separates variants. ` + ` separates parts. |
| `match` | What the reading covers: `full`, `stem`, `parts` or `unknown`. |
| `source` | `INT`, `nl.wiktionary`, `en.wiktionary` or `parts`. |
| `address` | The INT headword, the Wiktionary page, or the headwords of the parts. |
| `note` | The choice that was made, if there is one. |

Values of `match`:

- `full`: the reading is the whole spoken word. It can lack a final `-n`.
- `stem`: the reading is the headword or another form. The ending differs. A form is also `stem` when the word does not contain the infinitive ending of the reading.
- `parts`: the reading holds the readings of the parts. It has no stress for the whole word.
- `unknown`: no source has a reading.

A scorer compares only `full` rows as words.

| Source | URL | Licence, and where it is stated |
| :--- | :--- | :--- |
| `INT`: Dutch pronunciation data of the Instituut voor de Nederlandse Taal, file `data/nl.txt` of ipa-dict | https://github.com/open-dict-data/ipa-dict | CC BY, no version given (README, "Credits"). The README says that the data is an automated conversion with no manual correction of the entire set. |
| Dutch Wiktionary | https://nl.wiktionary.org/ | CC BY-SA 4.0 (the site's `rightsinfo` API) |
| English Wiktionary | https://en.wiktionary.org/ | CC BY-SA 4.0 (the site's `rightsinfo` API) |

A row with a Wiktionary reading keeps CC BY-SA 4.0 in a copy.

Rules:

- One row holds one spoken word. A number or a `+` sign gives the words that a newsreader says. These rows repeat `written`. The two rows of `SSN/TIN` repeat it too.
- A letter word gives one row with the note `letters`.
- A reading is a copy. Notation, stress marks and syllable dots stay as the dictionary prints them. Some Wiktionary readings write stress with an ASCII apostrophe.
- The sources have this order: INT, Dutch Wiktionary, English Wiktionary. The first source with a reading wins.
- A homograph gets the reading that the sentence needs. The note says why.
- A small word such as `de` or `het` gets its dictionary form. A scorer must accept its weak forms.
- An inflected form with no reading gets the reading of its headword. The note names the headword and the ending.
- A compound with no reading gets the source `parts`: the readings of its parts.
- A word with no source gets `UNKNOWN`.

## Score

`scripts/score_sentences.py` compares the readings of `orthography2ipa` with each `<code>.gold.tsv`. It writes `benchmarks/results_sentences.json`.

```bash
PYTHONPATH=$PWD python scripts/score_sentences.py --write
PYTHONPATH=$PWD python scripts/score_sentences.py --check
```

The script needs the package `o2i-lexicons`. `--write` writes the file. `--check` exits with code 1 when the file differs from a fresh run. A new version of `orthography2ipa` or of `o2i-lexicons` also makes a difference, because the file records both versions.

### What is measured

The scorer reads each `spoken` word of a `full` row alone, because the gold is the reading of the word alone. It does not read the sentence, so the score has no sandhi and no choice of a homograph from its context.

It reads each word two times: with the packaged lexicon and fragments, and with the fragments only.

For each language the file counts the words with the right sounds, with the right stress and with both. A word has the right sounds or stress when one variant of the gold agrees. A sound in brackets gives two variants, with the sound and without it. It has both when one variant agrees on the two.

The stress is the number of the stressed syllable. A word of one syllable always has the right stress. A weak form that `orthography2ipa` writes without a mark, for example *hebben*, has the right stress too. `unmarked` lists these words, so that a lost mark is visible. A gold with no stress mark in any variant states no stress, and each stress agrees with it.

`words` holds each row of the gold in order. `wrong` lists the words that do not have both with the lexicon, the most frequent first.

### What is not scored

The rows with the match `stem`, `parts` and `unknown` are not scored. A row with the note `letters`, for example *CBS*, is not scored either: `text2spoken` writes its letter names before `orthography2ipa` reads them. `not_scored` counts each kind.

Secondary stress and syllable dots are not compared.

### Folds

`benchmarks/sentence_folds.json` holds the folds of each language. A fold makes two notations of one sound equal. It never makes two different sounds equal.

Each fold is a regular expression `from`, a replacement `to` and a `reason`. The folds apply in order. A fold with `side` applies only to the gold (`gold`) or only to the reading of `orthography2ipa` (`ours`). A fold with `source` applies only to the rows of that source.

## Selection

1. The sentences of each source are shuffled with a fixed seed and filtered by length, topic and variety. A sentence with the phone number of a person or an office is left out.
2. At most 4 sentences come from one web page, plus 2 with a homograph.
3. Each source gives an equal share of the 300.
4. The selection fills a target for each tag first: 36 homographs, 36 loanwords, 26 hyphens, 48 numbers and 48 names.

The targets make tagged words more frequent than in ordinary text. A score on this set is not a score on ordinary text.

## Limits of the tags

- `name`: from the treebank `PROPN` mark for Bosque and Porttinari. For other sources it is a capital letter after the first word, so a name that starts a sentence is often not tagged.
- `number`: a digit or a number word, ordinals and month names included.
- `homograph`: the word is in the list. The tag does not say which reading the sentence needs. Many are noun and verb pairs that occur here mostly as nouns (nl `onderzoek`, `onderhoud`; pt `governo`, `jogo`; en `contract`, `record`).
- `loan`: the word is in the list.
- `hyphen`: a hyphen or an apostrophe in or next to a word.
