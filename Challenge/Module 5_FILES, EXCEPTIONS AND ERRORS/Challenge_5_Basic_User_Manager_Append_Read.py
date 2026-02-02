USER_FILE = "users.txt"

while True:
    print("\n--- User Manager Menu ---")
    print("1. Register New User")
    print("2. View All Users")
    print("3. Exit")

    choice = int(input("Enter your choice: (1-3)"))
    if choice == 1:
        username = input("Enter your username: ")
        password = input("Enter your password: ")

        #Open file to write
        with open(USER_FILE, "a") as file:
            file.write(f"{username},{password}\n")
        print(f"User '{username}' successfully registered!")

    elif choice == 2:
        try:
            with open(USER_FILE, "r") as file:
                content = file.read()

                if not content.strip():
                    print("The user list is currently empty.")
                else:
                    print(content.strip())
        except FileNotFoundError:
            print("No users registered yet. (The file does not exist).")

    elif choice == 3:
        print("Exiting User Manager. Goodbye!")
        break
    else:
        print("Invalid choice. Please select 1, 2, or 3.")

