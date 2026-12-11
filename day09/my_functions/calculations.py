
def is_prime(n):
    """Check whether a number is prime."""
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def factorial(n):
    """Calculate factorial using a loop."""
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


def stats(numbers):
    """Return minimum, maximum and average."""
    return min(numbers), max(numbers), sum(numbers) / len(numbers)
