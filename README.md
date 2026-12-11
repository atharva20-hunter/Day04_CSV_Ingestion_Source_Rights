# Day 04 – CSV Ingestion and Source Rights

## 1. Project Overview

This project implements CSV ingestion and source permission checking using Python.

It reads business records from a CSV file, validates mandatory fields, accepts valid records, and rejects invalid records with their row numbers.

It also checks the source permission register to prevent unapproved providers from executing.

## 2. Mandatory CSV Fields

The input CSV must contain these columns:

- `name`
- `country`
- `city`
- `industry`
- `source_ref`

The importer trims unnecessary spaces and rejects rows with missing mandatory values.

If a mandatory header is missing, the entire file is rejected.

## 3. Source Permission Register

The `source_permissions.csv` file records:

- Provider
- Purpose
- Terms URL
- Access
- Storage
- Export
- Attribution
- Decision
- Approver

Google Places, LinkedIn, and IndiaMART remain disabled until the required approval is granted.

## 4. Dependencies

- Python 3
- Python standard library: `csv`

No external Python packages are required.

## 5. Schema Changes

No database schema changes were made.

The CSV input schema and source permission register were introduced for this assignment.

## 6. Testing Results

| Test | Expected Result | Actual Result |
|---|---|---|
| Five-row CSV import | 4 accepted, 1 rejected | Passed |
| Missing mandatory header | Entire file rejected | Passed |
| Disabled provider | Execution blocked | Passed |
| Main application | Completes successfully | Passed |

## 7. Limitations

- The current implementation uses local CSV fixtures.
- No live Google Places, LinkedIn, or IndiaMART API integration is enabled.
- Provider access remains disabled pending approval.
- Storage, export, and attribution permissions must be verified separately before using external provider data.

## 8. Execution

Run the application from the project root:

`python app.py`

Run the CSV tests:

`python -m tests.test_csv_import`

## 9. Future Work

- Connect the importer to the existing approved workflow.
- Obtain and document provider permissions.
- Add approved integrations only after reviewing their terms and access requirements.

## for testing test_csv_import.py
python -m tests.test_csv_import

## for executing app.py
python app.py


