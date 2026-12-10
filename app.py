
from connectors.csv_import import import_csv, ensure_provider_enabled

print("DAY 04 - CSV INGESTION")
print("======================")

# Import business records from the CSV file
accepted, rejected = import_csv("fixtures/businesses.csv")

print("\nCSV IMPORT RESULTS")
print("------------------")
print("Accepted rows:", len(accepted))
print("Rejected rows:", len(rejected))

# Display rejected records
for row in rejected:
    print("Rejected row:", row)

# Check whether Google Places is approved
print("\nPROVIDER PERMISSION CHECK")
print("-------------------------")

try:
    ensure_provider_enabled("Google Places")
    print("Google Places is approved.")

except PermissionError as error:
    print("Provider blocked:", error)

print("\nApplication completed.")
