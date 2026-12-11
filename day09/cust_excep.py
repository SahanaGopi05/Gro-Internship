class InvalidAgeError(Exception):
    pass

def check_age(age):
    if age < 0 or age > 120:
        raise InvalidAgeError("Age must be between 0 and 120.")

    print("Valid age:", age)

try:
    age = int(input("Enter your age: "))
    check_age(age)

except ValueError:
    print("Please enter a valid number.")

except InvalidAgeError as error:
    print("Invalid Age:", error)
