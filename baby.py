username = input("Enter username: ")
password = input("Enter password: ")

# Vulnerable because it uses hardcoded creds and no encryption
if username == "admin" and password == "password123":
    print("Logged in!")
else:
    print("Wrong creds!
