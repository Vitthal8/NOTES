# Using r+ carefully
file_rplus = open("sample.txt", "r+") # Create or overwrite for clean start
file_rplus.write("Original line 1\nOriginal line 2\n")
file_rplus.seek(0) # Move cursor back to beginning to read
print("Content after initial write:")
print(file_rplus.read())

file_rplus.write("NEW LINE ADDED at start!\n") # This overwrites part of original content!
file_rplus.seek(0) # Move cursor back to beginning to read
print("\nContent after writing in r+ mode (can overwrite):")
print(file_rplus.read())
file_rplus.close()

# Demonstrating a common pattern: Read all, then write all modified content
print("\n--- Better pattern for modifying/adding based on content ---")
try:
    with open("data_to_modify.txt", "w") as f:
        f.write("Item A\nItem B\n")
        # Read all content
        with open("data_to_modify.txt", "r") as f:
            existing_content = f.read()
        print("Existing content:\n", existing_content)

        # Modify/Add to content
        new_content = existing_content + "Item C (added after read)\n"
        # Write all content back (this overwrites the original file)
        with open("data_to_modify.txt", "w") as f:
            f.write(new_content)
        print("\nContent after modification and re-write:")
        with open("data_to_modify.txt", "r") as f:
            print(f.read())
except FileNotFoundError:
    print("File not found for modification.")