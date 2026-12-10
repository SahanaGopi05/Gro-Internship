sentence = input("Enter a sentence: ")
vowels = 0
consonants = 0
digits = 0
spaces = 0
for char in sentence.lower():
    if char in "aeiou":
        vowels += 1
    elif char.isalpha():
        consonants += 1
    elif char.isdigit():
        digits += 1
    elif char == " ":
        spaces += 1
print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)
reversed_words = " ".join(sentence.split()[::-1])
print("Reversed words:", reversed_words)