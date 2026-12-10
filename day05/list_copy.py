a = [10, 20, 30]
b = a
b.append(40)
print("a:", a)
print("b:", b)

import copy
a = [10, 20, 30]
b = a.copy()
b.append(40)
print("After copying:")
print("a:", a)
print("b:", b)