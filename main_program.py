import my_calculator

num1  =15
num2 = 10

sum_result = my_calculator.add(num1, num2)
diff_result = my_calculator.subtract(num1, num2)

print(f"{num1} + {num2} = {sum_result}")
print(f"{num1} - {num2} = {diff_result}")
print(f"Pi from my_calculator module: {my_calculator.PI}")

from my_calculator import add, PI
print(f"Using direct add: {add(5, 3)}")
print(f"Direct PI: {PI}")