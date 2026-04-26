# Take filename from user
filename = input("Enter the file name: ")

try:
    # Try to open the file in read mode
    with open(filename, "r") as file:
        content = file.read()
        print("\nFile Content:\n")
        print(content)

# Handle file not found error
except FileNotFoundError:
    print("Error: The file does not exist.")

# Handle permission error
except PermissionError:
    print("Error: You do not have permission to read this file.")

# Handle any other unexpected error
except Exception as e:
    print("An unexpected error occurred:", e)
    
#     --------output-------
#     Enter the file name: abc.txt
# Error: The file does not exist.