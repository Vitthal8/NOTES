age = -1 # Initialize age to an invalid value to ensure the loop runs at least once
while age < 0 or age > 120: # Loop as long as age is outside the reasonable range
    age_str = input("Please enter your age (0-120): ")
    try:  # Try to convert to integer (more advanced topic: error handling!)
        age = int(age_str)
        if age < 0 or age > 120:
            print("Age must be between 0 and 120. Please try again.")
    except ValueError:
        print("Invalid input. Please enter a number.")

print(f"Thank you! Your age is: {age}")