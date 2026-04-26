import csv

# File name
file_name = "sample.csv"

# Count rows including header
with open(file_name, "r") as file:
    reader = csv.reader(file)
    total_rows = sum(1 for row in reader)

print("Total number of rows (including header):", total_rows)

# Count rows excluding header
with open(file_name, "r") as file:
    reader = csv.reader(file)
    
    next(reader)  # Skip header
    data_rows = sum(1 for row in reader)

print("Total number of data rows (excluding header):", data_rows)

# ------output----
# Total number of rows (including header): 4
# Total number of data rows (excluding header): 3