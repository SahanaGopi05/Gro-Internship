num = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

for i in range(1, 11):
    print(f"\nMultiplication table of {i}")

    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")
