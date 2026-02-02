# write_data.py
# Open in 'w' mode: creates file or overwrites if it exists
file_write = open("greetings.txt", "w")
file_write.write("Hello World\n")
file_write.write("This is a new line.\n")
file_write.write("We are learning file handling.\n")
lines_to_write = ["First item\n", "Second item\n", "Third item\n"]
file_write.writelines(lines_to_write)
file_write.close()
print("Data written to greetings.txt")
# Check content of greetings.txt:
# Hello, Python!
# This is a new line.
# We are learning file handling.
# First item
# Second item
# Third item