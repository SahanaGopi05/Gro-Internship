sentence = input("Enter a sentence: ")

words = sentence.lower().split()

word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print("Word frequencies:")

for word, count in word_count.items():
    print(word, ":", count)

top_three = sorted(
    word_count.items(),
    key=lambda x: x[1],
    reverse=True
)

print("Three most common words:")

for word, count in top_three[:3]:
    print(word, ":", count)