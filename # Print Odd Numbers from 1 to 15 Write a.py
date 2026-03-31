# Print Odd Numbers from 1 to 15 Write a program using while loop to print odd numbers from 1 to 15.
n=1
while n<=15:
    if n%2!=0:
        print(n)
        n+=1
    else:
        n+=1
        continue