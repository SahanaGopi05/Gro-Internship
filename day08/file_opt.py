with open("sample.txt", "w") as file:
    for i in range(1, 21):
        file.write(f"This is line number {i}\n")

with open("sample.txt", "r") as file:
    lines = file.readlines()
line_count = len(lines)

word_count = 0
for line in lines:
    word_count += len(line.split())

longest_line = max(lines, key=len)

print("Number of lines:", line_count)
print("Number of words:", word_count)
print("Longest line:", longest_line.strip())
