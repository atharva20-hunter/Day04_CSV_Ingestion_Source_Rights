
import csv

REQUIRED_FIELDS = [
    "name",
    "country",
    "city",
    "industry",
    "source_ref"
]


def import_csv(file):
    all_rows = []
    valid_rows = []
    missing_rows = []

    reader = csv.DictReader(file)

    if reader.fieldnames is None:
        raise ValueError("CSV file has no headers.")

    reader.fieldnames = [header.strip() for header in reader.fieldnames]

    missing_headers = [
        field for field in REQUIRED_FIELDS
        if field not in reader.fieldnames
    ]

    if missing_headers:
        raise ValueError(
            f"Missing mandatory headers: {missing_headers}"
        )

    for row_number, row in enumerate(reader, start=2):
        clean_row = {}

        for field in REQUIRED_FIELDS:
            clean_row[field] = (row.get(field) or "").strip()

        missing_fields = [
            field for field in REQUIRED_FIELDS
            if not clean_row[field]
        ]

        record = {
            "row_number": row_number,
            "data": clean_row,
            "missing_fields": missing_fields
        }

        all_rows.append(record)

        if missing_fields:
            missing_rows.append(record)
        else:
            valid_rows.append(record)

    return all_rows, valid_rows, missing_rows


def ensure_provider_enabled(provider, permissions_file="source_permissions.csv"):

    with open(permissions_file, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["provider"].strip().lower() == provider.strip().lower():

                decision = row["decision"].strip().upper()
                access = row["access"].strip().upper()

                if decision == "APPROVED" and access == "APPROVED":
                    return

                raise PermissionError(
                    f"{provider} is disabled because approval is pending."
                )

    raise PermissionError(
        f"{provider} is not listed in the permission register."
    )
