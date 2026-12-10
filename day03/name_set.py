list1 = ["Sahana", "Anu", "Priya", "Rahul"]
list2 = ["Priya", "Rahul", "Karthik", "Divya"]
set1 = set(list1)
set2 = set(list2)
print("Both:", set1 & set2)
print("Only in first:", set1 - set2)
print("In either:", set1 | set2)
