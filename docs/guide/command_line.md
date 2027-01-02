# Use the command line

<!-- agent-hint
covers: one example for each subcommand of the `orthography2ipa` command: list, info, transcribe, syllables, distance and validate
source: `orthography2ipa/cli.py`, `orthography2ipa/transforms.py:available_profiles`
generated: no
verify: `PYTHONPATH=$PWD python scripts/gen_reference_docs.py --check`
see: `docs/reference/cli.md`, `docs/guide/getting_started.md`
-->

The package installs one command, `orthography2ipa`, with six subcommands. Start with the one that gives IPA:

```text
$ orthography2ipa transcribe pt-PT "olá mundo"
/ɔˈla ˈmũdu/
```

The command prints the IPA between slashes. Every subcommand except `syllables` takes `--json` for output that a program can read. [cli.md](../reference/cli.md) holds the exact `--help` text of each subcommand. This page gives one run of each. The `--version` option prints the installed version:

```text
$ orthography2ipa --version
orthography2ipa <version>
```

## transcribe

`transcribe CODE TEXT` turns the text into IPA. The code goes through the same lookup as `G2P(code)`, so a regional tag that has no spec gives the nearest spec ([lects_and_fallback.md](lects_and_fallback.md)). The lect changes the output:

```text
$ orthography2ipa transcribe pt-BR "olá mundo"
/oˈla ˈmũdu/
$ orthography2ipa transcribe en-NZ "hello"
/ˈhɛləʊ/
```

A stub spec has no grapheme table, so it prints an empty transcription between the slashes:

```text
$ orthography2ipa transcribe mwr "राम"
//
```

`--search beam` keeps the alternatives of each word, with a score for each one. `--beam-width` sets the number of alternatives; the default is 8:

```text
$ orthography2ipa transcribe pt-PT "olá mundo" --search beam --beam-width 4
/ɔˈla ˈmũdu/
olá:
  /ɔla/  (score: 0.0)
  /ula/  (score: 1.0)
  /ɔɫa/  (score: 1.0)
  /uɫa/  (score: 2.0)
mundo:
  /mũdu/  (score: 0.0)
  /mundu/  (score: 1.0)
  /mũdo/  (score: 1.0)
  /mũdɔ/  (score: 2.0)
```

`--dialect-profile NAME` rewrites the final IPA with a dialect profile. The profile `porto` gives /b/ for /v/, and `algarve_barlavento` changes the vowels and drops the final vowel of `vinho`. A name that no profile has raises `KeyError`:

```text
$ orthography2ipa transcribe pt-PT "vaca vinho"
/ˈvakɐ ˈviɲu/
$ orthography2ipa transcribe pt-PT "vaca vinho" --dialect-profile porto
/ˈbakɐ ˈbiɲu/
$ orthography2ipa transcribe pt-PT "vaca vinho" --dialect-profile algarve_barlavento
/ˈvɔkɐ ˈviɲ/
```

`--lexicon PATH` gives the engine a lexicon: a TSV file with one `word<TAB>ipa` row for each word ([lexicon.md](lexicon.md)). The engine reads it before the rules. Here `en-GB.tsv` holds the one row `nation<TAB>ˈneɪʃn̩`:

```text
$ orthography2ipa transcribe en-GB "nation"
/ˈneɪʃən/
$ orthography2ipa transcribe en-GB "nation" --lexicon en-GB.tsv
/ˈneɪʃn̩/
```

A row that is faulty gives a warning with its line number on the error output, and the command continues with the rows that it can use. A file that the command cannot read ends it with exit code 1.

`--json` gives the IPA of the whole text and of each word. The `candidates` list of a word holds the alternatives when the search is `beam`:

```text
$ orthography2ipa transcribe pt-PT "olá mundo" --json
{
  "lang": "pt-PT",
  "ipa": "ɔˈla ˈmũdu",
  "words": [
    {
      "word": "olá",
      "ipa": "ɔˈla",
      "candidates": []
    },
    {
      "word": "mundo",
      "ipa": "ˈmũdu",
      "candidates": []
    }
  ]
}
```

## syllables

`syllables CODE TEXT` prints the text with `.` between the written syllables. The second line holds the 0-based index of the stressed syllable of each word, and -1 means that the word has no stress mark:

```text
$ orthography2ipa syllables pt-PT "olá mundo"
o.lá mun.do
1 0
```

The word `olá` has its stress on the syllable with index 1, and `mundo` on the syllable with index 0. The default `--mode written` splits the spelling. `--mode phonological` splits the syllables of the transcription, so a double consonant letter splits where it is pronounced:

```text
$ orthography2ipa syllables pt-PT "carro passo"
car.ro pas.so
0 0
$ orthography2ipa syllables pt-PT "carro passo" --mode phonological
ca.rro pa.sso
0 0
```

## list

`list` prints one registered code on each line. `--json` prints the same codes as a JSON list. `--families` groups the codes by language family, and `--family NAME` keeps one family. The list has about 7,400 codes, and the first three are:

```text
$ orthography2ipa list | head -3
aa
aaa
aab
$ orthography2ipa list --family "Eastern Romance"
Indo-European > Italic > Romance > Eastern Romance: ro-RO, ruo, rup
```

## info

`info CODE` prints the name, family, script, quality tier and counts of one spec:

```text
$ orthography2ipa info pt-PT
Code:    pt-PT
Name:    European Portuguese
Family:  Indo-European > Italic > Romance > Ibero-Romance
Script:  Latin
Quality: research
Graphemes:  80
Allophones: 38
Ancestors:  pt-PT-x-medieval (parent)
Sources:    16
```

`--graphemes` prints only the grapheme map, `--allophones` prints only the allophone map, and `--json` prints the whole spec:

```text
$ orthography2ipa info pt-PT --graphemes | head -4
       'a' → a, ɐ
      'ai' → aj
      'au' → aw
       'b' → b
$ orthography2ipa info pt-PT --allophones | head -4
       a → a
       b → b, β
       d → d, ð
       e → e
```

## distance

`distance CODE1 CODE2` measures how far two languages are apart. The numbers run from 0.0 (identical) to 1.0. The grapheme line measures spelling and is not part of the combined number. [distance.md](distance.md) explains each axis:

```text
$ orthography2ipa distance pt-PT pt-BR
European Portuguese (pt-PT) ↔ Brazilian Portuguese (pt-BR)
  combined:   0.0511
  inventory:  0.0172
  allophone:  0.8980
  grapheme:   0.0214   (orthography — not part of combined)
```

`--json` prints the values of each axis with more digits.

## validate

`validate` checks language spec files against the schema. With a code it checks one spec, and without a code it checks all of them. The command exits with 0 when every spec is valid:

```text
$ orthography2ipa validate pt-PT
1 valid, 0 invalid (1 specs checked)
$ orthography2ipa validate
<N> valid, 0 invalid (<N> specs checked)
```

`<N>` is a count of specs. It is higher than the length of `list` because the check also covers the clade nodes of the classification. `--json` prints the report as `ok`, `failures`, `passed` and `failed`.

---
[← Compile a spec and run the IR in Python and in Lua](run_ir_in_lua.md) · [Home](../index.md) · [Lexicons and forced pronunciations →](lexicon.md)
