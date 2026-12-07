<a href="https://vedicscriptures.github.io/docs/samaveda/"><img align="right" width="250" src="https://vedicscriptures.github.io/assets/images/covers/samaveda.webp" alt="A singer marking the pitch of a chant"></a>

# Samaveda API

The [Samaveda API](https://vedicscriptures.github.io/samaveda/) serves the 1,875 mantras of the Kauthuma Samhita in Devanagari with the source’s Sama accent signs. The Purvarchika contains mantras 1–650 and the Uttararchika continues from 651 to 1,875.

[Reader & API reference](https://vedicscriptures.github.io/docs/samaveda/) · [JSON index](https://vedicscriptures.github.io/samaveda/) · [Playground](https://vedicscriptures.github.io/?resource=samaveda/kauthuma/uttararchika/651#playground) · [Kaggle download](https://www.kaggle.com/datasets/ptprashanttripathi/samaveda-api-database)

**Read the opening mantra of the Uttararchika**

```sh
curl -fsSL https://vedicscriptures.github.io/samaveda/kauthuma/uttararchika/651/
```

| GET endpoint | Response |
| --- | --- |
| [/samaveda/](https://vedicscriptures.github.io/samaveda/) | Available editions |
| [/samaveda/kauthuma/](https://vedicscriptures.github.io/samaveda/kauthuma/) | The two archikas and their number ranges |
| [/samaveda/kauthuma/purvarchika/](https://vedicscriptures.github.io/samaveda/kauthuma/purvarchika/) | The first 650 mantras in order |
| [/samaveda/kauthuma/uttararchika/](https://vedicscriptures.github.io/samaveda/kauthuma/uttararchika/) | The remaining 1,225 mantras in order |
| [/samaveda/kauthuma/uttararchika/651/](https://vedicscriptures.github.io/samaveda/kauthuma/uttararchika/651/) | The opening mantra of the Uttararchika |

## Source and license

The accented text is credited to the Sanskrit Wikisource contributors and redistributed under [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/). The [complete accented transcription, revision 231091](https://sa.wikisource.org/w/index.php?oldid=231091), supplies the Sanskrit. The [Kauthuma index](https://sa.wikisource.org/w/index.php?oldid=364594) and [Uttararchika index](https://sa.wikisource.org/w/index.php?oldid=339439) document the continuous numbering.

The import separates each mantra from the printed number, section headings, cross-references and end annotations. It preserves the source’s line breaks within mantras, accent signs, punctuation and parenthetical readings. In the Uttararchika, `number` is the continuous number used in URLs. The additional `local_number` reproduces the number printed within its group. The index and sequence place the start of prapathaka 6 at 1,347, where the transcription’s subsection heading says 1,346.

Three mantras (315, 371 and 562) contain the private-use character U+F131 in the source. It is preserved and identified in each record’s `source_note`. Its appearance depends on the font.

## Reproduce the dataset

Run `python3 scripts/import_samaveda.py` with Python 3.9 or later and an internet connection. The importer checks the revision and its SHA-256 digest before writing the [two canonical archika files](editions/kauthuma/archikas). The website builds the static JSON API from this repository.

## Regenerating IAST

The `iast` field gives the Roman reading of each numbered Sanskrit passage. After importing Sanskrit, run `python scripts/update_iast.py ../samaveda` from a sibling website checkout with `indic-transliteration==2.3.110` installed. Add `--check` to verify every field against its source. [Generator and conventions](https://github.com/vedicscriptures/vedicscriptures.github.io#languages-and-translation-editions)
