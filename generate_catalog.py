#!/usr/bin/env python3
"""Regenerate catalog files from catalog.csv.

Reads catalog.csv in this directory and writes catalog.json,
catalog.jsonl, catalog.bib, catalog.ris, catalog.onix.xml,
and catalog.marcxml.xml.
"""
import csv
import json
import os
import xml.etree.ElementTree as ET

BASE = os.path.dirname(os.path.abspath(__file__))


def load_rows():
    with open(os.path.join(BASE, "catalog.csv"), newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write_json(rows):
    with open(os.path.join(BASE, "catalog.json"), "w", encoding="utf-8") as handle:
        json.dump(rows, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    with open(os.path.join(BASE, "catalog.jsonl"), "w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_bib(rows):
    lines = []
    for row in rows:
        key = "eliottg" + row["asin"].lower()
        lines.append("@book{" + key + ",")
        lines.append("  title = {" + row["title"] + "},")
        lines.append("  author = {" + row["author"] + "},")
        lines.append("  year = {" + row["year"] + "},")
        lines.append("  pages = {" + row["pages"] + "},")
        lines.append("  language = {" + row["language"] + "},")
        if row["isbn"]:
            lines.append("  isbn = {" + row["isbn"] + "},")
        lines.append("  doi = {" + row["zenodo_doi"] + "},")
        lines.append("  url = {" + row["amazon_url"] + "},")
        lines.append("  note = {ASIN " + row["asin"] + ", format " + row["format"] + "}")
        lines.append("}")
        lines.append("")
    with open(os.path.join(BASE, "catalog.bib"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))


def write_ris(rows):
    lines = []
    for row in rows:
        lines.append("TY  - BOOK")
        lines.append("TI  - " + row["title"])
        lines.append("AU  - " + row["author"])
        lines.append("PY  - " + row["year"])
        lines.append("SP  - " + row["pages"])
        lines.append("LA  - " + row["language"])
        if row["isbn"]:
            lines.append("SN  - " + row["isbn"])
        lines.append("DO  - " + row["zenodo_doi"])
        lines.append("UR  - " + row["amazon_url"])
        lines.append("N1  - ASIN " + row["asin"] + ", format " + row["format"])
        lines.append("ER  - ")
        lines.append("")
    with open(os.path.join(BASE, "catalog.ris"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))


def sub(parent, tag, text):
    element = ET.SubElement(parent, tag)
    element.text = text
    return element


def write_onix(rows):
    root = ET.Element("ONIXMessage", {"release": "3.0"})
    header = ET.SubElement(root, "Header")
    sender = ET.SubElement(header, "Sender")
    sub(sender, "SenderName", "Eliott G")
    sub(header, "SentDateTime", "20261221")
    for row in rows:
        product = ET.SubElement(root, "Product")
        sub(product, "RecordReference", row["asin"])
        sub(product, "NotificationType", "03")
        identifier = ET.SubElement(product, "ProductIdentifier")
        sub(identifier, "ProductIDType", "15" if row["isbn"] else "01")
        sub(identifier, "IDValue", row["isbn"] if row["isbn"] else row["asin"])
        descriptive = ET.SubElement(product, "DescriptiveDetail")
        sub(descriptive, "ProductComposition", "00")
        sub(descriptive, "ProductForm", "BC" if row["format"] == "paperback" else "ED")
        title_detail = ET.SubElement(descriptive, "TitleDetail")
        sub(title_detail, "TitleType", "01")
        title_element = ET.SubElement(title_detail, "TitleElement")
        sub(title_element, "TitleElementLevel", "01")
        sub(title_element, "TitleText", row["title"])
        contributor = ET.SubElement(descriptive, "Contributor")
        sub(contributor, "SequenceNumber", "1")
        sub(contributor, "ContributorRole", "A01")
        sub(contributor, "PersonName", row["author"])
        sub(descriptive, "LanguageCode", "eng")
        extent = ET.SubElement(descriptive, "Extent")
        sub(extent, "ExtentType", "00")
        sub(extent, "ExtentValue", row["pages"])
        sub(extent, "ExtentUnit", "03")
        publishing = ET.SubElement(product, "PublishingDetail")
        publisher = ET.SubElement(publishing, "Publisher")
        sub(publisher, "PublishingRole", "01")
        sub(publisher, "PublisherName", "Independently published")
        date = ET.SubElement(publishing, "PublishingDate")
        sub(date, "PublishingDateRole", "01")
        sub(date, "Date", row["year"])
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(os.path.join(BASE, "catalog.onix.xml"), encoding="utf-8", xml_declaration=True)


def write_marcxml(rows):
    ns = "http://www.loc.gov/MARC21/slim"
    ET.register_namespace("", ns)
    root = ET.Element("{" + ns + "}collection")
    for row in rows:
        record = ET.SubElement(root, "{" + ns + "}record")
        sub(record, "{" + ns + "}leader", "00000nam a2200000 a 4500")
        control = sub(record, "{" + ns + "}controlfield", row["asin"])
        control.set("tag", "001")
        if row["isbn"]:
            field = ET.SubElement(record, "{" + ns + "}datafield", {"tag": "020", "ind1": " ", "ind2": " "})
            code = sub(field, "{" + ns + "}subfield", row["isbn"])
            code.set("code", "a")
        field = ET.SubElement(record, "{" + ns + "}datafield", {"tag": "100", "ind1": "1", "ind2": " "})
        code = sub(field, "{" + ns + "}subfield", row["author"])
        code.set("code", "a")
        field = ET.SubElement(record, "{" + ns + "}datafield", {"tag": "245", "ind1": "1", "ind2": "0"})
        code = sub(field, "{" + ns + "}subfield", row["title"])
        code.set("code", "a")
        field = ET.SubElement(record, "{" + ns + "}datafield", {"tag": "264", "ind1": " ", "ind2": "1"})
        code = sub(field, "{" + ns + "}subfield", "Independently published")
        code.set("code", "b")
        code = sub(field, "{" + ns + "}subfield", row["year"])
        code.set("code", "c")
        field = ET.SubElement(record, "{" + ns + "}datafield", {"tag": "300", "ind1": " ", "ind2": " "})
        code = sub(field, "{" + ns + "}subfield", row["pages"] + " pages")
        code.set("code", "a")
        field = ET.SubElement(record, "{" + ns + "}datafield", {"tag": "856", "ind1": "4", "ind2": "0"})
        code = sub(field, "{" + ns + "}subfield", row["amazon_url"])
        code.set("code", "u")
        field = ET.SubElement(record, "{" + ns + "}datafield", {"tag": "024", "ind1": "7", "ind2": " "})
        code = sub(field, "{" + ns + "}subfield", row["zenodo_doi"])
        code.set("code", "a")
        code = sub(field, "{" + ns + "}subfield", "doi")
        code.set("code", "2")
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(os.path.join(BASE, "catalog.marcxml.xml"), encoding="utf-8", xml_declaration=True)


def main():
    rows = load_rows()
    write_json(rows)
    write_bib(rows)
    write_ris(rows)
    write_onix(rows)
    write_marcxml(rows)
    print("Wrote catalog files for", len(rows), "records")


if __name__ == "__main__":
    main()
