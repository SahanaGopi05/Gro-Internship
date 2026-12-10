numbers = [12, 45, 23, 67, 34, 89, 10, 56, 78, 21]
largest = numbers[0]
smallest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num
total = 0
for num in numbers:
    total += num
average = total / len(numbers)

print("Numbers:", numbers)
print("Largest:", largest)
print("Smallest:", smallest)
print("Sum:", total)
print("Average:", average)

print("\nVerification:")
print("Largest:", max(numbers))
print("Smallest:", min(numbers))
print("Sum:", sum(numbers))
