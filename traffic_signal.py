# Traffic Signal Decision

color = input("Enter a traffic light color: ")

if color.lower() == "red":
    print("Stop")
elif color.lower() == "yellow":
    print("Get Ready")
elif color.lower() == "green":
    print("Go")
else:
    print("Invalid signal")