import json
import csv

# Sample JSON data (you can also read from a file)
json_data = '''
[
    {"name": "Adii", "age": 20, "city": "Pune"},
    {"name": "Rahul", "age": 22, "city": "Mumbai"},
    {"name": "Sneha", "age": 21, "city": "Nagpur"}
]
'''

# Convert JSON string to Python list
data = json.loads(json_data)

# Open CSV file for writing
with open("output.csv", "w", newline='') as file:
    writer = csv.writer(file)
    
    # Write header (keys)
    header = data[0].keys()
    writer.writerow(header)
    
    # Write data rows
    for row in data:
        writer.writerow(row.values())

print("JSON data has been converted to CSV successfully!")

# ----output----
# name,age,city
# Adii,20,Pune
# Rahul,22,Mumbai
# Sneha,21,Nagpur