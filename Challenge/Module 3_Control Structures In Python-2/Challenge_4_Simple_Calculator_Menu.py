running  = True
while running:
    print("\n--- Simple Calculator Menu ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Quit")

    choice = input("Enter your choice: ")

    if choice in ["1","2","3","4"]:
        try:
            num1 = int(input("Enter the first number: "))
            num2 = int(input("Enter the second number: "))
            if choice == "1":
                print(f"Result: {num1} + {num2} = {num1 + num2}")
            elif choice == "2":
                print(f"Result: {num1} - {num2} = {num1 - num2}")
            elif choice == "3":
                print(f"Result: {num1} * {num2} = {num1 * num2}")
            elif choice == "4":
                if num2 == 0:
                    print("Error: Can't divide by zero")
                else:
                    print(f"Result: {num1} / {num2} = {num1 / num2}")
        except ValueError:
            print("Invalid input! Please enter numeric values.")
    elif choice == '5':
        print("Exiting the calculator. Goodbye!")
        running = False
    else:
        print("Invalid choice. Please select a number between 1 and 5.")


