<a href="https://vedicscriptures.github.io/docs/samaveda/"><img align="right" width="250" src="https://vedicscriptures.github.io/assets/images/covers/samaveda.webp" alt="A singer marking the pitch of a chant"></a>

# Samaveda API

The [Samaveda API](https://vedicscriptures.github.io/samaveda/) serves the 1,875 mantras of the Kauthuma Samhita in Devanagari with the source’s Sama accent signs. The Purvarchika contains mantras 1–650 and the Uttararchika continues from 651 to 1,875.

[Reader & API reference](https://vedicscriptures.github.io/docs/samaveda/) · [JSON index](https://vedicscriptures.github.io/samaveda/) · [Playground](https://vedicscriptures.github.io/?resource=samaveda/kauthuma/uttararchika/651#playground) · [Kaggle download](https://www.kaggle.com/datasets/ptprashanttripathi/samaveda-api-database)

**Read the opening mantra of the Uttararchika**

```sh
curl -fsSL https://vedicscriptures.github.io/samaveda/kauthuma/uttararchika/651/
```

| GET endpoint                                                                                                  | Response                                 |
| ------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| [/samaveda/](https://vedicscriptures.github.io/samaveda/)                                                     | Available editions                       |
| [/samaveda/kauthuma/](https://vedicscriptures.github.io/samaveda/kauthuma/)                                   | The two archikas and their number ranges |
| [/samaveda/kauthuma/purvarchika/](https://vedicscriptures.github.io/samaveda/kauthuma/purvarchika/)           | The first 650 mantras in order           |
| [/samaveda/kauthuma/uttararchika/](https://vedicscriptures.github.io/samaveda/kauthuma/uttararchika/)         | The remaining 1,225 mantras in order     |
| [/samaveda/kauthuma/uttararchika/651/](https://vedicscriptures.github.io/samaveda/kauthuma/uttararchika/651/) | The opening mantra of the Uttararchika   |

## Dataset layout

`data/kauthuma/index.json` describes the edition and its two archikas. Each mantra has its own `data/kauthuma/<archika>/<mantra>/index.json`, using the edition’s continuous numbering.

The `reference` identifies Samaveda, the Kauthuma recension and the archika and mantra numbers applicable to the record. Purvarchika mantras give their subarchika, with prapathaka and dashati where applicable. Uttararchika mantras give their prapathaka, ardha and printed local number.

## Source and license

_Sāmaveda Saṃhitā_, Kauthuma recension, Pūrvārcika and Uttarārcika. [Dataset license](LICENSE) · [Transcription notice](NOTICE.md)

The import separates each mantra from the printed number, section headings, cross-references and end annotations. It preserves the source’s line breaks within mantras, accent signs, punctuation and parenthetical readings. In the Uttararchika, `number` is the continuous number used in URLs. The additional `local_number` reproduces the number printed within its group. The index and sequence place the start of prapathaka 6 at 1,347, where the transcription’s subsection heading says 1,346.

Three mantras (315, 371 and 562) contain the private-use character U+F131 in the source. It is preserved and identified in each record’s `source_note`. Its appearance depends on the font.

## Reproduce the dataset

Maintainers can refresh this dataset using a sibling checkout of the private `scaraper` repository. From this dataset checkout, run `python3 ../scaraper/scripts/import_samaveda.py`. The importer checks the revision and its SHA-256 digest before writing the [two archika folders](data/kauthuma). The website builds the static JSON API from this repository.

## Regenerating IAST

The `iast` field gives the Roman reading of each numbered Sanskrit passage. After importing Sanskrit, run `python scripts/update_iast.py ../samaveda` from a sibling website checkout with `indic-transliteration==2.3.110` installed. Add `--check` to verify every field against its source. [Generator and conventions](https://github.com/vedicscriptures/vedicscriptures.github.io#languages-and-translation-editions)
