"""
Challenge 2: Countdown Timer
Goal: Create a simple countdown from a user-specified number to 1, then print "Blast off!".
Implement this using both a for loop and a while loop for practice.
Concepts Covered: for loop, while loop, range(), input(), type conversion (int()).
Requirements:
Part A: Using a for loop
1. Ask the user for a starting number for the countdown.
2. Use a for loop with range() to count down from that number to 1. (Hint: think about
the step argument for range()).
3. Print each number in the countdown.
4. After the loop, print "Blast off!".
Part B: Using a while loop
1. Repeat steps 1-4 from Part A, but this time use a while loop. Ensure you properly
initialize a counter variable and decrement it within the loop.
19
Example Interaction (for both parts):
--- Countdown (for loop) ---
Enter a starting number: 5
5
4
3
2
1
Blast off!
--- Countdown (while loop) ---
Enter a starting number: 3
3
2
1
Blast off!
"""

print("--- Countdown (for loop) ---")

# 1. Ask the user for a starting number
start_num = int(input("Enter a starting number: "))

# 2. Use range(start, stop, step)
# We stop at 0 because the 'stop' value is exclusive (not included)
# We use -1 as the step to count downwards
for i in range(start_num, 0,-1):
    print(i)
    # 3. Print each number
# 4. Final message
print("Blast off!")

print("\n--- Countdown (while loop) ---")

# 1. Ask the user for a starting number
count = int(input("Enter a starting number: "))

# 2. Set the condition: keep going as long as count is greater than 0
while count > 0:
    # 3. Print the current number
    print(count)

    # Decrement the counter (extremely important to avoid an infinite loop!)
    count = count - 1

# 4. Final message
print("Blast off!")