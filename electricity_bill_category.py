# Electricity Bill Category

units = float(input("Enter the number of electricity units consumed: "))

if units <= 100:
    print("Low usage")
elif units <= 300:
    print("Medium usage")
else:
    print("High usage")