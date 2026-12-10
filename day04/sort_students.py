students = [
    {"name": "Ravi", "age": 23, "city": "Chennai"},
    {"name": "Anu", "age": 21, "city": "Bangalore"},
    {"name": "Priya", "age": 22, "city": "Mumbai"},
    {"name": "Arun", "age": 21, "city": "Chennai"}
]
by_age = sorted(students, key=lambda student: student["age"])
print("Sorted by age:", by_age)
by_name = sorted(students, key=lambda student: student["name"])
print("Sorted by name:", by_name)