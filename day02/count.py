count = 0
total = 0
while True:
    num = float(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    count += 1
    total += num
if count > 0:
    average = total / count
    print("Numbers entered:", count)
    print("Average:", average)
else:
    print("No numbers were entered.")
