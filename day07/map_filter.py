words = ["Python", "Java", "C", "JavaScript", "HTML"]

sorted_words = sorted(words, key=lambda word: len(word))

print("Sorted by length:", sorted_words)
numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x**2, numbers))

print("Squares:", squares)

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print("Even numbers:", even_numbers)