"""Reproduce the Kauthuma Samhita from its pinned Sanskrit Wikisource revision."""

import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


EDITION = Path(__file__).resolve().parents[1] / "editions" / "kauthuma"
TEXT_HASH = "bb3a18c76d49d87a6b3a43c667f7dfdd91a80d65acec8294b43ed7f144c6313c"
ACCENT = re.compile(r"[\ua8e0-\ua8f1]")
ENDING = re.compile(r"(?P<danda>[।॥]+)\s*(?P<number>[0-9]+)")
UTTARA_HEADING = re.compile(r"2\.\d+\.\d+\s*\(\s*(\d+)\s*-\s*(\d+)\s*\)")


def fetch_wikitext(source):
    query = urlencode({
        "action": "query", "prop": "revisions", "revids": source["revision_id"],
        "rvprop": "ids|content", "rvslots": "main", "format": "json", "formatversion": 2,
    })
    request = Request("https://sa.wikisource.org/w/api.php?" + query, headers={
        "User-Agent": "VedicScriptures/1.0 (https://github.com/vedicscriptures/samaveda; vedic.scriptures@outlook.com)"
    })
    with urlopen(request, timeout=90) as response:
        page, = json.load(response)["query"]["pages"]
    revision, = page["revisions"]
    if page["title"] != source["title"] or revision["revid"] != source["revision_id"]:
        raise ValueError("Unexpected Wikisource edition")
    return revision["slots"]["main"]["content"]


def extract(wikitext):
    if hashlib.sha256(wikitext.encode("utf-8")).hexdigest() != TEXT_HASH:
        raise ValueError("The transcription differs from the reviewed revision")
    verses = []
    pending = []
    section_end = 650
    for line in wikitext.splitlines():
        line = line.strip()
        number = len(verses) + 1
        heading = UTTARA_HEADING.fullmatch(line)
        if heading:
            start, end = map(int, heading.groups())
            # Section 2.6.1 prints 1346 in its heading. The prapathaka index
            # and the consecutive verse numbers both put its start at 1347.
            if line.startswith("2.6.1") and start == 1346:
                start = 1347
            if pending or start != number or section_end != start - 1:
                raise ValueError(f"Unexpected Uttararchika boundary at {line}")
            section_end = end
            continue
        if not ACCENT.search(line):
            continue
        # A cross-reference interrupts 413 between its two lines.
        if number == 413:
            line = line.removesuffix(" 1 5 1 0305c")
        ending = ENDING.search(line)
        if not ending:
            pending.append(line)
            continue
        printed = ending["number"]
        if number <= 650:
            # The next address 1.2.6.8 is attached directly to the number 171.
            if number == 171 and line.endswith("।।1711.2.6.8"):
                printed = "171"
            if int(printed) != number:
                raise ValueError(f"Expected Purvarchika mantra {number}, found {printed}")
        if number > section_end:
            raise ValueError(f"Mantra {number} exceeds its section")
        pending.append(line[:ending.end("danda")])
        text = "\n".join(pending)
        verse = {"number": number, "text": text}
        if number > 650:
            verse["local_number"] = int(printed)
        if "\uf131" in text:
            verse["source_note"] = "The transcription contains the private-use character U+F131, retained as printed."
        verses.append(verse)
        pending = []
    if pending or len(verses) != 1875 or section_end != 1875:
        raise ValueError("Expected all 1,875 Kauthuma mantras")
    return verses


def main():
    edition = json.loads((EDITION / "edition.json").read_text(encoding="utf-8"))
    verses = extract(fetch_wikitext(edition["source"]))
    directory = EDITION / "archikas"
    directory.mkdir(exist_ok=True)
    for part in edition["parts"]:
        records = verses[part["first_mantra"] - 1:part["last_mantra"]]
        dest = directory / (part["id"] + ".json")
        dest.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(verses)} mantras in two archikas")


if __name__ == "__main__":
    main()
