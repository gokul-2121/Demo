# temperature condition
temp = float(input("Enter temperature: "))

if temp > 35:
    print("Hot")
elif 20 <= temp <= 35:
    print("Normal")
else:
    print("Cold")