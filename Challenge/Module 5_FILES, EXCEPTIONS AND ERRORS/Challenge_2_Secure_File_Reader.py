filename = input("Enter a filename: ")
try:
    with open(filename, "r") as f:
        content = f.read()
        print(f"\nContent of {filename}:")
        print(content)
        print("-" * (20 + len(filename)))
except FileNotFoundError:
    print(f"Error: The file '{filename}' was not found. Please check the name and try again.")
except IOError as e:
    print(f"Error: An I/O error occurred while trying to read '{filename}': {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")