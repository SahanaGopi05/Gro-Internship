student1 = {
    "name": "Anu",
    "age": 22
}

student2 = {
    "marks": 90,
    "city": "Chennai"
}
merged = {**student1, **student2}
print("Merged dictionary:", merged)
print("Name:", merged.get("name", "Not available"))
print("Grade:", merged.get("grade", "Not available"))
