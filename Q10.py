# Writing to a file
file = open("sample.txt", "w")
file.write("Hello, this is the first line.\n")
file.write("This is the second line.\n")
file.close()

# Reading the file
file = open("sample.txt", "r")
content = file.read()
print("File Content after writing:\n", content)
file.close()

# Appending to the file
file = open("sample.txt", "a")
file.write("This line is added later.\n")
file.close()

# Reading again after appending
file = open("sample.txt", "r")
content = file.read()
print("File Content after appending:\n", content)
file.close()

# -------output-------
# File Content after writing:
#  Hello, this is the first line.
# This is the second line.

# File Content after appending:
#  Hello, this is the first line.
# This is the second line.
# This line is added later.