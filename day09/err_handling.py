try:
    a = 10
    b = 0
    result = a / b
    print(result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

try:
    with open("unknown.txt", "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("Error: File does not exist!")
    
try:
    student = {
        "name": "Sahana",
        "age": 23
    }

    print(student["marks"])

except KeyError:
    print("Error: The requested key does not exist!")
