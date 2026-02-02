# login_checker.py
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "secret123": # Using 'and' for multiple conditions
    print("Login successful! Welcome, admin.")
else:
    print("Login failed. Invalid username or password.")
