numbers = [10, 20, 30, 40, 50]
reverse1 = numbers[::-1]
print("Using slicing:", reverse1)
reverse2 = numbers.copy()
reverse2.reverse()
print("Using reverse():", reverse2)
reverse3 = []
for i in range(len(numbers) - 1, -1, -1):
    reverse3.append(numbers[i])
print("Using loop:", reverse3)

rotated = numbers[-2:] + numbers[:-2]
print("Original list:", numbers)
print("Rotated list:", rotated)
