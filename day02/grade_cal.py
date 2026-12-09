print("GRADE CALCULATOR")
mark = float(input("Enter your marks out of 100: "))
if 90 < mark <= 100:
    print("Grade A!")
elif 80 < mark <=90:
    print("Grade B!")
elif 70 < mark <=80:
    print("Grade C!")
elif 60 < mark <=70:
    print("Grade D!")
elif 50 < mark <=60:
    print("Grade E!")
elif 0 <= mark <=50:
    print("Grade F!")
else:
    print("Invalid, please enter a digit between 0 - 100")