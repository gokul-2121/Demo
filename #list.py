#list

#a=[1,2,3.5,9+0j,'hi',2,1]
# print(a)
# print(type(a))
# print(a[0])
# print(a[-3])
#print(a[0:3])
#a.append('hi')
#a.insert(1,'python')
#a.extend([1,'hi','python'])
#print(a)

#2
a=[]
for i in range(6):
    val=int(input("Enter the value : "))
    a.append(val)
print(a)
for num in a:
    if num % 2 == 0:
        even.append(num)
    else :
        odd.append(num)
print("Even numbers : ",even)
print("Odd numbers : ",odd)