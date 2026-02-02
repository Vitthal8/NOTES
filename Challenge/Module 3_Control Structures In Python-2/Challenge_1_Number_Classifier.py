# 1. Ask the user to enter an integer.
try:
    number= int(input("Enter an integer: "))
    if number > 0:
        print("The number is positive.")
        if number % 2 == 0:
            print("The number is even.")
        else:
            print("The number is odd.")
    elif number < 0:
        print("The number is negative.")
        if number % 2 == 0:
            print("The number is even.")
        else:
            print("The number is odd.")
    else:
        print("The number is zero.")
except ValueError:
    print("Invalid input. Please enter a number(integer).")