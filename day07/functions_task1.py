def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def factorial_loop(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)

def stats(numbers):
    minimum = min(numbers)
    maximum = max(numbers)
    average = sum(numbers) / len(numbers)
    return minimum, maximum, average

print("Is 7 prime?", is_prime(7))
print("Is 10 prime?", is_prime(10))
print("Factorial using loop:", factorial_loop(5))
print("Factorial using recursion:", factorial_recursive(5))
result = stats([10, 20, 30, 40, 50])
print("Minimum:", result[0])
print("Maximum:", result[1])
print("Average:", result[2])
