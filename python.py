print("hi")
a=90
print(type(a))
a=90.8
print(type(a))
a=5+10
b=10-5
print(a+b)

a+=5
print (a)


print("\nArithmetic Operators:")
x = 10
y = 3
print(f"x + y = {x + y}")  
print(f"x - y = {x - y}")  
print(f"x * y = {x * y}")  
print(f"x / y = {x / y}")  
print(f"x // y = {x // y}")  
print(f"x % y = {x % y}")  
print(f"x ** y = {x ** y}")  

print("\nComparison Operators:")
print(f"x == y: {x == y}")
print(f"x != y: {x != y}")
print(f"x < y: {x < y}")
print(f"x > y: {x > y}")
print(f"x <= y: {x <= y}")
print(f"x >= y: {x >= y}")

print("\nLogical Operators:")
a = True
b = False
print(f"a and b: {a and b}")
print(f"a or b: {a or b}")
print(f"not a: {not a}")

print("\nBitwise Operators:")
print(f"x & y: {x & y}")  
print(f"x | y: {x | y}")  
print(f"x ^ y: {x ^ y}")  
print(f"~x: {~x}")  
print(f"x << 1: {x << 1}")  
print(f"x >> 1: {x >> 1}")  

print("\nAssignment Operators:")
z = 5
print(f"z = {z}")
z += 2
print(f"z += 2: {z}")
z -= 1
print(f"z -= 1: {z}")
z *= 3
print(f"z *= 3: {z}")
z /= 2
print(f"z /= 2: {z}")
z //= 2
print(f"z //= 2: {z}")
z %= 2
print(f"z %= 2: {z}")
z **= 2
print(f"z **= 2: {z}")

print("\nIdentity Operators:")
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1
print(f"list1 is list2: {list1 is list2}")
print(f"list1 is list3: {list1 is list3}")
print(f"list1 is not list2: {list1 is not list2}")

print("\nMembership Operators:")
print(f"2 in list1: {2 in list1}")
print(f"4 in list1: {4 in list1}")
print(f"4 not in list1: {4 not in list1}")