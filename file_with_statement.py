print("--- Writing with 'with' ---")
try:
    with open("my_notes.txt", "w") as f: # 'f' is our file object
        f.write("Meeting notes for today.\n")
        f.write("Important points:\n")
        f.write("- Discuss Module 4\n")
        f.write("- Plan next steps\n")
    print("Data written to my_notes.txt successfully.")
except IOError as e:
    print(f"Error writing to file: {e}")

# --- Reading data with 'with' ---
print("\n--- Reading with 'with' ---")
try:
    with open("my_notes.txt", "r") as f:
        content = f.readlines()
        print("Content of my_notes.txt:")
        print(content)
except IOError as e:
    print(f"Error reading from file: {e}")

# --- Appending data with 'with' ---
print("\n--- Appending with 'with' ---")
try:
    with open("my_notes.txt", "a") as f:
        f.write("\n--- Added later ---\n")
        f.write("Action item: Follow up on tasks.\n")
    print("Data appended to my_notes.txt successfully.")
except IOError as e:
    print(f"Error appending to file: {e}")

# Verify appended content
print("\n--- Verifying appended content ---")
try:
    with open("my_notes.txt", "r") as f:
        print(f.read())
except FileNotFoundError as e:
    print("Error: my_notes.txt not found.", e)
