def greeting(name):
    """Prints a greeting but doesn't explicitly return anything."""
    print(f"Hello, {name}!")

def calculate_sqrt(num):
    """Calculates the square of a number and returns it."""
    return num * num

#calling
return_value_from_greeting = greeting("Vitthal")
print(f"Return value from greeting: {return_value_from_greeting}") # This will be None
print("-" * 20)

#Call calculate_square - its return value will be the calculated square

square_of_7 = calculate_sqrt(7)
print(f"The square of 7 is: {square_of_7}")
another_square = calculate_sqrt(12)
print(f"The square of 12 is: {another_square}")