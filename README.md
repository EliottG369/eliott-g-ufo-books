# Eliott G UFO Books Bibliographic Catalog

This repository holds bibliographic metadata for twenty-two book products by Eliott G. The products are eleven titles in ebook and paperback format. Each record gives the title, author, format, ASIN, ISBN where the edition has one, page count, year, language, Amazon address, Zenodo DOI, and cover file name.

## Files

- catalog.csv holds one row per product.
- catalog.json holds the same records as a JSON array.
- catalog.jsonl holds one JSON record per line.
- catalog.bib holds twenty-two BibTeX entries.
- catalog.ris holds twenty-two RIS records.
- catalog.onix.xml holds twenty-two ONIX 3.0 product records in short form.
- catalog.marcxml.xml holds twenty-two MARCXML records.
- generate_catalog.py reads catalog.csv and writes the JSON, JSON Lines, BibTeX, RIS, ONIX, and MARCXML files.
- covers holds twenty-one cover images named by ASIN.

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
11. Soviet UFOs: Sightings From Mir, Salyut, and the Russian Stations

## Use

Run python3 generate_catalog.py to rebuild the derived files from catalog.csv. The metadata in this repository is released under CC0 1.0. Cover images and book content are not covered by that release.
