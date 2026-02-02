score_str = input("Enter your test score (0-100): ")
score = int(score_str) # Convert score to an integer

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")
print("Grading complete.")