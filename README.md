# Eliott G UFO Books Bibliographic Catalog

[Eliott G author page on Amazon](https://amazon.com/author/eliottg)

This repository holds bibliographic metadata for nineteen book products by Eliott G. The products are nine titles in ebook and paperback format, plus the Planet X ebook. Each record gives the title, author, format, ASIN, ISBN where the edition has one, page count, year, language, Amazon address, Zenodo DOI, and cover file name.

## Files

- catalog.csv holds one row per product.
- catalog.json holds the same records as a JSON array.
- catalog.jsonl holds one JSON record per line.
- catalog.bib holds nineteen BibTeX entries.
- catalog.ris holds nineteen RIS records.
- catalog.onix.xml holds nineteen ONIX 3.0 product records in short form.
- catalog.marcxml.xml holds nineteen MARCXML records.
- generate_catalog.py reads catalog.csv and writes the JSON, JSON Lines, BibTeX, RIS, ONIX, and MARCXML files.
- covers holds nineteen cover images named by ASIN.

## Titles

1. Structures on the Moon: The Lunar Anomalies Hiding in NASA's Own Photographs
2. Structures on Mars: The Martian Anomalies Hiding in NASA's Own Photographs
3. Anomalous Structures in Our Solar System: The Anomalies Hiding in NASA's Own Photographs
4. Caught on NASA Cameras: The UFOs Hiding in NASA's Own Photographs
5. The Early UFO Incidents
6. Ancient Astronauts
7. Anomalies on the Moon: Unexplained Lunar Anomalies
8. Anomalies on Mars: Unexplained Objects on the Martian Surface
9. UFO Abductions: Documented Accounts of Close Encounters
10. Planet X: Nibiru: The Planet of the Crossing

## Use

Run python3 generate_catalog.py to rebuild the derived files from catalog.csv. The metadata in this repository is released under CC0 1.0. Cover images and book content are not covered by that release.
