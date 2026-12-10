def total(*args):
    result = 0
    for num in args:
        result += num
    return result

print("Total:", total(10, 20))
print("Total:", total(10, 20, 30, 40))

def describe(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

describe(name="Sahana", age=23, city="Chennai")
describe(name="Anu", age=22)