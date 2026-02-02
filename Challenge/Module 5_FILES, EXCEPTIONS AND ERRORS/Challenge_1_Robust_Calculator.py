print("Simple Calculator (type 'exit' to quit)")

while True:
    try:
        val1 = int(input("Enter the first number: "))
        if val1 == 'exit':
            break
        num1 = float(val1)

        op = input("Enter operation (+, -, *, /): ").strip().lower()
        if op == 'exit':
            break
        val2 = int(input("Enter the second number: "))
        if val2 == 'exit':
            break
        num2 = float(val2)
        if op == '+':
            result  = (num1 + num2)
        elif op == '-':
            result  = (num1 - num2)
        elif op == '*':
            result  = (num1 * num2)
        elif op == '/':
            result  = (num1 / num2)
        else:
            print("Invalid operator! Please use +, -, *, or /.")
            continue
        print(f"Result: {result}")
    except ValueError:
        print("Error: Invalid input. Please enter a numeric value.")
    except ZeroDivisionError:
        print("Error: You cannot divide by zero.")
    except EOFError as e:
        print(f"An unexpected error occurred: {e}")
print("Calculator closed. Goodbye!")
