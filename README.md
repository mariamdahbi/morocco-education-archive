# Morocco Education Archive

**An open, verifiable and community-maintained catalog of official publications on education in Morocco, from preschool to secondary school: reports, evaluations, legal texts, statistics and curriculum documents.**

---

## Why this archive exists

Much of Morocco's official documentation on education is hard to find. Institutional websites are redesigned and links break. Some institutions close or merge, and their publications disappear with them. Teachers, researchers and students end up searching for reference texts on unofficial platforms, with no guarantee that what they find is authentic or current.

This archive addresses the problem in three ways:

1. **One catalog** (`catalog/documents.csv`) that describes every document: its institution, date, language and level of education.
2. **Full traceability.** For each document the catalog records the original official link, an archived copy (Wayback Machine), a permanent identifier (Zenodo DOI) and a digital fingerprint (SHA-256) that shows the file has not been altered.
3. **Open, transparent contribution.** Every proposal, correction or takedown request goes through GitHub, where the history of each change stays public.

## Scope

**Phase 1 (in progress): preschool through upper secondary.** This includes documents from cross-sector institutions (the High Commission for Planning, the Court of Audit, the Economic, Social and Environmental Council, Parliament, etc.) that concern these levels.

**Phase 2 (open call): higher education, vocational training and adult literacy.** The institutions concerned are already listed in `catalog/institutions.csv` (column `phase`). Contributions on these sectors are welcome now.

## What the repository contains

| Folder or file | Contents |
|---|---|
| `catalog/documents.csv` | The document catalog: one row per document |
| `catalog/institutions.csv` | Source institutions, their status and phase |
| `schema/schema.md` | Definition of every field and its allowed values |
| `scripts/validate_catalog.py` | Script that automatically checks the catalog on every contribution |
| `CONTRIBUTING.md` | How to contribute |
| `RIGHTS-AND-TAKEDOWN-POLICY.md` | Legal status of documents and takedown procedure |

**PDF files are not stored in this Git repository.** They are deposited on [Zenodo](https://zenodo.org), which gives each deposit a permanent DOI, and the catalog links to them. This keeps the repository light and makes every document citable.

Document titles are recorded in their original language, with an English translation in `title_translated`. Institutions are listed under their official names.

## Document status

The catalog distinguishes documents that are **online**, **offline** (website gone, archived copy only), **to locate** (known to exist, but no copy found yet) and **PDF not released** (announced but not yet available). Documents marked "to locate" are calls for help: if you hold a copy, see `CONTRIBUTING.md`.

## How to cite

Each published version of the catalog is archived on Zenodo with a DOI (see `CITATION.cff`). For a specific document, cite the original document (institution, title, year) and add the DOI of the archived copy.

## License

- Catalog and metadata: **CC0 1.0** (public domain), reusable without restriction.
- Scripts: **MIT**.
- The documents themselves keep their original legal status. See `RIGHTS-AND-TAKEDOWN-POLICY.md`.
