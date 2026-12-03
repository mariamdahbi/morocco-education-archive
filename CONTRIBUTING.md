# Contributing

Thank you for contributing. There are three ways to help, from the simplest to the most technical.

## 1. Report a document (no technical skills needed)

Open an issue with the **"Propose a document"** form. At minimum, give the title, the institution, the year and a link (official or archived). If you have the PDF but it is no longer online, say so: a maintainer will explain how to send it.

You can also report a **broken link** or request a **takedown** with the matching forms.

## 2. Add a row to the catalog directly

1. Open `catalog/documents.csv` on GitHub and click the pencil icon (edit).
2. Add a row that follows the fields described in `schema/schema.md`.
3. Propose the change (pull request). The validation script runs automatically and flags any formatting error.

## 3. Quality rules

- **A verifiable source.** Every document needs an official link (`official_url`) or an archived copy (`archive_url`), unless its availability is `to_locate` or `pdf_not_released`.
- **Archive before you catalog.** Before adding an official link, save the page with the [Wayback Machine](https://web.archive.org/save) and fill in `archive_url`.
- **No altered versions.** Deposit only the file as the institution published it: not recompressed, annotated or merged. The `sha256` fingerprint makes this checkable.
- **One row per document per language.** An Arabic and a French version of the same report are two rows, linked through the `related_to` field.
- **No personal or confidential documents.** The archive lists only documents an institution has made public.

## Review

Every pull request is reviewed by at least one maintainer, who checks the source and then fills in `verified_by`. Discussions stay public on GitHub.
