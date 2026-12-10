import copy
a = [[1, 2], [3, 4]]
b = a.copy()
b[0].append(5)
print("Original after shallow copy:", a)
print("Shallow copy:", b)
a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)
b[0].append(5)
print("Original after deep copy:", a)
print("Deep copy:", b)