# Catalog schema

## `catalog/documents.csv`

UTF-8 encoding, comma-separated. Fields marked **(required)** must be filled in.

| Field | Description | Values / format |
|---|---|---|
| `id` **(required)** | Unique, stable identifier | `INSTITUTION-YEAR-SHORTNAME`, capitals, digits and hyphens (e.g. `CSEFRS-2015-VISION`) |
| `title` **(required)** | Exact title, in the document's language | text |
| `title_translated` | Title translated into English | text |
| `institution` **(required)** | Authoring institution | an `id` from `catalog/institutions.csv` |
| `document_type` **(required)** | Kind of document | `legal_text`, `circular`, `strategy`, `evaluation_report`, `opinion`, `annual_report`, `statistics`, `curriculum`, `reference_framework`, `study`, `other` |
| `year` **(required)** | Year of publication | YYYY |
| `publication_date` | Exact date, if known | YYYY-MM-DD |
| `language` **(required)** | Language(s) of the document | `ar`, `fr`, `amz` (Amazigh), `en`, separated by `;` |
| `level` **(required)** | Level(s) of education concerned | `preschool`, `primary`, `lower_secondary`, `upper_secondary`, `cross_cutting`, `higher_education`, `vocational_training`, `literacy`, separated by `;` |
| `availability` **(required)** | Whether the document can be found | `online`, `offline`, `to_locate`, `pdf_not_released` |
| `legal_status` **(required)** | See `RIGHTS-AND-TAKEDOWN-POLICY.md` | `official_text`, `institutional_publication` |
| `official_url` | Link on the institution's website | URL `https://…` |
| `archive_url` | Archived or preserved copy: Wayback Machine, or a trusted repository such as UNESCO IIEP Planipolis | URL `https://…` |
| `zenodo_doi` | DOI of the copy deposited on Zenodo | `10.5281/zenodo.NNNN` |
| `sha256` | Fingerprint of the deposited file | 64 lowercase hexadecimal characters |
| `related_to` | Other versions (language, edition) | `id`s separated by `;` |
| `added_by` **(required)** | Contributor's GitHub username | text |
| `date_added` **(required)** | Date added to the catalog | YYYY-MM-DD |
| `verified_by` | Username of the maintainer who checked the source | text |
| `notes` | Remarks | text |

**Source rule:** if `availability` is `online` or `offline`, at least one of `official_url` or `archive_url` is required.

## `catalog/institutions.csv`

| Field | Description |
|---|---|
| `id` | Short identifier used in `documents.csv` |
| `official_name` | Official name (usually French) |
| `name_ar` | Official name in Arabic |
| `category` | Type of institution |
| `status` | `active`, `defunct`, `merged`, `to_verify` |
| `phase` | `1` (preschool to secondary) or `2` (open call) |
| `website` | Main website |
| `notes` | Remarks |
