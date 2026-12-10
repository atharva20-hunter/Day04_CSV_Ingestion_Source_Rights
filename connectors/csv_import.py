import csv

# Mandatory columns required in the CSV file
REQUIRED_FIELDS = [
    "name",
    "country",
    "city",
    "industry",
    "source_ref"
]


def import_csv(file_path):
    accepted_rows = []
    rejected_rows = []

    # Open and read the CSV file
    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        # Check whether the file has headers
        if reader.fieldnames is None:
            raise ValueError("CSV file has no headers.")

        # Remove unnecessary spaces from header names
        reader.fieldnames = [header.strip() for header in reader.fieldnames]

        # Check for missing mandatory headers
        missing_headers = [
            field for field in REQUIRED_FIELDS
            if field not in reader.fieldnames
        ]

        if missing_headers:
            raise ValueError(
                f"Missing mandatory headers: {missing_headers}"
            )

        # Read and validate each row
        for row_number, row in enumerate(reader, start=2):
            clean_row = {}

            # Remove unnecessary spaces from values
            for field in REQUIRED_FIELDS:
                clean_row[field] = (row.get(field) or "").strip()

            # Find mandatory fields with missing values
            missing_fields = [
                field for field in REQUIRED_FIELDS
                if not clean_row[field]
            ]

            if missing_fields:
                rejected_rows.append({
                    "row_number": row_number,
                    "missing_fields": missing_fields
                })
            else:
                accepted_rows.append(clean_row)

    return accepted_rows, rejected_rows


def ensure_provider_enabled(provider, permissions_file="source_permissions.csv"):
    # Read the provider permission register
    with open(permissions_file, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["provider"].strip() == provider:
                decision = row["decision"].strip().upper()
                access = row["access"].strip().upper()

                if decision == "APPROVED" and access == "APPROVED":
                    return

                raise PermissionError(
                    f"{provider} is disabled because approval is pending."
                )

    raise PermissionError(f"{provider} is not listed in the permission register.")
