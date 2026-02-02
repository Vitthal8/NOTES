try:
    num_str = input("Enter an integer: ")
    number = int(num_str)  # This might raise a ValueError if input is not an int
    print(f"You entered: {number}")
except ValueError:
    print("Invalid input! Please enter a whole number.")
print("End of program.")

# try:
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))
#     result = num1 / num2
#     print(f"Result: {result}")
# except ValueError: # Handles non-integer input
#     print("Error: Please enter valid numbers.")
# except ZeroDivisionError: # Handles division by zero
#     print("Error: You cannot divide by zero!")
# except: # A general 'except' block (catches any other unhandled exception)
#     print("An unexpected error occurred.")
