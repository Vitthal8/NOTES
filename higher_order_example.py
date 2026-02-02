# Define simple operation functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

# A higher-order function that takes another function as an argument
def do_math_operation(num1, num2, operation_func):
    print(f"Performing operation with {operation_func.__name__}...")
    result = operation_func(num1, num2) # Call the passed-in function
    return result

# --- Using the higher-order function ---
# Pass the 'add' function itself (without parentheses)
sum_result = do_math_operation(10, 5, add)
print(f"Sum: {sum_result}")
# Pass the 'subtract' function
diff_result = do_math_operation(10, 5, subtract)
print(f"Difference: {diff_result}")
# Pass the 'multiply' function
prod_result = do_math_operation(10, 5, multiply)
print(f"Product: {prod_result}")