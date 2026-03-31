# Student Result with Grade
m = float(input("Enter marks: "))
if m >= 40:
    if m >= 75:
        print("Grade A")
    elif m >= 60:
        print("Grade B")
    else:
        print("Grade C")
else:
    print("Fail")
