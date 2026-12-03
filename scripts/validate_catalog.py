#!/usr/bin/env python3
"""Validate catalog/documents.csv and catalog/institutions.csv.

Usage: python scripts/validate_catalog.py
Exits with a non-zero code if any error is found (used by GitHub Actions).
"""
import csv
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "catalog" / "documents.csv"
INSTS = ROOT / "catalog" / "institutions.csv"

DOC_FIELDS = [
    "id", "title", "title_translated", "institution", "document_type", "year",
    "publication_date", "language", "level", "availability", "legal_status",
    "official_url", "archive_url", "zenodo_doi", "sha256", "related_to",
    "added_by", "date_added", "verified_by", "notes",
]
REQUIRED = [
    "id", "title", "institution", "document_type", "year", "language", "level",
    "availability", "legal_status", "added_by", "date_added",
]
INST_FIELDS = ["id", "official_name", "name_ar", "category", "status", "phase", "website", "notes"]

ALLOWED = {
    "document_type": {"legal_text", "circular", "strategy", "evaluation_report", "opinion",
                      "annual_report", "statistics", "curriculum", "reference_framework",
                      "study", "other"},
    "availability": {"online", "offline", "to_locate", "pdf_not_released"},
    "legal_status": {"official_text", "institutional_publication"},
}
ALLOWED_MULTI = {
    "language": {"ar", "fr", "amz", "en"},
    "level": {"preschool", "primary", "lower_secondary", "upper_secondary", "cross_cutting",
              "higher_education", "vocational_training", "literacy"},
}
INST_STATUS = {"active", "defunct", "merged", "to_verify"}

RE_ID = re.compile(r"^[A-Z0-9]+(-[A-Z0-9]+)*$")
RE_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
RE_URL = re.compile(r"^https?://\S+$")
RE_DOI = re.compile(r"^10\.5281/zenodo\.\d+$")
RE_SHA = re.compile(r"^[0-9a-f]{64}$")


def read(path, expected_fields, errors):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != expected_fields:
            errors.append(f"{path.name}: expected headers {expected_fields}, found {reader.fieldnames}")
            return []
        return list(reader)


def valid_date(text):
    if not RE_DATE.match(text):
        return False
    try:
        date.fromisoformat(text)
        return True
    except ValueError:
        return False


def main():
    errors = []

    insts = read(INSTS, INST_FIELDS, errors)
    inst_ids = set()
    for n, row in enumerate(insts, start=2):
        iid = row["id"].strip()
        if not RE_ID.match(iid):
            errors.append(f"institutions.csv line {n}: invalid id '{iid}'")
        if iid in inst_ids:
            errors.append(f"institutions.csv line {n}: duplicate id '{iid}'")
        inst_ids.add(iid)
        if row["status"] not in INST_STATUS:
            errors.append(f"institutions.csv line {n}: status '{row['status']}' not allowed")
        if row["phase"] not in {"1", "2"}:
            errors.append(f"institutions.csv line {n}: phase must be 1 or 2")

    docs = read(DOCS, DOC_FIELDS, errors)
    doc_ids = set()
    for n, row in enumerate(docs, start=2):
        where = f"documents.csv line {n}"
        for field in REQUIRED:
            if not row[field].strip():
                errors.append(f"{where}: required field '{field}' is empty")
        did = row["id"].strip()
        if did and not RE_ID.match(did):
            errors.append(f"{where}: invalid id '{did}' (capitals, digits, hyphens)")
        if did in doc_ids:
            errors.append(f"{where}: duplicate id '{did}'")
        doc_ids.add(did)

        if row["institution"] and row["institution"] not in inst_ids:
            errors.append(f"{where}: institution '{row['institution']}' not found in institutions.csv")
        for field, allowed in ALLOWED.items():
            if row[field] and row[field] not in allowed:
                errors.append(f"{where}: {field} '{row[field]}' not allowed")
        for field, allowed in ALLOWED_MULTI.items():
            for v in filter(None, row[field].split(";")):
                if v.strip() not in allowed:
                    errors.append(f"{where}: {field} '{v}' not allowed")

        year = row["year"]
        if year and not (year.isdigit() and 1956 <= int(year) <= date.today().year):
            errors.append(f"{where}: invalid year '{year}'")
        for field in ("publication_date", "date_added"):
            if row[field] and not valid_date(row[field]):
                errors.append(f"{where}: {field} '{row[field]}' is not a valid YYYY-MM-DD date")
        for field in ("official_url", "archive_url"):
            if row[field] and not RE_URL.match(row[field]):
                errors.append(f"{where}: {field} is not a URL")
        if row["zenodo_doi"] and not RE_DOI.match(row["zenodo_doi"]):
            errors.append(f"{where}: zenodo_doi must look like 10.5281/zenodo.NNNN")
        if row["sha256"] and not RE_SHA.match(row["sha256"]):
            errors.append(f"{where}: sha256 must be 64 lowercase hexadecimal characters")
        if row["availability"] in {"online", "offline"} and not (row["official_url"] or row["archive_url"]):
            errors.append(f"{where}: an {row['availability']} document needs official_url or archive_url")

    for n, row in enumerate(docs, start=2):
        for ref in filter(None, row["related_to"].split(";")):
            if ref.strip() not in doc_ids:
                errors.append(f"documents.csv line {n}: related_to '{ref}' matches no id")

    if errors:
        print(f"{len(errors)} error(s):")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print(f"Catalog valid: {len(docs)} documents, {len(insts)} institutions.")


if __name__ == "__main__":
    main()
