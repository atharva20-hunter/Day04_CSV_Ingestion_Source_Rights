
from connectors.csv_import import import_csv, ensure_provider_enabled

# Run the importer on sample CSV file
with open("fixtures/businesses.csv", "r", encoding="utf-8-sig", newline="") as file:
    all_rows, valid_rows, missing_rows = import_csv(file)

# Display the results
print("CSV IMPORT TEST")
print("----------------")
print("Total rows:", len(all_rows))
print("Valid rows:", len(valid_rows))
print("Incomplete rows:", len(missing_rows))

print("\nIncomplete row details:")
for row in missing_rows:
    print(row)


# Test missing mandatory header
print("\nMISSING HEADER TEST")
print("-------------------")

try:
    with open("fixtures/missing_header.csv", "r", encoding="utf-8-sig", newline="") as file:
        import_csv(file)

    print("Test Failed: File was accepted.")

except ValueError as error:
    print("Test Passed: File with missing headers was rejected.")
    print("Reason:", error)


# Test disabled provider
print("\nDISABLED PROVIDER TEST")
print("-----------------------")

try:
    ensure_provider_enabled("Google Places")
    print("Test Failed: Disabled provider was allowed.")

except PermissionError as error:
    print("Test Passed: Disabled provider was blocked.")
    print("Reason:", error)
