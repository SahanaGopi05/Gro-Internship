import json
import csv

with open("data.json", "r") as file:
    records = json.load(file)

with open("students_output.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

print("JSON converted to CSV!")

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    csv_records = list(reader)

with open("students_output.json", "w") as file:
    json.dump(csv_records, file, indent=4)

print("CSV converted to JSON!")
