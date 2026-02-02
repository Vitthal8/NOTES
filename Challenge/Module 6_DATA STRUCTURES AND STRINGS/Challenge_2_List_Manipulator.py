"""
Challenge 2: List Manipulator
Goal: Perform various operations on a list based on user input, including adding, removing,
and sorting elements, and using slicing.
Concepts Covered: Lists ([]), append(), insert(), remove(), pop(), sort(), len(), list
slicing, input().
Requirements:
1. Initialize an empty list called my_items.
2. Implement a loop that presents a menu:
o
1. Add Item (to end)
2. Insert Item (at specific position)
o
3. Remove Item by Value
o
4. Remove Last Item
o
5. View All Items
o
6. Sort Items (Alphabetical)
o
7. View Sub-List (Slicing)
o
8. Exit

3. Implement the logic for each menu choice using appropriate list methods.
o For "Insert Item," ask for both the item and the index.
o For "Remove Item by Value," handle ValueError if the item isn't found.
o For "View Sub-List," ask for start and end indices. Handle IndexError or bad
input if necessary (simple error message is fine).
4. After each operation (except exit), display the current state of my_items.
"""

my_items = []

while True:
    print("\n--- --- List Manipulator --- ---")
    print("1. Add Item (to end)")
    print("2. Insert Item (at specific position)")
    print("3. Remove Item by Value")
    print("4. Remove Last Item")
    print("5. View All Items")
    print("6. Sort Items (Alphabetical)")
    print("7. View Sub-List (Slicing)")
    print("8. Exit")

    choice = int(input("Enter your choice (1-8): "))

    if choice == 1:
        item = input("Enter item to add: ")
        my_items.append(item)
        print(f"Item Added Successfully: {item}")
    elif choice == 2:
        item = input("Enter item to insert: ")
        try:
            index = int(input(f"Enter index (0 to {len(my_items)}): "))
            my_items.insert(index, item)
            print(f"Item Inserted Successfully: {item} at index: {index}")
        except ValueError:
            print("Invalid index! Please enter a whole number.")
    elif choice == 3:
        item = input("Enter item to remove: ")
        try:
            my_items.remove(item)
            print(f"Item Removed Successfully: {item}")
        except ValueError:
            print(f"Error: '{item}' not found in the list.")
    elif choice == 4:
        if my_items:
            remove = my_items.pop()
            print(f"Item Removed Successfully: {remove}")
        else:
            print("list is already empty.")
    elif choice == 5:
        if not my_items:
            print("list is empty.")
        else:
            print(f"Current List: {my_items}")

    elif choice == 6:
        if len(my_items) > 1:
            my_items.sort()
            print(f"Sorted List: {my_items}")
        else:
            print("Not enough items to sort.")
    elif choice == 7:
        if not my_items:
            print("list is empty. No Sub list to show")
            continue
        try:
            start = int(input(f"Enter start index (0 to {len(my_items) - 1}): "))
            end = int(input(f"Enter end index:"))
            sub_list = my_items[start:end]
            print(f"Current Sub List:[{start}:{end}]: {sub_list}")
        except ValueError:
            print("Please enter valid integers for indices.")

    elif choice == 8:
        print("Exiting. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a valid choice.")

    if choice != 8:
        print(f"Current state of list: {my_items}")


