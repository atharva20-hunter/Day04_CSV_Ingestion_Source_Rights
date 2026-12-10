# Day 04 – CSV Ingestion and Source Rights

## 1. Learning References

### Reference 1: Python CSV Documentation
URL: https://docs.python.org/3/library/csv.html

- **Section studied:** DictReader and CSV headers.
- **Concept learned:** `csv.DictReader` reads CSV records as dictionaries using column headers as keys.
- **Where applied:** `connectors/csv_import.py` uses `DictReader` to read and validate business records.

### Reference 2: Google Places Policies
URL: https://developers.google.com/maps/documentation/places/web-service/policies

- **Section studied:** Data storage and attribution policies.
- **Concept learned:** API access does not automatically grant unlimited rights to store or export data. Applicable storage and attribution requirements must be checked.
- **Where applied:** `source_permissions.csv` records storage, export, and attribution status. Google Places remains disabled pending approval.

### Reference 3: LinkedIn Developer Documentation
URL: https://learn.microsoft.com/en-us/linkedin/

- **Section studied:** Developer products and API permissions.
- **Concept learned:** Access to developer products and APIs depends on the available permissions and approvals.
- **Where applied:** LinkedIn is recorded as disabled in `source_permissions.csv`.

### Reference 4: IndiaMART Seller Portal
URL: https://seller.indiamart.com/

- **Section studied:** Seller portal and available integrations.
- **Concept learned:** Seller-side integrations should not automatically be treated as permission to search all suppliers.
- **Where applied:** IndiaMART remains disabled until its intended access and permissions are verified.

## 2. Implementation

Created the following files:

- `connectors/csv_import.py` – CSV reading, header validation, and row validation.
- `source_permissions.csv` – Provider permission register.
- `fixtures/businesses.csv` – Five-row test fixture.
- `fixtures/missing_header.csv` – Test file with a missing mandatory header.
- `tests/test_csv_import.py` – CSV and provider permission tests.
- `app.py` – Main application workflow.
- `README.md` – Project documentation.

## 3. Mandatory CSV Schema

Required fields:

1. name
2. country
3. city
4. industry
5. source_ref

The importer trims values and rejects rows with missing mandatory fields. Missing mandatory headers cause the entire file to be rejected.

## 4. Test Results

| Test | Expected | Actual | Result |
|---|---|---|---|
| Five-row CSV import | 4 accepted, 1 rejected | 4 accepted, 1 rejected | PASS |
| Blank name | Reject row 6 | Row 6 rejected; missing field: name | PASS |
| Missing industry header | Reject entire file | Entire file rejected | PASS |
| Disabled Google Places | Block execution | Provider blocked | PASS |
| Main application | Complete successfully | Application completed | PASS |

## 5. Dependency Information

- Python 3
- Python standard library: `csv`
- No external Python packages required.

## 6. Schema Changes

- No database schema changes.
- Introduced a CSV input schema with five mandatory fields.
- Introduced `source_permissions.csv` to document provider permissions.

## 7. Limitations

- Testing currently uses local CSV fixtures.
- No live external provider integration is enabled.
- Google Places, LinkedIn, and IndiaMART remain disabled pending approval.
- Storage, export, and attribution rights require separate verification.

## 8. Blockers

- No approved external provider access has been provided.
- Live provider integration cannot be enabled until the relevant permissions are confirmed.

## 9. Next Steps

- Connect the feature to the existing approved workflow.
- Verify provider permissions before enabling external integrations.
- Complete Git commit and GitHub repository submission.

## 10. Daily Hours

Time spent: [Enter actual hours worked]

## 11. Git Commit

Commit hash: [To be filled after committing the completed project]