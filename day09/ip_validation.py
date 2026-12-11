
def get_integer():
    while True:
        try:
            number = int(input("Enter an integer: "))
            return number

        except ValueError:
            print("Invalid input! Please enter a valid integer.")

result = get_integer()
print("You entered:", result)
