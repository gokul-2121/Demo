# multiplication table of 5 using while else loop
n= int(input("Enter the number of iteration : "))
multiplier = 5
count = 1
print(f"Multiplication table of {multiplier} upto {n} iterations :")

while count <= n:
    result = count*multiplier
    print(f"{multiplier} x {count} = {result}")
    count += 1
