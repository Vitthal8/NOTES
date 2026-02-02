grades = [85, 92, 78, 95, 88, 70] # This is a Python list!

largest_grade = 0 # Initialize with a value smaller than any possible grade

print("Checking grades...")
for grade in grades:
    print(f"Checking grade: {grade}")
    if grade > largest_grade:  # Compare current grade with the largest found so far
        largest_grade = grade
print(f"\nThe highest grade is: {largest_grade}")