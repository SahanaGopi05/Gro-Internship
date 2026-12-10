import csv
students = []
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        students.append({
            "name": row["name"],
            "marks": int(row["marks"])
        })

students = sorted(students, key=lambda student: student["marks"], reverse=True)

print("Top 3 Students:")

for student in students[:3]:
    print(student["name"], "-", student["marks"])
total = 0
for student in students:
    total += student["marks"]
average = total / len(students)
print("Class Average:", average)
