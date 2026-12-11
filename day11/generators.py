# Fibonacci generator
def fibonacci(n):
    a, b = 0, 1
    
    for i in range(n):
        yield a
        a, b = b, a + b

for number in fibonacci(10):
    print(number)

# Read a large file line by line
def read_file(filename):
    with open(filename, "r") as file:
        for line in file:
            yield line

for line in read_file("sample.txt"):
    print(line, end="")