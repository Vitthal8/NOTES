num_str = input("Enter a positive integer: ")
n = int(num_str)

total_sum = 0 # Initialize a variable to store the sum

print(f"Calculating sum from 1 to {n}...")
for current_num in range(1, n + 1):
    total_sum += current_num ## Add the current number to total_sum (shorthand for total_sum = total_sum + current_num)
    print(f"Adding {current_num}. Current sum: {total_sum}") # See the sum grow
print(f"\nThe final sum of numbers from 1 to {n} is: {total_sum}")
