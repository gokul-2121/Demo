# Multiplication Table Ask the user to enter a number and print its multiplication table up to 10 using a while loop.
n= int(input("Enter the number : "))
multiplier = 1
print(f"Multiplication table of {n} :")

while multiplier <= 10:
    result = n*multiplier
    print(f"{n} x {multiplier} = {result}")
    multiplier += 1