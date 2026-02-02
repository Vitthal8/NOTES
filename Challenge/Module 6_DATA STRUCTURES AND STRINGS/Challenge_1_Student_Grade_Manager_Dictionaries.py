student_grades = {}

while True:
    print("\n--- Student Grade Manager ---")
    print("1. Add/Update Student Grade")
    print("2. View Student Grade")
    print("3. View All Grades")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        name = input("Enter student name: ").strip()
        try:
            grade = float(input(f"Enter grade for {name}: "))
            student_grades[name] = grade
            print(f"Grade for {name}: {student_grades[name]} has been saved.")
        except ValueError:
            print(f"Grade for {name} is not a valid number.")

    elif choice == "2":
        name = input("Enter student name to look up: ").strip()
        grade = student_grades.get(name)

        if grade is not None:
            print(f"{name}'s grade: {grade}")
        else:
            print("Student not found.")

    elif choice == "3":
        if not student_grades:
            print("No grades entered yet")
        else:
            print("\n---Current grade book---:")
            for name, grade in student_grades.items():
                print(f"{name}: {grade}")
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 4..")

