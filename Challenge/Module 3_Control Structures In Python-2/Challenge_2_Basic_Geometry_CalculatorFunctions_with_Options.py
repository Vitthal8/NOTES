import math
print("Geometry Calculator:")

def calculate_rectangle_area(length, width):
    area = length * width
    return area
def calculate_circle_area(radius):
    area = math.pi * radius * radius
    return area

print("1. Calculate Rectangle Area")
print("2. Calculate Circle Area")
choice = input("\nEnter your choice (1 or 2): ")

if choice == "1":
    try:
        length = float(input("Enter length: "))
        width = float(input("Enter width: "))
        area = calculate_rectangle_area(length, width)
        print("The area is: ", area)
    except ValueError:
        print("Error: Please enter a numeric value")
elif choice == "2":
    try:
        r = float(input("Enter the radius of the circle: "))
        area = calculate_circle_area(r)
        print("The area is: ", area)
    except ValueError:
        print("Error: Please enter a numeric value")
else:
    print("Invalid choice.")
