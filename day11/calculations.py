def is_prime(n: int) -> bool:
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("Negative numbers are not allowed")

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def stats(numbers: list[int]) -> tuple[int, int, float]:
    if not numbers:
        raise ValueError("List cannot be empty")
    return min(numbers), max(numbers), sum(numbers) / len(numbers)