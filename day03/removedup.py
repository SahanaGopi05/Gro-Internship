numbers = [10, 20, 30, 20, 40, 10, 50, 30]
unique1 = list(set(numbers))
print("Using set:", unique1)
unique2 = []
for num in numbers:
    if num not in unique2:
        unique2.append(num)
print("Keeping original order:", unique2)
