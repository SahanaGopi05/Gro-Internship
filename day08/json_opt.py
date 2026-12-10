import json
students = [
    {"name": "Anu", "age": 22, "marks": 85},
    {"name": "Ravi", "age": 23, "marks": 90},
    {"name": "Priya", "age": 21, "marks": 95}
]
with open("data.json", "w") as file:
    json.dump(students, file, indent=4)

print("Data saved successfully!")

with open("data.json", "r") as file:
    loaded_data = json.load(file)
print("Loaded JSON data:")
print(loaded_data)
