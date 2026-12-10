from connectors.csv_import import import_csv, ensure_provider_enabled

# Run the importer on our sample CSV file
accepted, rejected = import_csv("fixtures/businesses.csv")

# Display the results
print("CSV IMPORT TEST")
print("----------------")
print("Accepted rows:", len(accepted))
print("Rejected rows:", len(rejected))

print("\nRejected row details:")
for row in rejected:
    print(row)

# Test missing mandatory header
print("\nMISSING HEADER TEST")
print("-------------------")

try:
    import_csv("fixtures/missing_header.csv")
    print("Test Failed: File was accepted.")

except ValueError as error:
    print("Test Passed: Entire file was rejected.")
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
