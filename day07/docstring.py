def is_prime(n):
    """Check whether a number is prime."""
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def factorial(n):
    """Calculate the factorial of a number."""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def greet(name, greeting="Hello"):
    """Return a greeting message for the given name."""
    return greeting + ", " + name

def total(*args):
    """Calculate the total of multiple numbers."""
    return sum(args)

help(is_prime)
help(factorial)
help(greet)
help(total)

print("Prime:", is_prime(7))
print("Factorial:", factorial(5))
print("Greeting:", greet("Sahana"))
print("Total:", total(10, 20, 30))
