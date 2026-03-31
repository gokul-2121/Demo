# Simple Login Validation

stored_password = "admin123"
entered_password = input("Enter a password: ")

if entered_password == stored_password:
    print("Login successful")
else:
    print("Incorrect password")