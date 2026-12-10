students = [
    {"name": "Anu", "marks": 85},
    {"name": "Ravi", "marks": 55},
    {"name": "Priya", "marks": 90},
    {"name": "Arun", "marks": 70}
]
total = 0
print("Students scoring above 60:")
for student in students:
    total += student["marks"]
    if student["marks"] > 60:
        print(student["name"])
average = total / len(students)
print("Class average:", average)